from django.core.management.base import BaseCommand
from listings.models import Listing
import random

class Command(BaseCommand):
    help = 'Seed the database with sample listings'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')
        sample_listings = [
            {
                "title": "Seaside Apartment",
                "content": "A lovely apartment near the beach.",

            },
            {
                "title": "Mountain Cabin",
                "content": "Cozy cabin in the hills.",

            },
            {
                "title": "Urban Studio",
                "content": "Modern studio in the city center.",

            },
        ]

        for item in sample_listings:
            Listing.objects.create(**item)

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))
