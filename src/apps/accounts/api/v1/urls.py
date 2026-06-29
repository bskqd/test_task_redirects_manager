from django.urls import path

from apps.accounts.api.v1.views.tokens import RetrieveTokenAPIView

urlpatterns = [
    path("", RetrieveTokenAPIView.as_view(), name="retrieve-token"),
]
