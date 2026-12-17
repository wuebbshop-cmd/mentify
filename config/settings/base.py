"""
Mentify Platform - Base Settings
Shared across all environments. Sensitive values come from .env.
"""

from pathlib import Path
import os
from dotenv import load_dotenv

# ─── Paths ────────────────────────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parents[2]  # EduAI/

# Load .env from project root (same level as manage.py)
load_dotenv(BASE_DIR / ".env", override=True)


# ─── Security ─────────────────────────────────────────────────────────────────
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "change-me-in-production-please")
ALLOWED_HOSTS = os.environ.get("ALLOWED_HOSTS", "127.0.0.1,localhost").split(",")


# ─── Applications ─────────────────────────────────────────────────────────────
INSTALLED_APPS = [
    # Modern Admin Theme (must come before django.contrib.admin)
    "unfold",
    # Django built-ins
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Third-party
    "django_crontab",
    # Mentify apps
    "accounts",
    "courses",
    "content",
    "assignments",
    "live_sessions",
    "payments",
    "blog",
    "prep",
]


# ─── Middleware ────────────────────────────────────────────────────────────────
MIDDLEWARE = [
    "config.middleware.domain_redirect_middleware.DomainRedirectMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "config.middleware.security_error_middleware.SecurityErrorMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.http.ConditionalGetMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

# ─── Error Handling & Security Reporting ──────────────────────────────────────
CSRF_FAILURE_VIEW = "accounts.views.custom_csrf_failure"
DEFAULT_EXCEPTION_REPORTER_FILTER = "django.views.debug.SafeExceptionReporterFilter"


# ─── Templates ────────────────────────────────────────────────────────────────
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "context_processors.site_context",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"


# --- Database - MySQL (mysqlclient, utf8mb4) -------------------------------------------------------
def _clean_db_env(key: str, default: str = "") -> str:
    val = os.environ.get(key)
    if val is None:
        return default
    cleaned = str(val).strip()
    if "PASS" not in key.upper():
        for seq in (r"\r", r"\n", "\r", "\n", "\r", "\n", '"', "'"):
            cleaned = cleaned.replace(seq, "")
        cleaned = cleaned.strip()
    else:
        cleaned = cleaned.strip(" \t\r\n")
        while cleaned.endswith(r"\n") or cleaned.endswith(r"\r") or cleaned.endswith("\n") or cleaned.endswith("\r"):
            for end in (r"\n", r"\r", "\n", "\r"):
                if cleaned.endswith(end):
                    cleaned = cleaned[:-len(end)]
        cleaned = cleaned.strip(" '\"")
    return cleaned if cleaned else default


if _clean_db_env("DB_HOST"):
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.mysql",
            "NAME": _clean_db_env("DB_NAME", "Mentify"),
            "USER": _clean_db_env("DB_USER", "root"),
            "PASSWORD": _clean_db_env("DB_PASSWORD", ""),
            "HOST": _clean_db_env("DB_HOST", "127.0.0.1"),
            "PORT": _clean_db_env("DB_PORT", "3306"),
            "OPTIONS": {
                "charset": "utf8mb4",
                "init_command": "SET sql_mode='STRICT_TRANS_TABLES'",
                **({"ssl": {}} if _clean_db_env("DB_SSL").lower() in ("true", "1", "yes") else {}),
            },
            "CONN_MAX_AGE": int(_clean_db_env("DB_CONN_MAX_AGE", "300") or 300),
            "CONN_HEALTH_CHECKS": True,
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": ":memory:",
        }
    }

if _clean_db_env("SUB_DB_HOST"):
    DATABASES["substitute"] = {
        "ENGINE": "django.db.backends.mysql",
        "NAME": _clean_db_env("SUB_DB_NAME", "mentify"),
        "USER": _clean_db_env("SUB_DB_USER", "root"),
        "PASSWORD": _clean_db_env("SUB_DB_PASSWORD", ""),
        "HOST": _clean_db_env("SUB_DB_HOST", "127.0.0.1"),
        "PORT": _clean_db_env("SUB_DB_PORT", "3306"),
        "OPTIONS": {
            "charset": "utf8mb4",
            "init_command": "SET sql_mode='STRICT_TRANS_TABLES'",
            **({"ssl": {}} if _clean_db_env("SUB_DB_SSL").lower() in ("true", "1", "yes") else {}),
        },
        "CONN_MAX_AGE": int(_clean_db_env("SUB_DB_CONN_MAX_AGE", "300") or 300),
        "CONN_HEALTH_CHECKS": True,
    }

DATABASE_ROUTERS = ["blog.router.BlogDatabaseRouter"]


# ─── Custom User Model ────────────────────────────────────────────────────────
AUTH_USER_MODEL = "accounts.User"


