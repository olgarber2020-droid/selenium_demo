"""Общие фикстуры для тестов API Yougile."""

import os
from uuid import uuid4

import pytest

from api.client import DEFAULT_BASE_URL, YougileClient
from api.projects_api import ProjectsAPI


@pytest.fixture(scope="session")
def api_token():
    """API-ключ Yougile из переменной окружения."""
    token = os.getenv("YOUGILE_TOKEN", "").strip()
    if not token:
        pytest.skip(
            "Не задана переменная окружения YOUGILE_TOKEN "
            "(см. lesson_08/README.md)"
        )
    return token


@pytest.fixture(scope="session")
def client(api_token):
    """HTTP-клиент с авторизацией."""
    base_url = os.getenv("YOUGILE_BASE_URL", DEFAULT_BASE_URL)
    yougile_client = YougileClient(api_token, base_url=base_url)
    yield yougile_client
    yougile_client.close()


@pytest.fixture()
def projects_api(client):
    """Page Object раздела «Проекты»."""
    return ProjectsAPI(client)


@pytest.fixture()
def project(projects_api):
    title = "autotest-project-{}".format(uuid4())
    payload = {
        "title": title,
        "idempotencyKey": str(uuid4()),   # свой ключ на каждое создание
    }
    response = projects_api.create_project(payload)
    assert response.status_code == 201, response.text
    project_id = response.json()["id"]
    try:
        yield {"id": project_id, "title": title}
    finally:
        projects_api.delete_project(project_id)
