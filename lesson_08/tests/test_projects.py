"""Тесты API Yougile: методы /api-v2/projects."""

import json
from uuid import uuid4

ERROR_KEYS = ("error", "message", "errorMessage", "detail")


def get_error_message(response):
    """Достаёт текст ошибки из тела ответа (формат может отличаться)."""
    try:
        data = response.json()
    except ValueError:
        return response.text
    if isinstance(data, dict):
        for key in ERROR_KEYS:
            value = data.get(key)
            if value:
                if isinstance(value, list):
                    return " ".join(str(part) for part in value)
                return str(value)
    return json.dumps(data, ensure_ascii=False)


def new_title(prefix="autotest"):
    return "{}-{}".format(prefix, uuid4())


# ---------------------- Позитивные тесты ----------------------

def test_create_project(projects_api):
    """POST /projects создаёт проект и возвращает его id."""
    title = new_title("create")
    response = projects_api.create_project({"title": title})
    assert response.status_code == 201, response.text
    project_id = response.json()["id"]
    assert project_id
    try:
        fetched = projects_api.get_project(project_id)
        assert fetched.status_code == 200, fetched.text
        assert fetched.json()["title"] == title
    finally:
        projects_api.delete_project(project_id)


def test_update_project(projects_api, project):
    """PUT /projects/{id} меняет название проекта."""
    new_name = new_title("updated")
    response = projects_api.update_project(
        project["id"], {"title": new_name}
    )
    assert response.status_code == 200, response.text

    # Проверяем результат через GET — PUT может вернуть только {"id": ...}
    fetched = projects_api.get_project(project["id"])
    assert fetched.status_code == 200, fetched.text
    body = fetched.json()
    assert body["id"] == project["id"]
    assert body["title"] == new_name


def test_get_project(projects_api, project):
    """GET /projects/{id} возвращает данные созданного проекта."""
    response = projects_api.get_project(project["id"])
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["id"] == project["id"]
    assert body["title"] == project["title"]


# ---------------------- Негативные тесты ----------------------

def test_create_project_without_title(projects_api):
    """POST /projects без обязательного поля title -> 400."""
    response = projects_api.create_project({})
    assert response.status_code == 400, response.text
    assert get_error_message(response), response.text


def test_update_missing_project(projects_api):
    """PUT /projects/{id} для несуществующего id -> 404."""
    response = projects_api.update_project(
        str(uuid4()), {"title": new_title("ghost")}
    )
    assert response.status_code == 404, response.text
    assert get_error_message(response), response.text


def test_get_missing_project(projects_api):
    """GET /projects/{id} для несуществующего id -> 404."""
    response = projects_api.get_project(str(uuid4()))
    assert response.status_code == 404, response.text
    assert get_error_message(response), response.text