# ─── Auth ─────────────────────────────────────────────────────────────────────
LOGIN_URL = "/accounts/login/"
LOGIN_REDIRECT_URL = "/prep/"
LOGOUT_REDIRECT_URL = "/"

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
        "OPTIONS": {"min_length": 8},
    },
    {"NAME": "accounts.password_validators.LetterAndNumberPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# ─── Internationalization ─────────────────────────────────────────────────────
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Africa/Nairobi"
USE_I18N = True
USE_TZ = True


# ─── Static Files ─────────────────────────────────────────────────────────────
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedStaticFilesStorage",
    },
}

# ─── Cloudflare R2 Object Storage ─────────────────────────────────────────────
CF_ACCESS_KEY_ID = (
    os.environ.get("CF_Access_Key_ID")
    or os.environ.get("CF_ACCESS_KEY_ID")
    or os.environ.get("CD_Access_Key_ID")
    or os.environ.get("CD_ACCESS_KEY_ID")
    or ""
).strip()
CF_SECRET_ACCESS_KEY = (
    os.environ.get("CF_Secret_Access_Key")
    or os.environ.get("CF_SECRET_ACCESS_KEY")
    or os.environ.get("CD_Secret_Access_Key")
    or os.environ.get("CD_SECRET_ACCESS_KEY")
    or ""
).strip()
CF_ENDPOINT = (
    os.environ.get("CF_Endpoint")
    or os.environ.get("CF_ENDPOINT")
    or os.environ.get("CD_Endpoint")
    or os.environ.get("CD_ENDPOINT")
    or ""
).strip()
CF_BUCKET_NAME = (
    os.environ.get("CF_BUCKET_NAME")
    or os.environ.get("CF_Bucket")
    or os.environ.get("CD_BUCKET_NAME")
    or os.environ.get("CD_Bucket")
    or ""
).strip()
CF_PUBLIC_URL = (
    os.environ.get("CF_PUBLIC_URL")
    or os.environ.get("CD_PUBLIC_URL")
    or ""
).strip().rstrip("/")
USE_CLOUDFLARE_R2 = bool(CF_ACCESS_KEY_ID and CF_SECRET_ACCESS_KEY and CF_ENDPOINT)

if USE_CLOUDFLARE_R2:
    STORAGES["default"] = {
        "BACKEND": "services.cloudflare_storage.CloudflareR2MediaStorage",
    }


# --- Caching -------------------------------------------------------------------------------
CACHES = {
    "default": {
        "BACKEND": os.environ.get(
            "CACHE_BACKEND",
            "django.core.cache.backends.locmem.LocMemCache",
        ),
        "LOCATION": os.environ.get("CACHE_LOCATION", "mentify-default-cache"),
        "TIMEOUT": int(os.environ.get("CACHE_TIMEOUT", "300")),
    }
}


# --- Media (local dev only - prod uses GitHub / Bunny) ------------------------------------------------
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"


# ─── Default Primary Key ──────────────────────────────────────────────────────
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# ─── Paystack ─────────────────────────────────────────────────────────────────
PAYSTACK_SECRET_KEY = os.environ.get("PAYSTACK_SECRET_KEY", "")
PAYSTACK_PUBLIC_KEY = os.environ.get("PAYSTACK_PUBLIC_KEY", "")
PAYSTACK_WEBHOOK_SECRET = os.environ.get("PAYSTACK_WEBHOOK_SECRET", "")
PAYSTACK_CALLBACK_URL = os.environ.get("PAYSTACK_CALLBACK_URL", "")
PAYSTACK_CURRENCY = os.environ.get("PAYSTACK_CURRENCY", "KES")


# ─── GitHub Uploads ───────────────────────────────────────────────────────────
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")
GITHUB_REPO = os.environ.get("GITHUB_REPO", "")        # e.g. "username/MENTIFY-uploads"
GITHUB_BRANCH = os.environ.get("GITHUB_BRANCH", "main")
GITHUB_UPLOAD_DIR = os.environ.get("GITHUB_UPLOAD_DIR", "uploads")
PREP_PDF_STORAGE_DIR = os.environ.get("PREP_PDF_STORAGE_DIR", "prep-pdfs")


# ─── Bunny Stream ─────────────────────────────────────────────────────────────
BUNNY_STREAM_LIBRARY_ID = os.environ.get("BUNNY_STREAM_LIBRARY_ID", "")
BUNNY_STREAM_API_KEY = os.environ.get("BUNNY_STREAM_API_KEY", "")
BUNNY_CDN_HOSTNAME = os.environ.get("BUNNY_CDN_HOSTNAME", "")   # e.g. "vz-xxx.b-cdn.net"
BUNNY_TOKEN_AUTH_KEY = os.environ.get("BUNNY_TOKEN_AUTH_KEY", "")  # for signed URLs


