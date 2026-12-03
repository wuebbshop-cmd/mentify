from django import template
from django.conf import settings

from services.github_service import github_public_url

register = template.Library()


@register.filter
def public_asset_url(value):
    val = str(value or "").strip()
    if not val:
        return ""
    if val.startswith(("/static/", "/media/", "http://", "https://")):
        return val
    return github_public_url(
        val,
        repo_name=getattr(settings, "GITHUB_REPO", ""),
        branch=getattr(settings, "GITHUB_BRANCH", "main"),
    ) or ""
