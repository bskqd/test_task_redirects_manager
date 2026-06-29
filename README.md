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

```bash
cp .env.example .env.tests   # set DATABASE_URL host to tests-db
docker compose --env-file .env.tests -f docker-compose-tests.yml up --build --abort-on-container-exit --exit-code-from tests
```
