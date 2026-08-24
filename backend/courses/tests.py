from rest_framework import status
from rest_framework.test import APITestCase

from .models import CourseModule


class CourseApiTests(APITestCase):
    def setUp(self):
        CourseModule.objects.create(
            code="P1",
            order=1,
            title="Linux, CLI and tools",
            track=CourseModule.Track.PREP,
            duration_label="1 week",
            outcome="Студент уверенно работает в терминале.",
            core_labs="Linux navigation",
            exit_criteria="Собирает базовую диагностику хоста.",
            source_document="docs/course-map/module-map.md",
        )

    def test_module_list_endpoint(self):
        response = self.client.get("/api/courses/modules/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