# ─── Platform ────────────────────────────────────────────────────────────────
PLATFORM_NAME = os.environ.get("PLATFORM_NAME", "Mentify")
BLOG_ENABLED = os.environ.get("BLOG_ENABLED", "0").strip().lower() in {"1", "true", "yes", "on"}

# ─── Django Unfold Admin Theme ────────────────────────────────────────────────
UNFOLD = {
    "SITE_TITLE": f"{PLATFORM_NAME} Admin",
    "SITE_HEADER": f"{PLATFORM_NAME} Administration",
    "SITE_SUBHEADER": "Tech School & Mentify Prep",
    "SITE_URL": "/",
    "SHOW_HISTORY": True,
    "SHOW_VIEW_ON_SITE": True,
    "COLORS": {
        "primary": {
            "50": "240 253 250",
            "100": "204 251 241",
            "200": "153 246 228",
            "300": "94 234 212",
            "400": "45 212 191",
            "500": "20 184 166",
            "600": "15 118 110",
            "700": "17 94 89",
            "800": "19 78 74",
            "900": "19 78 74",
            "950": "4 47 46",
        },
    },
}
PRIMARY_DOMAIN = os.environ.get("PRIMARY_DOMAIN", "mentify.study")
REDIRECT_DOMAINS = set(
    filter(
        None,
        [
            d.strip().lower()
            for d in os.environ.get(
                "REDIRECT_DOMAINS",
                "mlaudit.info,www.mlaudit.info,www.mentify.study",
            ).split(",")
        ],
    )
)
BASE_URL = os.environ.get("BASE_URL", "http://127.0.0.1:8000")

# Exact institutional student-mail domains may be added here as a comma-separated
# environment variable. Student-labelled Kenyan academic domains are also
# recognised in services.credit_service without accepting every .co.ke address.
STUDENT_EMAIL_DOMAINS = tuple(
    domain.strip().lower().lstrip("@")
    for domain in os.environ.get(
        "STUDENT_EMAIL_DOMAINS",
        "students.ku.ac.ke,students.uonbi.ac.ke,students.jkuat.ac.ke,students.must.ac.ke",
    ).split(",")
    if domain.strip()
)


# ─── Email (Resend.com) ───────────────────────────────────────────────────────
RESEND_API_KEY = os.environ.get("RESEND_API_KEY", "")
DEFAULT_FROM_EMAIL = (
    os.environ.get("FROM_EMAIL", "").strip()
    or os.environ.get("DEFAULT_FROM_EMAIL", "noreply@mentify.co.ke").strip()
)
SERVER_EMAIL = DEFAULT_FROM_EMAIL
# CONTACT_RECIPIENT_EMAIL: real inbox that can receive mail (not @mlaudit.info which has no MX).
# Render env var overrides this. Default is your Gmail so the fallback always works.
CONTACT_RECIPIENT_EMAIL = os.environ.get(
    "CONTACT_RECIPIENT_EMAIL", "techbidmarketplace@gmail.com"
).strip()

if RESEND_API_KEY:
    EMAIL_BACKEND = "services.resend_backend.ResendEmailBackend"
else:
    EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"


# ─── Cron Jobs ────────────────────────────────────────────────────────────────
CRONJOBS = [
    # Run hourly so the 72-hour trial and dated credit lots expire promptly.
    ("0 * * * *", "django.core.management.call_command", ["expire_prep_credits"]),
    # Run daily at 1:00 AM Nairobi time - flag/suspend expired subscriptions
    ("0 1 * * *", "django.core.management.call_command", ["check_expired_subscriptions"]),
]


# ─── Session ─────────────────────────────────────────────────────────────────
SESSION_COOKIE_AGE = 60 * 60 * 24 * 14  # 2 weeks
SESSION_COOKIE_HTTPONLY = True


# ─── Google OAuth ────────────────────────────────────────────────────────────
GOOGLE_CLIENT_ID = os.environ.get("GOOGLE_CLIENT_ID", "")
GOOGLE_CLIENT_SECRET = os.environ.get("GOOGLE_CLIENT_SECRET", "")
GOOGLE_REDIRECT_URI = os.environ.get("GOOGLE_REDIRECT_URI", "")

# ─── Admin Emails Whitelist ────────────────────────────────────────────────────
# Comma-separated list of emails that are automatically granted admin role.
# Add your email here and it will be promoted to admin on every login.
ADMIN_EMAILS = [
    e.strip().lower()
    for e in os.environ.get("ADMIN_EMAILS", "").split(",")
    if e.strip()
]
ADMIN_EMAILS_NOTIFICATIONS = [
    e.strip().lower()
    for e in os.environ.get("ADMIN_EMAILS_NOTIFICATIONS", "").split(",")
    if e.strip()
]


