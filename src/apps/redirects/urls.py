from django.urls import path

from apps.redirects.views.redirect import PrivateRedirectView, PublicRedirectView

urlpatterns = [
    path("public/<str:redirect_identifier>", PublicRedirectView.as_view(), name="redirect-public"),
    path("private/<str:redirect_identifier>", PrivateRedirectView.as_view(), name="redirect-private"),
]
