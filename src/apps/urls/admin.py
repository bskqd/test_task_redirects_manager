from django.contrib import admin

from apps.urls.models import RedirectRule


@admin.register(RedirectRule)
class RedirectRuleAdmin(admin.ModelAdmin):
    list_display = ("id", "redirect_identifier", "redirect_url", "is_private", "created_by", "created_at")
    list_filter = ("is_private",)
    search_fields = ("redirect_identifier", "redirect_url")
    readonly_fields = ("id", "redirect_identifier", "created_at", "modified_at")
