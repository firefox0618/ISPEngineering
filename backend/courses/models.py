from django.conf import settings
from django.db import models
from django.utils.text import slugify


class CourseModule(models.Model):
    class Track(models.TextChoices):
        PREP = "prep", "Prep"
        MAIN = "main", "Main"
        ADVANCED = "advanced", "Advanced"

    code = models.CharField(max_length=4, unique=True)
    order = models.PositiveSmallIntegerField(unique=True)
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    track = models.CharField(max_length=20, choices=Track.choices)
    duration_label = models.CharField(max_length=32)
    outcome = models.TextField()
    core_labs = models.TextField()
    exit_criteria = models.TextField()
    source_document = models.CharField(max_length=255, blank=True)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("order",)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.code}-{self.title}")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.code} — {self.title}"


class Lesson(models.Model):
    class LessonType(models.TextChoices):
        THEORY = "theory", "Теория"
        LAB = "lab", "Лабораторная"
        QUIZ = "quiz", "Тест"
        REFERENCE = "reference", "Материал"

    module = models.ForeignKey(CourseModule, related_name="lessons", on_delete=models.CASCADE)
    order = models.PositiveSmallIntegerField()
    title = models.CharField(max_length=255)
    summary = models.TextField(blank=True)
    lesson_type = models.CharField(max_length=16, choices=LessonType.choices, default=LessonType.THEORY)
    duration_minutes = models.PositiveSmallIntegerField(null=True, blank=True)
    source_document = models.CharField(max_length=255, blank=True)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ("order",)
        constraints = [
            models.UniqueConstraint(fields=("module", "order"), name="unique_lesson_order_per_module"),
        ]

    def __str__(self):
        return f"{self.module.code}.{self.order} — {self.title}"


class Enrollment(models.Model):
    class Status(models.TextChoices):
        ACTIVE = "active", "Активен"
        PAUSED = "paused", "На паузе"
        COMPLETED = "completed", "Завершен"

    user = models.OneToOneField(settings.AUTH_USER_MODEL, related_name="enrollment", on_delete=models.CASCADE)
    current_module = models.ForeignKey(CourseModule, null=True, blank=True, on_delete=models.SET_NULL)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.ACTIVE)
    enrolled_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} — {self.status}"


class ModuleProgress(models.Model):
    class Status(models.TextChoices):
        NOT_STARTED = "not_started", "Не начат"
        IN_PROGRESS = "in_progress", "В процессе"
        COMPLETED = "completed", "Завершен"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="module_progress", on_delete=models.CASCADE)
    module = models.ForeignKey(CourseModule, related_name="progress_entries", on_delete=models.CASCADE)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.NOT_STARTED)
    progress_percent = models.PositiveSmallIntegerField(default=0)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("user", "module"), name="unique_module_progress_per_user"),
        ]
        ordering = ("module__order",)

    def __str__(self):
        return f"{self.user.username} — {self.module.code} — {self.status}"
