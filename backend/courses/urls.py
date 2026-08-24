from django.urls import path

from .views import CourseModuleDetailAPIView, CourseModuleListAPIView, EnrollAPIView, MyLearningAPIView

urlpatterns = [
    path("modules/", CourseModuleListAPIView.as_view(), name="module-list"),
    path("modules/<slug:slug>/", CourseModuleDetailAPIView.as_view(), name="module-detail"),
    path("enroll/", EnrollAPIView.as_view(), name="enroll"),
    path("me/", MyLearningAPIView.as_view(), name="my-learning"),
]
