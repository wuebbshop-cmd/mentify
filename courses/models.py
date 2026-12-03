"""
courses/models.py

Course → Cohort → Enrollment hierarchy.
Course = subject template. Cohort = one running instance with a tutor and schedule.
Enrollment = learner signed up for a cohort.
"""
from django.db import models
from django.utils.text import slugify
from django.conf import settings
import os
import secrets
from django.utils import timezone

def table_name(base_name: str) -> str:
    prefix = os.getenv("DB_TABLE_PREFIX", "me_")
    suffix = os.getenv("DB_TABLE_SUFFIX", "_tbl")
    return f"{prefix}{base_name}{suffix}"


class Course(models.Model):
    """
    A Course is a subject/template (e.g. "Intro to Python", "JSS1 Mathematics").
    Multiple cohorts can run from the same Course.
    """

    class Track(models.TextChoices):
        TECH = "tech", "Tech (Programming / ML / AI)"
        CBC = "cbc", "Academia"
        SPECIALIST = "specialist", "Specialist (Robotics, Cybersecurity, etc.)"

    class Level(models.TextChoices):
        PRIMARY = "primary", "Primary School"
        JSS = "jss", "Junior Secondary School"
        SENIOR = "senior", "Senior School"
        PAST_SENIOR = "past_senior", "Past Senior School"
        OPEN = "open", "Open / All Levels"

    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    description = models.TextField()
    track = models.CharField(max_length=20, choices=Track.choices, default=Track.TECH, db_index=True)
    subject_area = models.CharField(max_length=100, blank=True, help_text="e.g. Mathematics, Python, Robotics")
    level = models.CharField(max_length=20, choices=Level.choices, default=Level.OPEN)
    cover_image_url = models.CharField(
        max_length=512,
        blank=True,
        help_text="Paste a raw GitHub link or upload below. Saved links are proxied through /cdn/assets/.",
    )
    target_role = models.CharField(
        max_length=160,
        blank=True,
        default="",
        help_text="Job outcome e.g. 'Junior Data Engineer'",
    )
    duration_label = models.CharField(
        max_length=80,
        blank=True,
        default="12 Weeks",
        help_text="e.g. '12 Weeks'",
    )
    delivery_mode = models.CharField(
        max_length=60,
        blank=True,
        default="Hybrid / Online",
        help_text="e.g. 'Hybrid / Online', 'Online Live'",
    )
    tools_stack = models.JSONField(
        default=list,
        blank=True,
        help_text="List of key tools/technologies e.g. ['Airflow', 'Spark', 'BigQuery']",
    )
    curriculum_modules = models.JSONField(
        default=list,
        blank=True,
        help_text="Public curriculum modules: [{week, title, summary, topics, milestone_project}]",
    )
    prerequisites = models.JSONField(
        default=list,
        blank=True,
        help_text="Baseline prior knowledge and required tools/hardware for this course",
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="courses_created",
        limit_choices_to={"role__in": ["admin", "tutor"]},
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = table_name("courses")
        ordering = ["track", "title"]

    def __str__(self):
        return f"{self.title} [{self.get_track_display()}]"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class Cohort(models.Model):
    """
    A Cohort is one running instance of a Course - specific tutor, dates, price.
    """

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        ACTIVE = "active", "Active"
        COMPLETED = "completed", "Completed"
        ARCHIVED = "archived", "Archived"

    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="cohorts")
    tutor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="cohorts_teaching",
        limit_choices_to={"role__in": ["admin", "tutor"]},
    )
    name = models.CharField(max_length=255, help_text="e.g. 'Batch 1 - Jan 2026' or 'Term 2 2026'")
    description = models.TextField(blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    schedule_description = models.CharField(
        max_length=255,
        blank=True,
        help_text="Human-readable schedule e.g. 'Saturdays 10am-12pm' or 'Weekdays 7pm-8pm'",
    )
    capacity = models.PositiveIntegerField(default=30)
    price_kes = models.DecimalField(
        max_digits=10, decimal_places=2, default=0,
        help_text="Monthly subscription price in KES"
    )
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.DRAFT, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = table_name("cohorts")
        ordering = ["-start_date"]

    def __str__(self):
        return f"{self.course.title} - {self.name}"

    @property
    def enrolled_count(self):
        return self.enrollments.filter(status="active").count()

    @property
    def is_full(self):
        return self.enrolled_count >= self.capacity


class Enrollment(models.Model):
    """
    Many-to-many join between a Learner and a Cohort, with status tracking.
    """

    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        PAUSED = "paused", "Paused"
        COMPLETED = "completed", "Completed"
        EXPIRED = "expired", "Expired (subscription lapsed)"
        CANCELLED = "cancelled", "Cancelled"

    learner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="enrollments",
        limit_choices_to={"role": "learner"},
    )
    cohort = models.ForeignKey(Cohort, on_delete=models.CASCADE, related_name="enrollments")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE, db_index=True)
    enrolled_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, help_text="Admin notes on this enrollment")

    class Meta:
        db_table = table_name("enrollments")
        unique_together = [("learner", "cohort")]
        ordering = ["-enrolled_at"]

    def __str__(self):
        return f"{self.learner.get_full_name()} → {self.cohort}"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.status == self.Status.ACTIVE:
            from payments.models import Subscription
            sub, _ = Subscription.objects.get_or_create(
                learner=self.learner,
                cohort=self.cohort,
                defaults={"status": Subscription.Status.ACTIVE},
            )
            if not sub.is_access_valid or sub.status != Subscription.Status.ACTIVE:
                sub.extend_by_one_month()


