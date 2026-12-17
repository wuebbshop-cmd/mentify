from django.urls import path
from . import views
from . import views_snap_tutor

app_name = "prep"

urlpatterns = [
    # Universal Multi-Level Snap Tutor (Nursery to Tertiary)
    path("tutor/", views_snap_tutor.prep_snap_tutor, name="snap_tutor"),
    path("api/snap-tutor/", views_snap_tutor.prep_snap_tutor_api, name="api_snap_tutor"),
    # Public, crawlable Mentify Prep learning library. These read only approved
    # shared content and never invoke AI generation or student credit logic.
    path("library/", views.prep_public_library, name="public_library"),
    path("library/<slug:course_slug>/", views.prep_public_course, name="public_course"),
    path(
        "library/<slug:course_slug>/request/",
        views.prep_request_course,
        name="request_course",
    ),
    path(
        "library/<slug:course_slug>/<int:topic_id>-<slug:topic_slug>/",
        views.prep_public_topic,
        name="public_topic",
    ),
    path("", views.prep_dashboard, name="dashboard"),
    path("courses/", views.prep_courses, name="courses"),
    path("courses/<int:course_id>/add/", views.prep_add_course, name="add_course"),
    path("courses/<int:course_id>/remove/", views.prep_remove_course, name="remove_course"),
    path("courses/<str:course_code>/", views.prep_course_detail, name="course_detail"),
    path("topic/<str:topic_id>/", views.prep_topic_study, name="topic_study"),
    path("papers/", views.prep_past_papers, name="past_papers"),
    path("papers/<str:course_code>/<str:paper_id>/", views.prep_paper_detail, name="paper_detail"),
    path("practice/<str:topic_id>/", views.prep_practice, name="practice"),
    path("upload/", views.prep_upload, name="upload"),
    path("history/", views.prep_history, name="history"),
    path("billing/", views.prep_billing, name="billing"),
    path("support/", views.prep_support, name="support"),
    path("metrics/", views.prep_metrics, name="metrics"),
    path("billing/initiate/", views.prep_initiate_payment, name="initiate_payment"),
    path("billing/callback/", views.prep_payment_callback, name="payment_callback"),
    path("terms/", views.prep_terms, name="terms"),
    path("privacy/", views.prep_privacy, name="privacy"),
    # Export Endpoints (PDF & DOCX)
    path("pdf-viewer/", views.prep_pdf_viewer, name="pdf_viewer"),
    path("course/<str:course_code>/download-pack/", views.prep_download_course_pack, name="download_course_pack"),
    path("course/<str:course_code>/pdf/<str:public_id>/download/", views.prep_download_upstream_pdf, name="download_upstream_pdf"),
    path("topic/<str:topic_id>/download-pack/", views.prep_download_topic_course_pack, name="download_topic_course_pack"),
    path("document/<uuid:doc_id>/download/", views.prep_download_document, name="download_document"),
    path("export/topic/<str:topic_id>/<str:fmt>/", views.prep_export_topic, name="export_topic"),
    path("export/paper/<str:course_code>/<str:paper_id>/<str:fmt>/", views.prep_export_paper, name="export_paper"),
    # AI Router & Zero-Cost Cache Endpoints
    path("api/solve-question/", views.prep_solve_question_api, name="api_solve_question"),
    path("api/topic-notes/", views.prep_topic_notes_api, name="api_topic_notes"),
    path("api/topic/<int:topic_id>/tutor/", views.prep_topic_tutor_api, name="api_topic_tutor"),
    path(
        "api/topic/<int:topic_id>/tutor/stream/",
        views.prep_topic_tutor_stream_api,
        name="api_topic_tutor_stream",
    ),
    path("api/generate-practice/", views.prep_generate_practice_api, name="api_generate_practice"),
    path("api/adapt-question/", views.prep_adapt_question_api, name="api_adapt_question"),
    # Live Student Notification & Document Upload Status Endpoints
    path("api/documents/status/", views.prep_document_upload_status_api, name="api_document_upload_status"),
    path("api/notifications/", views.prep_notifications_api, name="api_notifications"),
    path("api/notifications/read/", views.prep_mark_notification_read_api, name="api_notifications_read"),
    # Mentify Prep AI Assistant
    path("api/assistant/chat/", views.prep_assistant_chat_api, name="api_assistant_chat"),
    path("api/topic/<int:topic_id>/wikipedia/", views.prep_topic_wikipedia_api, name="api_topic_wikipedia"),
    path("api/topic/<int:topic_id>/papers/", views.prep_topic_papers_api, name="api_topic_papers"),
    path("api/spaced-cards/due/", views.prep_spaced_cards_due_api, name="api_spaced_cards_due"),
    path("api/spaced-cards/add/", views.prep_spaced_card_add_api, name="api_spaced_card_add"),
    path("api/spaced-cards/<int:card_id>/review/", views.prep_spaced_card_review_api, name="api_spaced_card_review"),
    # Topic Interactive Drill Quiz Endpoints
    path("api/topic/<int:topic_id>/quiz/", views.prep_topic_quiz_api, name="api_topic_quiz"),
    path("api/topic/<int:topic_id>/quiz/submit/", views.prep_topic_quiz_submit_api, name="api_topic_quiz_submit"),
    path("api/topic/<int:topic_id>/quiz/generate/", views.prep_topic_quiz_generate_api, name="api_topic_quiz_generate"),
]

