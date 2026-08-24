from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class WebPagesTests(TestCase):
    def test_landing_page_is_available(self):
        response = self.client.get(reverse("landing"))
        self.assertEqual(response.status_code, 200)

    def test_workspace_requires_authentication(self):
        response = self.client.get(reverse("workspace"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)

    def test_workspace_renders_for_authenticated_user(self):
        user = User.objects.create_user(username="workspaceuser", email="workspace@example.com", password="DemoPass123!")
        self.client.force_login(user)
        response = self.client.get(reverse("workspace"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Рабочее пространство")
