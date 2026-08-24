from django.contrib import admin

from .models import CourseModule, Enrollment, Lesson, ModuleProgress


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 0


@admin.register(CourseModule)
class CourseModuleAdmin(admin.ModelAdmin):
    list_display = ("order", "code", "title", "track", "duration_label", "is_published")
    list_filter = ("track", "is_published")
    search_fields = ("code", "title")
    prepopulated_fields = {"slug": ("code", "title")}
    inlines = [LessonInline]


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("user", "status", "current_module", "enrolled_at")
    list_filter = ("status",)
    search_fields = ("user__username", "user__email")


@admin.register(ModuleProgress)
class ModuleProgressAdmin(admin.ModelAdmin):
    list_display = ("user", "module", "status", "progress_percent", "updated_at")
    list_filter = ("status", "module__track")
    search_fields = ("user__username", "module__code", "module__title")
