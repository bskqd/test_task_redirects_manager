from rest_framework import serializers

from apps.urls.models import RedirectRule


class RedirectRuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = RedirectRule
        fields = ("id", "created_at", "modified_at", "redirect_url", "is_private", "redirect_identifier")
        read_only_fields = ("id", "created_at", "modified_at", "redirect_identifier")


class CreateRedirectRuleSerializer(serializers.Serializer):
    redirect_url = serializers.URLField(required=True)
    is_private = serializers.BooleanField(required=True)

    def to_representation(self, instance):
        return RedirectRuleSerializer(instance).data


class UpdateRedirectRuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = RedirectRule
        fields = ("redirect_url", "is_private")
        extra_kwargs = {
            "redirect_url": {"required": False},
            "is_private": {"required": False},
        }

    def to_representation(self, instance):
        return RedirectRuleSerializer(instance).data
