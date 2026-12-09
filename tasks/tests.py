from django.test import TestCase

from . import views


class AddTaskTests(TestCase):
    def test_post_adds_task(self):
        original_tasks = views.tasks.copy()
        self.addCleanup(views.tasks.__setitem__, slice(None), original_tasks)

        response = self.client.post("/tasks/add", {"task": "test task"})

        self.assertEqual(response.status_code, 200)
        self.assertIn("test task", views.tasks)
