Tests et qualité du code
============================================================

Préparer les vérifications
------------------------------------------------------------

Activer l'environnement virtuel et installer les dépendances comme
indiqué dans le guide d'installation.

DJANGO_SECRET_KEY doit être définie dans le terminal.
Pour ces vérifications locales, laisser DATABASE_URL absente afin
d'utiliser SQLite et ne pas cibler la base de production.

Désactiver les transmissions Sentry pendant les tests.

Sous PowerShell :

.. code-block:: powershell

   Remove-Item Env:SENTRY_DSN -ErrorAction SilentlyContinue

Sous Linux ou macOS :

.. code-block:: bash

   unset SENTRY_DSN

Vérifier la configuration Django
------------------------------------------------------------

.. code-block:: console

   python manage.py check
   python manage.py makemigrations --check --dry-run

La première commande recherche les problèmes de configuration.
La seconde vérifie que les modèles ne nécessitent pas de nouvelle
migration. Elle ne crée aucun fichier.

Analyser le style du code
------------------------------------------------------------

.. code-block:: console

   python -m flake8

La configuration se trouve dans setup.cfg.
La longueur maximale des lignes est fixée à 99 caractères.
Les migrations et les environnements virtuels sont exclus de l'analyse.

En l'absence d'erreur, Flake8 ne produit aucune sortie.

Exécuter les tests
------------------------------------------------------------

.. code-block:: console

   python -m pytest

Les tests sont répartis entre les applications :

* lettings/tests.py : listes, fiches, ressource introuvable et
  représentations textuelles des modèles.
* profiles/tests.py : listes, fiches, ressource introuvable et
  représentation textuelle des profils.
* oc_lettings_site/tests.py : pages d'erreur personnalisées 404 et 500.

pytest-django prépare une base de test distincte pour les tests
qui nécessitent un accès aux données.

La suite comporte actuellement 11 tests. Leur réussite ne garantit
pas l'absence de tous les défauts possibles.

Mesurer la couverture
------------------------------------------------------------

Collecter les fichiers statiques pour éviter l'avertissement
WhiteNoise lié à un dossier staticfiles absent :

.. code-block:: console

   python manage.py collectstatic --noinput

Exécuter les tests avec le seuil attendu :

.. code-block:: console

   python -m pytest --cov --cov-report=term-missing --cov-fail-under=80

Le fichier .coveragerc définit les applications mesurées et exclut
les tests ainsi que les migrations.

Le rapport indique les lignes exécutées et les lignes manquantes.
La couverture des branches n'est pas activée par cette commande.

Le seuil automatisé est de 80 %. Une couverture élevée ne remplace
pas la pertinence des assertions ni les essais du site en production.

Produire un rapport HTML
------------------------------------------------------------

.. code-block:: console

   python -m pytest --cov --cov-report=html --cov-fail-under=80

Ouvrir htmlcov/index.html dans un navigateur.

Les rapports de couverture et les fichiers temporaires ne doivent
pas être ajoutés au dépôt Git.

Vérifications automatisées
------------------------------------------------------------

GitHub Actions lance les contrôles sur les push et les pull requests.
Il prépare l'environnement avec uv sync --locked --all-groups, puis
exécute les commandes avec uv run --no-sync. La construction Sphinx
fait également partie des vérifications.

Les tests et les migrations sont exclus du calcul de couverture.
Le seuil automatisé est de 80 % ; le sujet demande un résultat
strictement supérieur à 80 %. Vérifier le pourcentage exact du rapport.

Si le job de vérification échoue, le job de publication et de
déploiement ne s'exécute pas.

Le déploiement est réservé aux push sur la branche main.
