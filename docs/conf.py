"""Configurer Sphinx et initialiser Django pour lire les docstrings."""

import os
import sys
from pathlib import Path

import django


# Permettre l'import des applications depuis la racine du dépôt.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

# Configuration réservée au processus de construction documentaire.
# Ne pas utiliser les secrets, la base ou Sentry de production.
os.environ.update(
    {
        'DJANGO_SETTINGS_MODULE': 'oc_lettings_site.settings',
        'DJANGO_SECRET_KEY': 'documentation-only-not-a-production-secret',
        'DJANGO_DEBUG': 'False',
        'DATABASE_URL': 'sqlite:///:memory:',
        'SENTRY_DSN': '',
    },
)

# Charger les applications avant d'importer leurs modèles avec autodoc.
django.setup()

project = 'Orange County Lettings'
author = 'Roukiat SAID HASSANI'
copyright = '2026, Roukiat SAID HASSANI'

language = 'fr'
root_doc = 'index'

extensions = [
    'sphinx.ext.autodoc',
]

autodoc_member_order = 'bysource'
autoclass_content = 'class'

exclude_patterns = [
    '_build',
    'Thumbs.db',
    '.DS_Store',
]

html_theme = 'sphinx_rtd_theme'
html_title = 'Orange County Lettings — Documentation'
