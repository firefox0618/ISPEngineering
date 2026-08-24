from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from courses.models import Enrollment

User = get_user_model()


class Command(BaseCommand):
    help = "Creates or updates a demo student account."

    def handle(self, *args, **options):
        user, _ = User.objects.update_or_create(
            username="demo_student",
            defaults={
                "email": "demo_student@ispengineer.local",
                "first_name": "Demo",
                "last_name": "Student",
                "role": "student",
                "is_active": True,
            },
        )
        user.set_password("DemoPass123!")
        user.save()
        Enrollment.objects.get_or_create(user=user)
        self.stdout.write(self.style.SUCCESS("Demo user ready: demo_student / DemoPass123!"))
