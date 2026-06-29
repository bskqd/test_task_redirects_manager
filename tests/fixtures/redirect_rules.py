from typing import Callable

import pytest

from apps.urls.models import RedirectRule

__all__ = ["redirect_rule_fixture"]


@pytest.fixture
def redirect_rule_fixture(user_fixture) -> Callable:
    def _redirect_rule_fixture(**kwargs) -> RedirectRule:
        kwargs.setdefault("redirect_url", "https://example.com")
        kwargs.setdefault("is_private", False)
        if "created_by" not in kwargs:
            kwargs["created_by"] = user_fixture()
        return RedirectRule.objects.create(**kwargs)

    return _redirect_rule_fixture
