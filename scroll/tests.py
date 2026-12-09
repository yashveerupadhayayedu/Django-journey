from django.test import TestCase


class PostsViewTests(TestCase):
    def test_posts_returns_json(self):
        response = self.client.get("/scroll/posts?start=1&end=2")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/json")
        self.assertEqual(response.json(), {"posts": ["POST 1", "POST 2"]})
