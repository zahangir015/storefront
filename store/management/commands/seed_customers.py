from datetime import date, timedelta
import random
from django.core.management.base import BaseCommand
from faker import Faker
from store.models import Customer


def generate_phone_number(fake: Faker) -> str:
    phone = fake.phone_number()
    phone = ''.join(ch for ch in phone if ch.isdigit() or ch in '+-() ')[:20].strip()
    return phone or fake.numerify('##########')


def generate_birth_date(fake: Faker) -> date:
    start_date = date.today() - timedelta(days=365 * 70)
    end_date = date.today() - timedelta(days=365 * 18)
    return fake.date_between(start_date=start_date, end_date=end_date)


class Command(BaseCommand):
    help = 'Seed the store Customer table with fake data.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--count',
            type=int,
            default=20,
            help='Number of customers to create',
        )

    def handle(self, *args, **options):
        faker = Faker()
        count = options['count']
        created = 0

        for _ in range(count):
            first_name = faker.first_name()
            last_name = faker.last_name()
            email = faker.unique.email()
            phone_number = generate_phone_number(faker)
            birth_date = generate_birth_date(faker)
            membership = random.choice([
                Customer.MEMBERSHIP_BRONZE,
                Customer.MEMBERSHIP_SILVER,
                Customer.MEMBERSHIP_GOLD,
            ])

            Customer.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone_number=phone_number,
                birth_date=birth_date,
                membership=membership,
            )
            created += 1

        self.stdout.write(self.style.SUCCESS(f'Successfully created {created} customers.'))
