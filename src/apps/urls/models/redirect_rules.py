import uuid

from django.conf import settings
from django.core.validators import URLValidator
from django.db import models

from apps.mixins.models import DateCreatedMixin


def _generate_identifier() -> str:
    return uuid.uuid4().hex[:settings.REDIRECT_IDENTIFIER_LENGTH]


class RedirectRule(DateCreatedMixin):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    redirect_url = models.URLField(
        max_length=2048,
        validators=[URLValidator()],
        help_text="Destination URL",
    )
    is_private = models.BooleanField(
        help_text="If true, requires authentication to follow the redirect",
    )
    redirect_identifier = models.CharField(
        max_length=32,
        unique=True,
        default=_generate_identifier,
        editable=False,
        help_text="Short unique identifier exposed in redirect URLs",
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="redirect_rules",
        help_text="Owner who created the rule",
    )

    class Meta:
        verbose_name = "Redirect rule"
        verbose_name_plural = "Redirect rules"
        ordering = ("-created_at",)

    def __str__(self):
        return f"{self.redirect_identifier} - {self.redirect_url}"
