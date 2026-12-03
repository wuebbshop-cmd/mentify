"""courses/views.py"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count
from django.http import HttpResponse
from django.urls import reverse

from .models import Course, Cohort, Enrollment, CohortApplication, Certificate
from .certificate_service import (
    compute_learner_progress,
    generate_certificate_pdf_bytes,
    generate_qr_svg_markup,
)
from accounts.decorators import role_required
from payments.models import Subscription


def course_list(request):
    """Course catalog - redirects tutors/guardians to their dashboards; learners & admins can browse."""
    if request.user.is_authenticated:
        if request.user.is_tutor:
            return redirect("courses:tutor_cohorts")
        elif request.user.is_guardian:
            return redirect("accounts:guardian_dashboard")

    courses = Course.objects.filter(is_active=True).annotate(
        cohort_count=Count("cohorts", distinct=True)
    )
    track = request.GET.get("track", "")
    if track:
        courses = courses.filter(track=track)
    return render(request, "courses/list.html", {"courses": courses, "selected_track": track})


def course_detail(request, slug):
    """Public course detail with full public curriculum, certificate preview, and active cohorts."""
    course = get_object_or_404(Course, slug=slug, is_active=True)
    cohorts = course.cohorts.filter(status="active").select_related("tutor")
    sample_verify_url = request.build_absolute_uri(reverse("verify_certificate_lookup"))
    sample_qr_svg = generate_qr_svg_markup(sample_verify_url, size=76)
    return render(request, "courses/detail.html", {
        "course": course,
        "cohorts": cohorts,
        "sample_verify_url": sample_verify_url,
        "sample_qr_svg": sample_qr_svg,
    })


def cohort_detail(request, cohort_id):
    """Cohort detail - schedule, progress/readiness tracker for enrolled learners, and seat application."""
    cohort = get_object_or_404(
        Cohort.objects.select_related("course", "tutor"),
        id=cohort_id,
        status="active",
    )
    enrollment = None
    is_enrolled = False
    progress = None
    has_content_access = False
    if request.user.is_authenticated:
        if request.user.is_admin or (request.user.is_tutor and cohort.tutor_id == request.user.id):
            has_content_access = True
        elif request.user.is_learner:
            enrollment = Enrollment.objects.filter(
                learner=request.user, cohort=cohort, status__in=["active", "completed"]
            ).select_related("certificate").first()
            is_enrolled = enrollment is not None
            has_content_access = is_enrolled
            if enrollment:
                progress = compute_learner_progress(enrollment)
    return render(request, "courses/cohort_detail.html", {
        "cohort": cohort,
        "is_enrolled": is_enrolled,
        "has_content_access": has_content_access,
        "enrollment": enrollment,
        "progress": progress,
    })


def apply_cohort(request, cohort_id):
    """Prospective learner submits a cohort application / readiness inquiry."""
    cohort = get_object_or_404(Cohort, id=cohort_id, status="active")
    if request.method == "POST":
        name = (request.POST.get("applicant_name") or "").strip()
        email = (request.POST.get("email") or "").strip()
        phone = (request.POST.get("phone") or "").strip()
        background = (request.POST.get("background") or "").strip()
        goal = (request.POST.get("goal") or "").strip()
        has_laptop = request.POST.get("has_laptop_internet") in ("on", "true", "1", "yes")
        if not name or not email:
            messages.error(request, "Please enter your full name and email address.")
        else:
            CohortApplication.objects.create(
                cohort=cohort,
                applicant_name=name,
                email=email,
                phone=phone,
                background=background,
                goal=goal,
                has_laptop_internet=has_laptop,
            )
            messages.success(
                request,
                f"Application received for {cohort.name}! Our admissions team will reach out via email/WhatsApp shortly."
            )
    return redirect("courses:cohort_detail", cohort_id=cohort.id)


@login_required
@role_required("learner")
def enroll(request, cohort_id):
    """Handle enrollment - admins/cohort tutors go directly to lessons; learners trigger payment."""
    cohort = get_object_or_404(Cohort, id=cohort_id, status="active")
    if request.user.is_admin or (request.user.is_tutor and cohort.tutor_id == request.user.id):
        return redirect("content:cohort_lessons", cohort_id=cohort.id)
    existing = Enrollment.objects.filter(learner=request.user, cohort=cohort).first()

    if existing and existing.status == "active":
        messages.info(request, "You are already enrolled in this cohort.")
        return redirect("content:cohort_lessons", cohort_id=cohort.id)

    # Create enrollment as PENDING - only activated after successful payment
    enrollment, created = Enrollment.objects.get_or_create(
        learner=request.user, cohort=cohort,
        defaults={"status": "pending"}
    )
    if not created and enrollment.status != "active":
        enrollment.status = "pending"
        enrollment.save()

    # Redirect to payment
    return redirect("payments:initiate", cohort_id=cohort.id)


@login_required
@role_required("tutor", "admin")
def tutor_cohort_list(request):
    """Tutor sees their own cohorts."""
    if request.user.is_admin:
        cohorts = Cohort.objects.all().select_related("course", "tutor")
    else:
        cohorts = Cohort.objects.filter(tutor=request.user).select_related("course")
    return render(request, "courses/tutor_cohorts.html", {"cohorts": cohorts})


@login_required
@role_required("tutor", "admin")
def tutor_cohort_manage(request, cohort_id):
    """Tutor manages a specific cohort (lessons, sessions, etc.)."""
    if request.user.is_admin:
        cohort = get_object_or_404(Cohort, id=cohort_id)
    else:
        cohort = get_object_or_404(Cohort, id=cohort_id, tutor=request.user)

    from content.models import Lesson
    from live_sessions.models import LiveSession
    lessons = Lesson.objects.filter(cohort=cohort).order_by("order")
    sessions = LiveSession.objects.filter(cohort=cohort).order_by("-scheduled_at")

    return render(request, "courses/tutor_manage.html", {
        "cohort": cohort,
        "lessons": lessons,
        "sessions": sessions,
    })


@login_required
@role_required("tutor", "admin")
def cohort_learners(request, cohort_id):
    """Tutor views enrolled learners, progress/readiness, and certificate status for their cohort."""
    if request.user.is_admin:
        cohort = get_object_or_404(Cohort, id=cohort_id)
    else:
        cohort = get_object_or_404(Cohort, id=cohort_id, tutor=request.user)

    enrollments = Enrollment.objects.filter(
        cohort=cohort, status__in=["active", "completed"]
    ).select_related("learner__profile", "certificate").order_by("learner__last_name")

    learner_rows = []
    for enr in enrollments:
        learner_rows.append({
            "enrollment": enr,
            "progress": compute_learner_progress(enr),
        })

    return render(request, "courses/cohort_learners.html", {
        "cohort": cohort,
        "enrollments": enrollments,
        "learner_rows": learner_rows,
    })


@login_required
@role_required("tutor", "admin")
def issue_certificate(request, enrollment_id):
    """Tutor or admin issues a verifiable certificate for an enrolled learner."""
    enrollment = get_object_or_404(
        Enrollment.objects.select_related("cohort__course", "cohort__tutor", "learner"),
        id=enrollment_id,
    )
    if not request.user.is_admin and enrollment.cohort.tutor_id != request.user.id:
        messages.error(request, "You do not have permission to issue certificates for this cohort.")
        return redirect("courses:tutor_cohorts")

    if request.method == "POST":
        cert, created = Certificate.objects.get_or_create(enrollment=enrollment)
        if enrollment.status != Enrollment.Status.COMPLETED:
            enrollment.status = Enrollment.Status.COMPLETED
            enrollment.save(update_fields=["status"])
        if created:
            messages.success(request, f"Issued certificate {cert.certificate_id} to {cert.recipient_name}.")
        else:
            messages.info(request, f"Certificate {cert.certificate_id} already exists for {cert.recipient_name}.")
    return redirect("courses:cohort_learners", cohort_id=enrollment.cohort_id)


def download_certificate_pdf(request, certificate_id):
    """Download a branded, QR-verifiable certificate PDF."""
    cert = get_object_or_404(Certificate, certificate_id=certificate_id.strip().upper())
    verify_url = request.build_absolute_uri(
        reverse("verify_certificate_detail", args=[cert.certificate_id])
    )
    pdf_bytes = generate_certificate_pdf_bytes(cert, verify_url)
    resp = HttpResponse(pdf_bytes, content_type="application/pdf")
    resp["Content-Disposition"] = f'attachment; filename="{cert.certificate_id}_Mentify_Certificate.pdf"'
    return resp


def verify_certificate_lookup(request):
    """Public /verify/ lookup page where anyone can enter a Certificate ID."""
    q = (request.GET.get("id") or "").strip().upper()
    if q:
        return redirect("verify_certificate_detail", certificate_id=q)
    return render(request, "courses/verify_certificate.html", {"lookup_mode": True})


def verify_certificate_detail(request, certificate_id):
    """Public /verify/<certificate_id>/ verification page (opened by QR code or link)."""
    clean_id = (certificate_id or "").strip().upper()
    cert = Certificate.objects.select_related("enrollment__cohort__course").filter(certificate_id=clean_id).first()
    verify_url = request.build_absolute_uri(
        reverse("verify_certificate_detail", args=[clean_id])
    )
    qr_svg = generate_qr_svg_markup(verify_url, size=104) if cert else ""
    return render(request, "courses/verify_certificate.html", {
        "lookup_mode": False,
        "queried_id": clean_id,
        "certificate": cert,
        "verify_url": verify_url,
        "qr_svg": qr_svg,
    })
