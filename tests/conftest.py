import subprocess

import pytest

from tests.fixtures import *  # noqa


result = subprocess.run("python /app/manage.py migrate", shell=True)
if result.returncode != 0:
    raise RuntimeError("Migrations are broken")


@pytest.fixture(scope="session")
def django_db_setup():
    pass
