"""
Certificate QR + branded PDF generation and Learner Progress / Readiness calculation.
Uses ReportLab (>=4.2.0) and static/images/logo.png.
"""
from io import BytesIO
from pathlib import Path

from django.conf import settings
from reportlab.graphics import renderSVG
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfgen import canvas


def brand_logo_path() -> Path:
    return Path(settings.BASE_DIR) / "static" / "images" / "logo.png"


def generate_qr_svg_markup(url: str, size: int = 92) -> str:
    """Return an inline <svg> QR code string for templates (no external deps)."""
    qr = QrCodeWidget(url)
    bounds = qr.getBounds()
    w = max(bounds[2] - bounds[0], 1)
    h = max(bounds[3] - bounds[1], 1)
    d = Drawing(size, size, transform=[size / w, 0, 0, size / h, 0, 0])
    d.add(qr)
    svg_str = renderSVG.drawToString(d)
    # Strip XML declaration so it embeds cleanly in HTML5
    if "<?xml" in svg_str:
        svg_str = svg_str.split("?>", 1)[-1].strip()
    return svg_str


def generate_certificate_pdf_bytes(certificate, verify_url: str) -> bytes:
    """Render a Landscape A4 verifiable Mentify certificate PDF with logo & QR code."""
    buf = BytesIO()
    page_w, page_h = landscape(A4)
    c = canvas.Canvas(buf, pagesize=(page_w, page_h))
    c.setTitle(f"Mentify Certificate - {certificate.certificate_id}")

    teal = colors.HexColor("#0f766e")
    dark = colors.HexColor("#0f172a")
    muted = colors.HexColor("#475569")
    border_light = colors.HexColor("#cbd5e1")
    bg_soft = colors.HexColor("#f8fafc")

    # Soft outer card background & double border
    c.setFillColor(colors.white)
    c.rect(0, 0, page_w, page_h, fill=1, stroke=0)

    margin = 28
    c.setFillColor(bg_soft)
    c.setStrokeColor(teal)
    c.setLineWidth(3)
    c.roundRect(margin, margin, page_w - 2 * margin, page_h - 2 * margin, 12, fill=1, stroke=1)

    c.setStrokeColor(border_light)
    c.setLineWidth(1)
    c.roundRect(margin + 10, margin + 10, page_w - 2 * (margin + 10), page_h - 2 * (margin + 10), 8, fill=0, stroke=1)

    # Top brand header + logo
    logo = brand_logo_path()
    header_y = page_h - 92
    if logo.is_file():
        try:
            c.drawImage(str(logo), margin + 36, header_y - 6, width=42, height=42, mask="auto", preserveAspectRatio=True)
        except Exception:
            pass

    c.setFillColor(teal)
    c.setFont("Helvetica-Bold", 15)
    c.drawString(margin + 88, header_y + 16, "MENTIFY TECH & ENGINEERING SCHOOL")
    c.setFillColor(muted)
    c.setFont("Helvetica", 10)
    c.drawString(margin + 88, header_y, "Verified Practical Programme Credential")

    # Right-side verified pill
    c.setFillColor(teal)
    c.roundRect(page_w - margin - 175, header_y + 4, 140, 24, 12, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString(page_w - margin - 105, header_y + 12, "VERIFIED CERTIFICATE")

    # Center certificate title & recipient
    cx = page_w / 2.0
    c.setFillColor(muted)
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(cx, page_h - 150, "CERTIFICATE OF COMPLETION")

    c.setFont("Helvetica", 12)
    c.drawCentredString(cx, page_h - 178, "This is to certify that")

    c.setFillColor(dark)
    c.setFont("Helvetica-Bold", 30)
    c.drawCentredString(cx, page_h - 222, certificate.recipient_name)

    c.setStrokeColor(teal)
    c.setLineWidth(1.5)
    c.line(cx - 190, page_h - 234, cx + 190, page_h - 234)

    c.setFillColor(muted)
    c.setFont("Helvetica", 12)
    c.drawCentredString(cx, page_h - 262, "has successfully completed all milestone projects and assessments in")

    c.setFillColor(teal)
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(cx, page_h - 294, certificate.course_title)

    meta_parts = [certificate.cohort_name]
    if certificate.target_role:
        meta_parts.append(f"Outcome Track: {certificate.target_role}")
    c.setFillColor(muted)
    c.setFont("Helvetica", 11)
    c.drawCentredString(cx, page_h - 320, "  •  ".join(meta_parts))

    if certificate.tools_stack:
        tools_line = "Core Stack: " + ", ".join(str(t) for t in certificate.tools_stack[:6])
        c.setFont("Helvetica-Bold", 10)
        c.setFillColor(dark)
        c.drawCentredString(cx, page_h - 344, tools_line)

    # Bottom footer: Signatures on left, QR + Certificate ID on right
    footer_y = margin + 46
    sig_x = margin + 42
    c.setStrokeColor(border_light)
    c.setLineWidth(1)
    c.line(sig_x, footer_y + 28, sig_x + 170, footer_y + 28)
    c.setFillColor(dark)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(sig_x, footer_y + 12, certificate.instructor_name or "Lead Programme Instructor")
    c.setFillColor(muted)
    c.setFont("Helvetica", 9)
    c.drawString(sig_x, footer_y - 2, "Lead Instructor, Mentify")

    date_x = sig_x + 215
    c.line(date_x, footer_y + 28, date_x + 150, footer_y + 28)
    c.setFillColor(dark)
    c.setFont("Helvetica-Bold", 11)
    issued_str = certificate.issued_at.strftime("%d %B %Y") if certificate.issued_at else ""
    c.drawString(date_x, footer_y + 12, issued_str)
    c.setFillColor(muted)
    c.setFont("Helvetica", 9)
    c.drawString(date_x, footer_y - 2, "Date Issued")

    # Vector QR code on bottom right
    qr_size = 78
    qr_x = page_w - margin - 38 - qr_size
    qr_y = footer_y - 8
    qr = QrCodeWidget(verify_url)
    bounds = qr.getBounds()
    qw = max(bounds[2] - bounds[0], 1)
    qh = max(bounds[3] - bounds[1], 1)
    d = Drawing(qr_size, qr_size, transform=[qr_size / qw, 0, 0, qr_size / qh, 0, 0])
    d.add(qr)
    from reportlab.graphics import renderPDF
    renderPDF.draw(d, c, qr_x, qr_y)

    c.setFillColor(dark)
    c.setFont("Helvetica-Bold", 9)
    c.drawRightString(qr_x - 12, footer_y + 38, f"ID: {certificate.certificate_id}")
    c.setFillColor(muted)
    c.setFont("Helvetica", 8)
    c.drawRightString(qr_x - 12, footer_y + 22, "Scan QR or verify online at:")
    c.setFillColor(teal)
    c.drawRightString(qr_x - 12, footer_y + 8, verify_url)

    c.showPage()
    c.save()
    return buf.getvalue()


def compute_learner_progress(enrollment) -> dict:
    """
    Compute Attendance %, Assignment completion %, Overall Progress %,
    and Certificate Readiness for an Enrollment.
    """
    from assignments.models import Assignment, Submission
    from live_sessions.models import Attendance, LiveSession

    cohort = enrollment.cohort
    learner = enrollment.learner

    total_sessions = LiveSession.objects.filter(cohort=cohort).count()
    attended_sessions = 0
    if total_sessions > 0:
        attended_sessions = Attendance.objects.filter(
            session__cohort=cohort,
            learner=learner,
            status__in=[Attendance.Status.PRESENT, Attendance.Status.LATE],
        ).count()
        attendance_pct = round((attended_sessions / total_sessions) * 100)
    else:
        attendance_pct = 100  # No sessions logged yet -> don't penalize

    total_assignments = Assignment.objects.filter(lesson__cohort=cohort).count()
    submitted_assignments = 0
    graded_assignments = 0
    if total_assignments > 0:
        subs = Submission.objects.filter(
            assignment__lesson__cohort=cohort,
            learner=learner,
        )
        submitted_assignments = subs.values("assignment_id").distinct().count()
        graded_assignments = subs.filter(grade__isnull=False).values("assignment_id").distinct().count()
        assignments_pct = round((submitted_assignments / total_assignments) * 100)
    else:
        assignments_pct = 0

    if total_sessions > 0 and total_assignments > 0:
        overall_pct = round((attendance_pct * 0.4) + (assignments_pct * 0.6))
    elif total_assignments > 0:
        overall_pct = assignments_pct
    elif total_sessions > 0:
        overall_pct = attendance_pct
    else:
        overall_pct = 100 if enrollment.status == "completed" else 0

    cert = getattr(enrollment, "certificate", None)
    is_eligible = (
        enrollment.status == "completed"
        or (total_assignments > 0 and submitted_assignments >= total_assignments and attendance_pct >= 70)
    )

    return {
        "total_sessions": total_sessions,
        "attended_sessions": attended_sessions,
        "attendance_pct": attendance_pct,
        "total_assignments": total_assignments,
        "submitted_assignments": submitted_assignments,
        "graded_assignments": graded_assignments,
        "assignments_pct": assignments_pct,
        "overall_pct": overall_pct,
        "is_eligible": is_eligible,
        "certificate": cert,
    }
