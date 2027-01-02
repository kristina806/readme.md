import os
import pytest
from project_page import ProjectPage


@pytest.fixture
def token():
    token = os.environ.get("YOUGILE_TOKEN")
    if not token:
        pytest.skip("YOUGILE_TOKEN не установлен")
    return token


@pytest.fixture
def page(token):
    return ProjectPage(token)
