## Modules

- `apps.accounts` — custom user model and JWT token retrieval.
- `apps.urls` — CRUD API for `RedirectRule`, scoped to the authenticated owner.
- `apps.redirects` — public/private redirect resolution endpoints.

## Running

```bash
cp .env.example .env                                      # create env file and adjust values if needed
docker compose up -d --build                              # build and start the app and database
docker compose exec app python manage.py createsuperuser  # create a user to log in with
```

The app is served at `http://localhost:8000/` and the admin at `http://localhost:8000/admin/`.

## Tests

You can run tests either locally:

```bash
docker compose --env-file .env.tests -f docker-compose-tests.yml up --build --abort-on-container-exit --exit-code-from tests
```

or using the GitHub Actions

## Postman collection

There's also a Postman collection I used to verify everything, you can request access if needed: https://web.postman.co/workspace/My-Workspace~aeaba263-553c-4bca-8c32-db6388d54b6f/collection/13128747-51d94518-4967-4d1c-8b8a-4ea25b4818bd?action=share&source=copy-link&creator=13128747
