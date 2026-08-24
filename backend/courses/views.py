from django.db.models import Count
from rest_framework import generics, permissions, response, views

from .models import CourseModule, Enrollment, ModuleProgress
from .serializers import CourseModuleDetailSerializer, CourseModuleListSerializer, EnrollmentSerializer, ModuleProgressSerializer


class CourseModuleListAPIView(generics.ListAPIView):
    serializer_class = CourseModuleListSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = CourseModule.objects.filter(is_published=True).annotate(lesson_count=Count("lessons"))
        track = self.request.query_params.get("track")
        if track:
            queryset = queryset.filter(track=track)
        return queryset


class CourseModuleDetailAPIView(generics.RetrieveAPIView):
    serializer_class = CourseModuleDetailSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"

    def get_queryset(self):
        return CourseModule.objects.filter(is_published=True).prefetch_related("lessons")


class EnrollAPIView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        enrollment, created = Enrollment.objects.get_or_create(user=request.user)
        serializer = EnrollmentSerializer(enrollment)
        return response.Response(serializer.data, status=201 if created else 200)


class MyLearningAPIView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, *args, **kwargs):
        enrollment = Enrollment.objects.filter(user=request.user).select_related("current_module").first()
        progress_entries = ModuleProgress.objects.filter(user=request.user).select_related("module")
        return response.Response(
            {
                "enrollment": EnrollmentSerializer(enrollment).data if enrollment else None,
                "progress": ModuleProgressSerializer(progress_entries, many=True).data,
            }
        )
