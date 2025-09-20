# events/management/commands/fetch_events.py
from django.core.management.base import BaseCommand
from events.fetcher import fetch_api, ADAPTERS

class Command(BaseCommand):
    help = "Fetch latest events from all adapters"

    def handle(self, *args, **options):
        for key in ADAPTERS:
            fetch_api(key)
        self.stdout.write(self.style.SUCCESS("Events fetched successfully."))
