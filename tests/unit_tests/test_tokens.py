import pytest

from apps.accounts.services.tokens import RetrieveTokenService


@pytest.mark.django_db
def test_retrieve_token_success(user_fixture):
    user = user_fixture(password="correct-password")
    tokens = RetrieveTokenService().retrieve(username=user.username, password="correct-password")
    assert "access" in tokens
    assert "refresh" in tokens
    assert isinstance(tokens["access"], str)
    assert isinstance(tokens["refresh"], str)


@pytest.mark.django_db
def test_retrieve_token_wrong_password(user_fixture):
    user = user_fixture(password="correct-password")
    with pytest.raises(RuntimeError, match="Invalid credentials"):
        RetrieveTokenService().retrieve(username=user.username, password="wrong-password")


@pytest.mark.django_db
def test_retrieve_token_nonexistent_user():
    with pytest.raises(RuntimeError, match="Invalid credentials"):
        RetrieveTokenService().retrieve(username="ghost", password="whatever")
