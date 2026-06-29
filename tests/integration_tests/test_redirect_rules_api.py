import uuid

import pytest
from django.conf import settings

from apps.urls.models import RedirectRule

LIST_URL = "/url/"


def detail_url(pk) -> str:
    return f"/url/{pk}"


@pytest.mark.django_db
def test_create_requires_authentication(api_client):
    response = api_client.post(LIST_URL, {"redirect_url": "https://example.com", "is_private": False})
    assert response.status_code == 401


@pytest.mark.django_db
def test_list_requires_authentication(api_client):
    assert api_client.get(LIST_URL).status_code == 401


@pytest.mark.django_db
def test_retrieve_requires_authentication(api_client, redirect_rule_fixture):
    rule = redirect_rule_fixture()
    assert api_client.get(detail_url(rule.pk)).status_code == 401


@pytest.mark.django_db
def test_create_redirect_rule(authenticated_client_fixture, user_fixture):
    user = user_fixture()
    client = authenticated_client_fixture(user)

    response = client.post(LIST_URL, {"redirect_url": "https://example.com/page", "is_private": True})

    assert response.status_code == 201
    body = response.json()
    assert body["redirect_url"] == "https://example.com/page"
    assert body["is_private"] is True
    assert body["redirect_identifier"]
    assert len(body["redirect_identifier"]) == settings.REDIRECT_IDENTIFIER_LENGTH

    rule = RedirectRule.objects.get(id=body["id"])
    assert rule.created_by_id == user.id


@pytest.mark.django_db
def test_create_assigns_request_user_ignoring_payload(authenticated_client_fixture, user_fixture):
    owner = user_fixture()
    other = user_fixture()
    client = authenticated_client_fixture(owner)

    response = client.post(
        LIST_URL,
        {"redirect_url": "https://example.com", "is_private": False, "created_by": other.id},
    )

    assert response.status_code == 201
    rule = RedirectRule.objects.get(id=response.json()["id"])
    assert rule.created_by_id == owner.id


@pytest.mark.django_db
@pytest.mark.parametrize(
    "payload",
    [
        {"is_private": False},  # missing redirect_url
        {"redirect_url": "https://example.com"},  # missing is_private
        {"redirect_url": "not-a-url", "is_private": False},  # invalid url
    ],
)
def test_create_validation_errors(authenticated_client_fixture, user_fixture, payload):
    client = authenticated_client_fixture(user_fixture())
    response = client.post(LIST_URL, payload)
    assert response.status_code == 400


@pytest.mark.django_db
def test_list_is_paginated(authenticated_client_fixture, user_fixture, redirect_rule_fixture):
    user = user_fixture()
    redirect_rule_fixture(created_by=user)
    redirect_rule_fixture(created_by=user)

    response = authenticated_client_fixture(user).get(LIST_URL)

    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 2
    assert len(body["results"]) == 2


@pytest.mark.django_db
def test_list_filter_by_is_private(authenticated_client_fixture, user_fixture, redirect_rule_fixture):
    user = user_fixture()
    private_rule = redirect_rule_fixture(created_by=user, is_private=True)
    redirect_rule_fixture(created_by=user, is_private=False)
    client = authenticated_client_fixture(user)

    private_results = client.get(LIST_URL, {"is_private": "true"}).json()["results"]
    assert [r["id"] for r in private_results] == [str(private_rule.pk)]

    public_results = client.get(LIST_URL, {"is_private": "false"}).json()["results"]
    assert str(private_rule.pk) not in [r["id"] for r in public_results]
    assert len(public_results) == 1


@pytest.mark.django_db
def test_owner_can_retrieve_rule(authenticated_client_fixture, user_fixture, redirect_rule_fixture):
    user = user_fixture()
    rule = redirect_rule_fixture(created_by=user)

    response = authenticated_client_fixture(user).get(detail_url(rule.pk))

    assert response.status_code == 200
    assert response.json()["id"] == str(rule.pk)


@pytest.mark.django_db
def test_non_owner_cannot_retrieve_rule(authenticated_client_fixture, user_fixture, redirect_rule_fixture):
    rule = redirect_rule_fixture(created_by=user_fixture())
    response = authenticated_client_fixture(user_fixture()).get(detail_url(rule.pk))
    assert response.status_code == 403


@pytest.mark.django_db
def test_retrieve_unknown_rule_returns_404(authenticated_client_fixture, user_fixture):
    response = authenticated_client_fixture(user_fixture()).get(detail_url(uuid.uuid4()))
    assert response.status_code == 404


@pytest.mark.django_db
def test_owner_can_partial_update(authenticated_client_fixture, user_fixture, redirect_rule_fixture):
    user = user_fixture()
    rule = redirect_rule_fixture(created_by=user, redirect_url="https://old.example.com", is_private=False)

    response = authenticated_client_fixture(user).patch(
        detail_url(rule.pk), {"redirect_url": "https://new.example.com", "is_private": True}
    )

    assert response.status_code == 200
    rule.refresh_from_db()
    assert rule.redirect_url == "https://new.example.com"
    assert rule.is_private is True


@pytest.mark.django_db
def test_update_cannot_change_redirect_identifier(authenticated_client_fixture, user_fixture, redirect_rule_fixture):
    user = user_fixture()
    rule = redirect_rule_fixture(created_by=user)
    original_identifier = rule.redirect_identifier

    response = authenticated_client_fixture(user).patch(
        detail_url(rule.pk), {"redirect_identifier": "hacked"}
    )

    assert response.status_code == 200
    rule.refresh_from_db()
    assert rule.redirect_identifier == original_identifier


@pytest.mark.django_db
def test_update_invalid_url_returns_400(authenticated_client_fixture, user_fixture, redirect_rule_fixture):
    user = user_fixture()
    rule = redirect_rule_fixture(created_by=user)
    response = authenticated_client_fixture(user).patch(detail_url(rule.pk), {"redirect_url": "not-a-url"})
    assert response.status_code == 400


@pytest.mark.django_db
def test_non_owner_cannot_update_rule(authenticated_client_fixture, user_fixture, redirect_rule_fixture):
    rule = redirect_rule_fixture(created_by=user_fixture(), redirect_url="https://original.example.com")
    response = authenticated_client_fixture(user_fixture()).patch(
        detail_url(rule.pk), {"redirect_url": "https://hacked.example.com"}
    )
    assert response.status_code == 404
    rule.refresh_from_db()
    assert rule.redirect_url == "https://original.example.com"


@pytest.mark.django_db
def test_owner_can_delete_rule(authenticated_client_fixture, user_fixture, redirect_rule_fixture):
    user = user_fixture()
    rule = redirect_rule_fixture(created_by=user)

    response = authenticated_client_fixture(user).delete(detail_url(rule.pk))

    assert response.status_code == 204
    assert not RedirectRule.objects.filter(pk=rule.pk).exists()


@pytest.mark.django_db
def test_non_owner_cannot_delete_rule(authenticated_client_fixture, user_fixture, redirect_rule_fixture):
    rule = redirect_rule_fixture(created_by=user_fixture())
    response = authenticated_client_fixture(user_fixture()).delete(detail_url(rule.pk))
    assert response.status_code == 404
    assert RedirectRule.objects.filter(pk=rule.pk).exists()
