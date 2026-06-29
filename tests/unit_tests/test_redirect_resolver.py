import pytest

from apps.redirects.services.resolver import ResolveRedirectService


@pytest.mark.django_db
def test_resolve_public_returns_public_rule(redirect_rule_fixture):
    rule = redirect_rule_fixture(is_private=False)
    found = ResolveRedirectService().resolve_public(rule.redirect_identifier)
    assert found is not None
    assert found.pk == rule.pk


@pytest.mark.django_db
def test_resolve_public_returns_none_for_private_rule(redirect_rule_fixture):
    rule = redirect_rule_fixture(is_private=True)
    found = ResolveRedirectService().resolve_public(rule.redirect_identifier)
    assert found is None


@pytest.mark.django_db
def test_resolve_private_returns_private_rule(redirect_rule_fixture):
    rule = redirect_rule_fixture(is_private=True)
    found = ResolveRedirectService().resolve_private(rule.redirect_identifier)
    assert found is not None
    assert found.pk == rule.pk


@pytest.mark.django_db
def test_resolve_private_returns_none_for_public_rule(redirect_rule_fixture):
    rule = redirect_rule_fixture(is_private=False)
    found = ResolveRedirectService().resolve_private(rule.redirect_identifier)
    assert found is None


@pytest.mark.django_db
def test_resolve_unknown_identifier():
    assert ResolveRedirectService().resolve_public("no-such-id") is None
    assert ResolveRedirectService().resolve_private("no-such-id") is None
