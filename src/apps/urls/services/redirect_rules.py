from apps.accounts.models import User
from apps.urls.models import RedirectRule


class CreateRedirectRuleService:
    def create(self, *, redirect_url: str, is_private: bool, created_by: User) -> RedirectRule:
        return RedirectRule.objects.create(
            redirect_url=redirect_url,
            is_private=is_private,
            created_by=created_by,
        )
