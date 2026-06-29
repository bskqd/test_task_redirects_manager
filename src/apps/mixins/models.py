from django.db import models
from django.utils import timezone


class DateCreatedMixin(models.Model):
    created_at = models.DateTimeField(default=timezone.now, blank=True, help_text="Creation datetime")
    modified_at = models.DateTimeField(auto_now=True, blank=True, help_text="Modification datetime")

    class Meta:
        abstract = True
