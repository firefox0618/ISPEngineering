from rest_framework import status
from rest_framework.test import APITestCase


class AuthApiTests(APITestCase):
    def test_register_and_login_flow(self):
        register_response = self.client.post(
            "/api/auth/register/",
            {
                "username": "student1",
                "email": "student1@example.com",
                "password": "StrongPass123!",
                "password_confirm": "StrongPass123!",
            },
            format="json",
        )
        self.assertEqual(register_response.status_code, status.HTTP_201_CREATED)
        self.assertIn("token", register_response.data)

        login_response = self.client.post(
            "/api/auth/login/",
            {
                "login": "student1",
                "password": "StrongPass123!",
            },
            format="json",
        )
        self.assertEqual(login_response.status_code, status.HTTP_200_OK)
        self.assertIn("token", login_response.data)
