import uuid


def test_create_project_positive(page):
    title = f"Test Project {uuid.uuid4().hex[:8]}"
    response = page.create_project(title)
    assert response.status_code == 201
    assert "id" in response.json()


def test_create_project_negative(page):
    response = page.create_project("")
    assert response.status_code == 400


def test_update_project_positive(page):
    title = f"Test Project {uuid.uuid4().hex[:8]}"
    created = page.create_project(title)
    project_id = created.json()["id"]

    new_title = f"Updated {uuid.uuid4().hex[:8]}"
    response = page.update_project(project_id, new_title)
    assert response.status_code == 200


def test_update_project_negative(page):
    response = page.update_project("nonexistent-id-12345", "New Title")
    assert response.status_code == 404


def test_get_project_positive(page):
    title = f"Test Project {uuid.uuid4().hex[:8]}"
    created = page.create_project(title)
    project_id = created.json()["id"]

    response = page.get_project(project_id)
    assert response.status_code == 200
    assert response.json()["title"] == title


def test_get_project_negative(page):
    response = page.get_project("nonexistent-id-12345")
    assert response.status_code == 404
