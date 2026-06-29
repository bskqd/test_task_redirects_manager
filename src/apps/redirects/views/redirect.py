from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView

from apps.redirects.services.resolver import ResolveRedirectService
from apps.urls.models import RedirectRule


class PublicRedirectView(APIView):
    permission_classes = (AllowAny,)
    authentication_classes = ()

    def get(self, request, redirect_identifier: str, *args, **kwargs):
        rule = ResolveRedirectService().resolve_public(redirect_identifier)
        if not rule:
            get_object_or_404(RedirectRule, redirect_identifier=redirect_identifier, is_private=False)
        return HttpResponseRedirect(rule.redirect_url)


class PrivateRedirectView(APIView):
    permission_classes = (IsAuthenticated,)

    def get(self, request, redirect_identifier: str, *args, **kwargs):
        rule = ResolveRedirectService().resolve_private(redirect_identifier)
        if not rule:
            get_object_or_404(RedirectRule, redirect_identifier=redirect_identifier, is_private=True)
        return HttpResponseRedirect(rule.redirect_url)
