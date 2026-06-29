from rest_framework import mixins, viewsets
from rest_framework.permissions import IsAuthenticated

from apps.urls.api.v1.filters import RedirectRuleFilter
from apps.urls.api.v1.permissions import IsRedirectRuleOwner
from apps.urls.api.v1.serializers.redirect_rules import (
    CreateRedirectRuleSerializer,
    RedirectRuleSerializer,
    UpdateRedirectRuleSerializer,
)
from apps.urls.models import RedirectRule
from apps.urls.services.redirect_rules import CreateRedirectRuleService


class RedirectRulesViewSet(
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    mixins.ListModelMixin,
    viewsets.GenericViewSet,
):
    queryset = RedirectRule.objects.all()
    permission_classes = (IsAuthenticated, IsRedirectRuleOwner)
    filterset_class = RedirectRuleFilter

    def get_queryset(self):
        if self.action in ("update", "partial_update", "destroy"):
            return super().get_queryset().filter(created_by=self.request.user)
        return super().get_queryset()

    def get_serializer_class(self):
        if self.action == "create":
            return CreateRedirectRuleSerializer
        if self.action in ("update", "partial_update"):
            return UpdateRedirectRuleSerializer
        return RedirectRuleSerializer
    
    def perform_create(self, serializer):
        instance = CreateRedirectRuleService().create(
            created_by=self.request.user,
            **serializer.validated_data,
        )
        serializer.instance = instance
