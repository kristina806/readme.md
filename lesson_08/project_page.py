import requests


class ProjectPage:
    BASE_URL = "https://ru.yougile.com/api-v2/projects"

    def __init__(self, token):
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        }

    def create_project(self, title):
        return requests.post(
            self.BASE_URL,
            json={"title": title},
            headers=self.headers,
        )

    def update_project(self, project_id, title):
        return requests.put(
            f"{self.BASE_URL}/{project_id}",
            json={"title": title},
            headers=self.headers,
        )

    def get_project(self, project_id):
        return requests.get(
            f"{self.BASE_URL}/{project_id}",
            headers=self.headers,
        )
