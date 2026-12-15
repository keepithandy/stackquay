from django.contrib.sessions.models import Session
from django.core.management.base import BaseCommand
from django.db import transaction

from core.models import AccessToken


class Command(BaseCommand):
    help = "Revoke all persisted API tokens and browser sessions after database recovery."

    @transaction.atomic
    def handle(self, *args, **options):
        tokens, _ = AccessToken.objects.all().delete()
        sessions, _ = Session.objects.all().delete()
        self.stdout.write(f"Revoked {tokens} API tokens and {sessions} browser sessions.")
