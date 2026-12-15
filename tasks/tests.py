import json

from django.test import TestCase

from .models import Task


class TaskApiTests(TestCase):
    def test_swagger_ui_and_openapi_schema(self):
        self.assertEqual(self.client.get("/api/docs/").status_code, 200)
        schema = self.client.get("/api/schema/").json()
        self.assertEqual(schema["openapi"], "3.0.3")
        self.assertIn("/api/tasks/{task_id}/", schema["paths"])

    def test_create_read_update_delete(self):
        response = self.client.post(
            "/api/tasks/",
            json.dumps({"title": "Practice", "priority": "high"}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 201)
        task_id = response.json()["id"]
        self.assertEqual(self.client.get(f"/api/tasks/{task_id}/").status_code, 200)

        response = self.client.patch(
            f"/api/tasks/{task_id}/",
            json.dumps({"status": "completed"}),
            content_type="application/json",
        )
        self.assertEqual(response.json()["status"], "completed")
        self.assertEqual(self.client.delete(f"/api/tasks/{task_id}/").status_code, 204)

    def test_filter_search_and_pagination(self):
        Task.objects.create(title="Practice API", status="pending")
        Task.objects.create(title="Other", status="completed")
        response = self.client.get("/api/tasks/?status=pending&search=API&page_size=1")
        self.assertEqual(response.json()["count"], 1)
        self.assertEqual(response.json()["results"][0]["title"], "Practice API")
