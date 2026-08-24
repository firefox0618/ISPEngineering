import re
from functools import lru_cache
from pathlib import Path

from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.views.generic import TemplateView

from courses.models import CourseModule, Enrollment, Lesson, ModuleProgress

COURSE_OUTLINE_PATH = Path(__file__).resolve().parents[2] / "docs" / "course-topics-outline.md"

FIRST_LESSON_EXAMPLE = {
    "title": "Что такое сеть",
    "lead": "Сеть — это способ связать устройства так, чтобы они могли обмениваться данными по общим правилам и понятному маршруту.",
    "points": [
        "В сети устройства отправляют, принимают и пересылают информацию.",
        "Связь может быть проводной или беспроводной, но логика обмена остается одной и той же.",
        "Для работы сети нужны адресация, среда передачи, устройства и протоколы.",
    ],
    "example": "Простой пример: ноутбук отправляет запрос через домашний роутер, трафик проходит через сеть провайдера, доходит до сервера и возвращает ответ обратно пользователю.",
    "result": "После урока студент понимает, зачем вообще нужна сеть, какие задачи она решает и из каких базовых частей состоит.",
}


@lru_cache(maxsize=1)
def load_course_outline():
    if not COURSE_OUTLINE_PATH.exists():
        return []

    section_pattern = re.compile(r"^##\s+\d+\.\s+(.+)$")
    lesson_pattern = re.compile(r"^\d+\.\s+(.+)$")
    modules = []
    current_module = None

    for raw_line in COURSE_OUTLINE_PATH.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            continue

        section_match = section_pattern.match(line)
        if section_match:
            current_module = {
                "title": section_match.group(1).strip(),
                "lessons": [],
            }
            modules.append(current_module)
            continue

        lesson_match = lesson_pattern.match(line)
        if lesson_match and current_module is not None:
            current_module["lessons"].append(lesson_match.group(1).strip())

    return modules


class LandingPageView(TemplateView):
    template_name = "landing.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["module_count"] = len(load_course_outline()) or CourseModule.objects.filter(is_published=True).count()
        return context


class LoginPageView(TemplateView):
    template_name = "index.html"

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("workspace")
        return super().dispatch(request, *args, **kwargs)


class RegisterPageView(TemplateView):
    template_name = "register.html"

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("workspace")
        return super().dispatch(request, *args, **kwargs)


class WorkspacePageView(LoginRequiredMixin, TemplateView):
    template_name = "workspace.html"
    login_url = "/login/"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        outline_modules = load_course_outline()
        modules = list(
            CourseModule.objects.filter(is_published=True)
            .prefetch_related("lessons")
            .order_by("order")
        )
        enrollment = (
            Enrollment.objects.filter(user=self.request.user)
            .select_related("current_module")
            .first()
        )
        progress_entries = ModuleProgress.objects.filter(user=self.request.user).select_related("module")
        completed_module_count = progress_entries.filter(status=ModuleProgress.Status.COMPLETED).count()
        module_count = len(outline_modules)
        progress_percent = round((completed_module_count / module_count) * 100) if module_count else 0
        module_lookup = {module.id: module for module in modules}
        current_module = (
            module_lookup.get(enrollment.current_module_id)
            if enrollment and enrollment.current_module_id
            else (modules[0] if modules else None)
        )
        progress_map = {entry.module_id: entry.progress_percent for entry in progress_entries}
        current_module_order = current_module.order if current_module and current_module.order <= module_count else 1

        def build_outline_lessons(module_order, lesson_titles):
            return [
                {
                    "order": index,
                    "label": f"Модуль {module_order}.{index}",
                    "title": title,
                }
                for index, title in enumerate(lesson_titles, start=1)
            ]

        course_modules_nav = []
        for index, outline_module in enumerate(outline_modules, start=1):
            module = next((item for item in modules if item.order == index), None)
            lesson_items = build_outline_lessons(index, outline_module["lessons"])
            module_state = (
                "completed"
                if index < current_module_order
                else "current"
                if index == current_module_order
                else "locked"
            )
            for lesson in lesson_items:
                if module_state == "completed":
                    lesson["state"] = "completed"
                elif module_state == "current" and lesson["order"] == 1:
                    lesson["state"] = "current"
                else:
                    lesson["state"] = "locked"

            module_progress = progress_map.get(module.id, 0) if module else 0
            course_modules_nav.append(
                {
                    "id": module.id if module else None,
                    "code": module.code if module else str(index),
                    "label": f"Модуль {index}",
                    "title": outline_module["title"],
                    "track_label": module.get_track_display() if module else "Курс",
                    "duration_label": module.duration_label if module else "В процессе",
                    "lesson_count": len(lesson_items),
                    "progress_percent": module_progress,
                    "is_current": index == current_module_order,
                    "is_open": False,
                    "state": module_state,
                    "lessons": lesson_items,
                }
            )

        current_module_data = next(
            (module_data for module_data in course_modules_nav if module_data["is_current"]),
            (course_modules_nav[0] if course_modules_nav else None),
        )
        current_module_lessons = current_module_data["lessons"] if current_module_data else []
        current_lesson = next(
            (lesson for lesson in current_module_lessons if lesson["state"] == "current"),
            (current_module_lessons[0] if current_module_lessons else None),
        )
        username = self.request.user.username or self.request.user.email.split("@")[0]
        profile_initials = "".join(part[0] for part in username.replace("_", " ").split()[:2]).upper() or username[:2].upper()
        current_module_title = current_module_data["title"] if current_module_data else "Пока не выбран"
        current_module_label = current_module_data["label"] if current_module_data else "Модуль"
        current_module_outcome = (
            f"Модуль посвящен теме «{current_module_title}». Внутри {len(current_module_lessons)} уроков, которые идут по порядку от базовой логики к практическому применению."
            if current_module_data
            else "Материалы модуля будут доступны после выбора программы обучения."
        )
        current_module_track = current_module_title if current_module_data else "Курс"
        current_lesson_example = FIRST_LESSON_EXAMPLE if current_lesson and current_lesson["title"] == FIRST_LESSON_EXAMPLE["title"] else None

        context.update(
            {
                "modules": modules,
                "module_count": module_count,
                "completed_module_count": completed_module_count,
                "progress_percent": progress_percent,
                "enrollment_status": enrollment.get_status_display() if enrollment else "Не записан",
                "current_module_title": current_module_title,
                "current_module_label": current_module_label,
                "current_module_outcome": current_module_outcome,
                "current_module_track": current_module_track,
                "current_module_duration": current_module_data["duration_label"] if current_module_data else "В процессе",
                "current_lesson_title": current_lesson["title"] if current_lesson else "Введение в модуль",
                "current_module_lessons": current_module_lessons,
                "course_modules_nav": course_modules_nav,
                "current_module_topic_count": len(current_module_lessons),
                "current_lesson_example": current_lesson_example,
                "profile_initials": profile_initials,
                "profile_role": self.request.user.get_role_display(),
                "progress_count": progress_entries.count(),
            }
        )
        return context
