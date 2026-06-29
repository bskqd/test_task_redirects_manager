from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("retrieve-token/", include("apps.accounts.api.v1.urls")),
    path("url/", include("apps.urls.api.v1.urls")),
    path("redirect/", include("apps.redirects.urls")),
]
