"""Vérifier manuellement la transmission d'une exception à Sentry."""

import sentry_sdk
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    """Envoyer une exception contrôlée sans accéder à la base de données."""

    help = 'Envoyer une exception de démonstration à Sentry.'

    def handle(self, *args, **options):
        """Capturer l'exception et attendre la fin de la tentative d'envoi."""
        if not settings.SENTRY_DSN:
            raise CommandError('SENTRY_DSN absent : vérification annulée.')

        try:
            raise RuntimeError(
                'Projet 13 : verification controlee des exceptions Sentry'
            )
        except RuntimeError as error:
            event_id = sentry_sdk.capture_exception(error)

        sentry_sdk.flush(timeout=10)

        if not event_id:
            raise CommandError("Aucun identifiant d'événement Sentry obtenu.")

        self.stdout.write(f'Identifiant Sentry : {event_id}')
        self.stdout.write(
            'Vérifier la réception dans Sentry > Issues. '
            "L'identifiant seul ne garantit pas la réception."
        )
