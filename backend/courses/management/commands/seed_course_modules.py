from django.core.management.base import BaseCommand

from courses.models import CourseModule
from courses.seed_data import MODULES


class Command(BaseCommand):
    help = "Seeds course modules from docs/course-map/module-map.md data."

    def handle(self, *args, **options):
        for module_data in MODULES:
            CourseModule.objects.update_or_create(
                code=module_data["code"],
                defaults={
                    **module_data,
                    "source_document": "docs/course-map/module-map.md",
                    "is_published": True,
                },
            )

        self.stdout.write(self.style.SUCCESS(f"Seeded {len(MODULES)} modules."))
