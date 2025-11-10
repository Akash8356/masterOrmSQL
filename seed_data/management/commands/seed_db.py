from django.core.management.base import BaseCommand
from faker import Faker
import random
from django.utils import timezone
from dataforgeAnalytics.models import (
    Organizations, Users, Projects, Events, EventProperties,
    Role, Permissions, RolePermission, UserRole,
    FeatureFlag, FlageEvalution
)

fake = Faker()


class Command(BaseCommand):
    help = "Seed database with sample data"

    def handle(self, *args, **kwargs):

        self.stdout.write(self.style.NOTICE("Seeding database..."))

        # 1. Organizations
        organizations = [
            Organizations(organization=fake.company())
            for _ in range(100)
        ]
        Organizations.objects.bulk_create(organizations)
        organizations = list(Organizations.objects.all())

        # 2. Users
        users = [
            Users(
                user_name=fake.user_name(),
                email=fake.email(),
                name=fake.first_name(),
                organizations_fk=random.choice(organizations)
            )
            for _ in range(100)
        ]
        Users.objects.bulk_create(users)
        users = list(Users.objects.all())

        # 3. Projects
        projects = [
            Projects(
                project_name=fake.catch_phrase(),
                slug=fake.slug(),
                metadata={"version": fake.word()}
            )
            for _ in range(100)
        ]
        Projects.objects.bulk_create(projects)
        projects = list(Projects.objects.all())

        # 4. Events
        events = [
            Events(
                event_type=random.choice(["click", "view", "submit"]),
                user_fk=random.choice(users),
                project_fk=random.choice(projects)
            )
            for _ in range(1000)
        ]
        Events.objects.bulk_create(events)
        events = list(Events.objects.all())

        # 5. Event Properties
        properties = [
            EventProperties(
                event_fk=random.choice(events),
                key=fake.word(),
                value=fake.sentence()
            )
            for _ in range(2000)
        ]
        EventProperties.objects.bulk_create(properties)

        # 6. Roles
        roles = [Role(name=n) for n in ["admin", "viewer", "editor"]]
        Role.objects.bulk_create(roles)
        roles = list(Role.objects.all())

        # 7. Permissions
        permissions = [
            Permissions(codename=f"perm_{i}", desc=fake.sentence())
            for i in range(10)
        ]
        Permissions.objects.bulk_create(permissions)
        permissions = list(Permissions.objects.all())

        # 8. RolePermission (M2M)
        RolePermission.objects.bulk_create([
            RolePermission(role=random.choice(roles), permission=random.choice(permissions))
            for _ in range(50)
        ])

        # 9. UserRole (M2M)
        UserRole.objects.bulk_create([
            UserRole(user_id=random.choice(users), role_id=random.choice(roles))
            for _ in range(100)
        ])

        # 10. Feature Flags
        feature_flags = [
            FeatureFlag(
                project_fk=random.choice(projects),
                key=f"ff_{i}",
                conditions={"rollout": random.randint(1, 100)}
            )
            for i in range(100)
        ]
        FeatureFlag.objects.bulk_create(feature_flags)
        feature_flags = list(FeatureFlag.objects.all())

        # 11. Flag Evaluations
        FlageEvalution.objects.bulk_create([
            FlageEvalution(
                feature_flag_id=random.choice(feature_flags),
                user_id=random.choice(users).user_id,
                result=random.choice([True, False])
            )
            for _ in range(500)
        ])

        self.stdout.write(self.style.SUCCESS("✅ Database seeded successfully!"))


# python manage.py migrate
# python manage.py runserver
# python manage.py seed_db

