"""Vérifier Sentry puis démarrer normalement le service web."""

import os

import django
from django.core.management import call_command

from docker_start import main


if __name__ == '__main__':
    os.environ.setdefault(
        'DJANGO_SETTINGS_MODULE',
        'oc_lettings_site.settings',
    )
    django.setup()

    try:
        call_command('verify_sentry')
    except Exception as error:
        print(f'Échec de la vérification Sentry : {error}', flush=True)

    main()
