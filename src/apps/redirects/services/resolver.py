from typing import Optional

from apps.urls.models import RedirectRule


class ResolveRedirectService:
    def resolve_public(self, identifier: str) -> Optional[RedirectRule]:
        return RedirectRule.objects.filter(redirect_identifier=identifier, is_private=False).first()

    def resolve_private(self, identifier: str) -> Optional[RedirectRule]:
        return RedirectRule.objects.filter(redirect_identifier=identifier, is_private=True).first()
