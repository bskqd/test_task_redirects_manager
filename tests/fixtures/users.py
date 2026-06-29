import uuid
from typing import Callable

import pytest

from apps.accounts.models import User

__all__ = ["user_fixture"]


@pytest.fixture
def user_fixture(db) -> Callable:
    def _user_fixture(**kwargs) -> User:
        kwargs.setdefault("username", f"user_{uuid.uuid4().hex[:10]}")
        kwargs.setdefault("password", "test-password-123")
        return User.objects.create_user(**kwargs)

    return _user_fixture
