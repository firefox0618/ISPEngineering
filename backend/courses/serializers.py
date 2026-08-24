from rest_framework import serializers

from .models import CourseModule, Enrollment, Lesson, ModuleProgress


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ("id", "order", "title", "summary", "lesson_type", "duration_minutes", "source_document")


class CourseModuleListSerializer(serializers.ModelSerializer):
    lesson_count = serializers.SerializerMethodField()

    def get_lesson_count(self, obj):
        annotated_value = getattr(obj, "lesson_count", None)
        if annotated_value is not None:
            return annotated_value
        return obj.lessons.count()

    class Meta:
        model = CourseModule
        fields = (
            "id",
            "code",
            "order",
            "title",
            "slug",
            "track",
            "duration_label",
            "outcome",
            "lesson_count",
        )


class CourseModuleDetailSerializer(serializers.ModelSerializer):
    lessons = LessonSerializer(many=True, read_only=True)

    class Meta:
        model = CourseModule
        fields = (
            "id",
            "code",
            "order",
            "title",
            "slug",
            "track",
            "duration_label",
            "outcome",
            "core_labs",
            "exit_criteria",
            "source_document",
            "lessons",
        )


class EnrollmentSerializer(serializers.ModelSerializer):
    current_module = CourseModuleListSerializer(read_only=True)

    class Meta:
        model = Enrollment
        fields = ("status", "enrolled_at", "updated_at", "current_module")


class ModuleProgressSerializer(serializers.ModelSerializer):
    module = CourseModuleListSerializer(read_only=True)

    class Meta:
        model = ModuleProgress
        fields = ("module", "status", "progress_percent", "started_at", "completed_at", "updated_at")
