"""Page Object для раздела API «Проекты»."""


class ProjectsAPI:
    """Методы работы с проектами Yougile."""

    RESOURCE = "/projects"

    def __init__(self, client):
        self.client = client

    def create_project(self, payload):
        return self.client.post(self.RESOURCE, json=payload)

    def update_project(self, project_id, payload):
        path = "{}/{}".format(self.RESOURCE, project_id)
        return self.client.put(path, json=payload)

    def get_project(self, project_id):
        path = "{}/{}".format(self.RESOURCE, project_id)
        return self.client.get(path)

    def delete_project(self, project_id):
        """В Yougile нет DELETE — проект помечается deleted=True."""
        return self.update_project(project_id, {"deleted": True})
