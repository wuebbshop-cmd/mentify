"""
Zero-overhead PostHog reverse proxy (/ph-ingest/*).

Routes browser analytics requests through the app's own domain so privacy
extensions / ad blockers do not drop student activity, without slowing down
Django request workers:
- Static assets (/static/*, /array/*) are cached in-memory (1h) and served from RAM.
- Event ingestion POSTs (/e/, /i/v0/e/, /batch/, /s/, /capture/) are forwarded
  asynchronously on a bounded background thread pool and return 200 immediately.
- Flag/config POSTs use a pooled keep-alive session with a short 2.5s timeout.
"""
from concurrent.futures import ThreadPoolExecutor
import logging
import requests
from requests.adapters import HTTPAdapter
from django.conf import settings
from django.core.cache import cache
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

logger = logging.getLogger(__name__)

_SESSION = requests.Session()
_ADAPTER = HTTPAdapter(pool_connections=4, pool_maxsize=16)
_SESSION.mount("https://", _ADAPTER)
_SESSION.mount("http://", _ADAPTER)

_EXECUTOR = ThreadPoolExecutor(max_workers=4, thread_name_prefix="ph-proxy")

_ASYNC_INGEST_PREFIXES = ("e/", "e", "i/v0/e/", "i/v0/e", "batch/", "batch", "s/", "s", "capture/", "capture")
_ASSET_PREFIXES = ("static/", "array/")
_HOP_BY_HOP_HEADERS = frozenset({
    "connection",
    "keep-alive",
    "proxy-authenticate",
    "proxy-authorization",
    "te",
    "trailers",
    "transfer-encoding",
    "upgrade",
    "content-encoding",
    "content-length",
})


def _posthog_hosts() -> tuple[str, str]:
    api_host = getattr(settings, "POSTHOG_HOST", "https://us.i.posthog.com").rstrip("/")
    asset_host = (
        api_host
        .replace("://us.i.posthog.com", "://us-assets.i.posthog.com")
        .replace("://eu.i.posthog.com", "://eu-assets.i.posthog.com")
    )
    return api_host, asset_host


def _upstream_url(path: str, query_string: str) -> str:
    api_host, asset_host = _posthog_hosts()
    clean_path = path.lstrip("/")
    base = asset_host if clean_path.startswith(_ASSET_PREFIXES) else api_host
    url = f"{base}/{clean_path}"
    if query_string:
        url = f"{url}?{query_string}"
    return url


def _forward_headers(request) -> dict[str, str]:
    headers: dict[str, str] = {}
    if request.content_type:
        headers["Content-Type"] = request.content_type
    for meta_key, header_name in (
        ("HTTP_CONTENT_ENCODING", "Content-Encoding"),
        ("HTTP_USER_AGENT", "User-Agent"),
        ("HTTP_ORIGIN", "Origin"),
        ("HTTP_REFERER", "Referer"),
    ):
        val = request.META.get(meta_key)
        if val:
            headers[header_name] = val
    xff = request.META.get("HTTP_X_FORWARDED_FOR")
    remote = request.META.get("REMOTE_ADDR")
    if xff:
        headers["X-Forwarded-For"] = xff
    elif remote:
        headers["X-Forwarded-For"] = remote
    return headers


def _bg_post(url: str, body: bytes, headers: dict[str, str]) -> None:
    try:
        _SESSION.post(url, data=body, headers=headers, timeout=4.0)
    except Exception:
        pass


@csrf_exempt
def posthog_proxy_view(request, path: str = ""):
    if not getattr(settings, "POSTHOG_API_KEY", ""):
        return HttpResponse(status=204)

    clean_path = (path or "").lstrip("/")
    query_string = request.META.get("QUERY_STRING", "")
    url = _upstream_url(clean_path, query_string)
    headers = _forward_headers(request)

    # 1. Static JS & project config assets: serve from cache after first fetch
    if request.method == "GET" and clean_path.startswith(_ASSET_PREFIXES):
        cache_key = f"ph_asset:{clean_path}?{query_string}"
        cached = cache.get(cache_key)
        if cached is not None:
            body, content_type = cached
            resp = HttpResponse(body, status=200, content_type=content_type)
            resp["Cache-Control"] = "public, max-age=3600"
            return resp
        try:
            upstream = _SESSION.get(url, headers=headers, timeout=4.0)
            content_type = upstream.headers.get("Content-Type", "application/javascript")
            if upstream.status_code == 200:
                cache.set(cache_key, (upstream.content, content_type), 3600)
            resp = HttpResponse(upstream.content, status=upstream.status_code, content_type=content_type)
            resp["Cache-Control"] = "public, max-age=3600"
            return resp
        except Exception as exc:
            logger.debug("PostHog asset proxy error for %s: %s", clean_path, exc)
            return HttpResponse(status=204)

    # 2. Event ingestion POSTs: fire-and-forget on background thread (<1ms response)
    if request.method == "POST" and clean_path.startswith(_ASYNC_INGEST_PREFIXES):
        _EXECUTOR.submit(_bg_post, url, request.body, headers)
        return JsonResponse({"status": 1})

    # 3. Other endpoints (/flags/, /decide/, etc.): short-timeout pooled forward
    try:
        upstream = _SESSION.request(
            method=request.method,
            url=url,
            data=request.body if request.method in ("POST", "PUT", "PATCH") else None,
            headers=headers,
            timeout=2.5,
        )
        content_type = upstream.headers.get("Content-Type", "application/json")
        resp = HttpResponse(upstream.content, status=upstream.status_code, content_type=content_type)
        for k, v in upstream.headers.items():
            if k.lower() not in _HOP_BY_HOP_HEADERS and k.lower() != "content-type":
                resp[k] = v
        return resp
    except Exception as exc:
        logger.debug("PostHog proxy error for %s: %s", clean_path, exc)
        return JsonResponse({}, status=200)