class CohortApplication(models.Model):
    """Prospective learner application / seat request for a cohort."""

    class Status(models.TextChoices):
        PENDING = "pending", "Pending Review"
        ACCEPTED = "accepted", "Accepted"
        ENROLLED = "enrolled", "Enrolled"
        DECLINED = "declined", "Declined"

    cohort = models.ForeignKey(Cohort, on_delete=models.CASCADE, related_name="applications")
    applicant_name = models.CharField(max_length=160)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    background = models.TextField(blank=True, help_text="Current skill level or background")
    goal = models.TextField(blank=True, help_text="Career or learning goal")
    has_laptop_internet = models.BooleanField(default=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = table_name("cohort_applications")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.applicant_name} ({self.email}) → {self.cohort}"


def generate_certificate_id() -> str:
    year = timezone.now().year
    token = secrets.token_hex(4).upper()
    return f"MTF-{year}-{token}"


class Certificate(models.Model):
    """Verifiable completion certificate with unique ID and QR verification URL."""

    certificate_id = models.CharField(max_length=32, unique=True, db_index=True, blank=True)
    enrollment = models.OneToOneField(Enrollment, on_delete=models.CASCADE, related_name="certificate")
    recipient_name = models.CharField(max_length=255)
    course_title = models.CharField(max_length=255)
    cohort_name = models.CharField(max_length=255)
    instructor_name = models.CharField(max_length=255, blank=True)
    target_role = models.CharField(max_length=160, blank=True)
    tools_stack = models.JSONField(default=list, blank=True)
    issued_at = models.DateTimeField(auto_now_add=True)
    is_revoked = models.BooleanField(default=False)
    revoked_at = models.DateTimeField(null=True, blank=True)
    revocation_reason = models.CharField(max_length=255, blank=True)

    class Meta:
        db_table = table_name("certificates")
        ordering = ["-issued_at"]

    def __str__(self):
        return f"{self.certificate_id} — {self.recipient_name} ({self.course_title})"

    def save(self, *args, **kwargs):
        if not self.certificate_id:
            candidate = generate_certificate_id()
            while Certificate.objects.filter(certificate_id=candidate).exists():
                candidate = generate_certificate_id()
            self.certificate_id = candidate
        if not self.recipient_name and self.enrollment_id:
            self.recipient_name = (
                self.enrollment.learner.get_full_name() or self.enrollment.learner.email
            )
        if not self.course_title and self.enrollment_id:
            self.course_title = self.enrollment.cohort.course.title
        if not self.cohort_name and self.enrollment_id:
            self.cohort_name = self.enrollment.cohort.name
        if not self.instructor_name and self.enrollment_id and self.enrollment.cohort.tutor:
            t = self.enrollment.cohort.tutor
            self.instructor_name = t.get_full_name() or t.email
        if not self.target_role and self.enrollment_id:
            self.target_role = self.enrollment.cohort.course.target_role or ""
        if not self.tools_stack and self.enrollment_id:
            self.tools_stack = list(self.enrollment.cohort.course.tools_stack or [])
        super().save(*args, **kwargs)