# ─── Mentify Prep & AI Configuration ─────────────────────────────────────────
DEEPSEEK_API = _clean_db_env("DEEPSEEK_API") or _clean_db_env("DEEPSEEK_API_KEY") or _clean_db_env("DEEPSEEK_KEY")
DEEPSEEK_BASE_URL = _clean_db_env("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
DEEPSEEK_CHAT_MODEL = os.environ.get("DEEPSEEK_CHAT_MODEL", "deepseek-chat")
DEEPSEEK_REASONER_MODEL = os.environ.get("DEEPSEEK_REASONER_MODEL", "deepseek-reasoner")
DEEPSEEK_ASSESSMENT_REVIEW_MODEL = os.environ.get("DEEPSEEK_ASSESSMENT_REVIEW_MODEL", "")
DEEPSEEK_REPAIR_MODEL = os.environ.get("DEEPSEEK_REPAIR_MODEL", "deepseek-chat")
MAX_TOKENS_EXPLANATION = int(os.environ.get("MAX_TOKENS_EXPLANATION", 3500))
MAX_TOKENS_REASONING = int(os.environ.get("MAX_TOKENS_REASONING", 4000))
PREP_CREDIT_TOKEN_UNIT = int(os.environ.get("PREP_CREDIT_TOKEN_UNIT", 1000))
PREP_CREDIT_PROMPT_BUFFER = int(os.environ.get("PREP_CREDIT_PROMPT_BUFFER", 2000))
PREP_USD_TO_KES_RATE = os.environ.get("PREP_USD_TO_KES_RATE", "130")
PREP_NET_KES_PER_CREDIT = os.environ.get("PREP_NET_KES_PER_CREDIT", "0.75")
PREP_AI_COST_MARGIN_MULTIPLIER = os.environ.get("PREP_AI_COST_MARGIN_MULTIPLIER", "2")
PREP_CHAT_RESERVE_MULTIPLIER = os.environ.get("PREP_CHAT_RESERVE_MULTIPLIER", "2")
PREP_OCR_CREDITS_PER_IMAGE_PAGE = int(os.environ.get("PREP_OCR_CREDITS_PER_IMAGE_PAGE", 5))

TOGETHERAI_API = (
    _clean_db_env("TOGETHERAI_API")
    or _clean_db_env("TOGETHER_API_KEY")
    or _clean_db_env("TOGETHER_API")
    or _clean_db_env("TOGETHERAI_API_KEY")
)
TOGETHERAI_ID = os.environ.get("TOGETHERAI_ID", "")
TOGETHER_VISION_MODEL = os.environ.get("TOGETHER_VISION_MODEL", "deepseek-ai/DeepSeek-V4.1-Flash-1017")
TOGETHER_REPAIR_MODEL = os.environ.get("TOGETHER_REPAIR_MODEL", "deepseek-ai/DeepSeek-V4.1-Flash")
TOGETHER_CHAT_MODEL = os.environ.get("TOGETHER_CHAT_MODEL", "deepseek-ai/DeepSeek-V4.1-Flash")
TOGETHER_MAX_PAGES_PER_RUN = int(os.environ.get("TOGETHER_MAX_PAGES_PER_RUN", 15))

# Automatically start worker threads in development when running runserver
ENABLE_LOCAL_PREP_WORKERS = os.environ.get("ENABLE_LOCAL_PREP_WORKERS", "true").lower() in ("1", "true")

# Local preparation may generate and validate shared topic notes. Production
# overrides this to keep learner requests strictly cache-only.
PREP_AUTOMATIC_NOTE_PREPARATION = os.environ.get(
    "PREP_AUTOMATIC_NOTE_PREPARATION", "true"
).lower() in ("1", "true")

# ─── Dedicated Background Worker Web Service (Option B) ───────────────────────
# When WORKER_SERVICE_URL is set (e.g. to https://eduai-worker.onrender.com),
# heavy document extraction jobs are delegated via internal webhook to the worker web service,
# freeing the main user-facing web dyno from CPU/RAM loads.
# In local development, leaving WORKER_SERVICE_URL empty falls back to local threads.
WORKER_SERVICE_URL = os.environ.get("WORKER_SERVICE_URL", "").rstrip("/")
INTERNAL_WORKER_SECRET = os.environ.get("INTERNAL_WORKER_SECRET", "mentify-internal-worker-secret-key-change-in-prod")
WORKER_REQUEST_TIMEOUT = float(os.environ.get("WORKER_REQUEST_TIMEOUT", "30.0"))
IS_WORKER_INSTANCE = os.environ.get("IS_WORKER_INSTANCE", "false").lower() in ("1", "true")

# Analytics (PostHog)
POSTHOG_API_KEY = os.environ.get("POSTHOG_API_KEY", "").strip()
POSTHOG_HOST = os.environ.get("POSTHOG_HOST", "https://us.i.posthog.com").strip().rstrip("/")
