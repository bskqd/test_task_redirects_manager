from django_filters import rest_framework as filters

from apps.urls.models import RedirectRule


class RedirectRuleFilter(filters.FilterSet):
    is_private = filters.BooleanFilter(field_name="is_private")

    class Meta:
        model = RedirectRule
        fields = ("is_private",)
