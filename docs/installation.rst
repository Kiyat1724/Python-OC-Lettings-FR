Installation locale
============================================================

Prérequis
------------------------------------------------------------

* Git.
* uv.
* Python 3.14.7, installable par uv.
* Un terminal PowerShell sous Windows ou un terminal sous Linux/macOS.

Docker est nécessaire uniquement pour l'exécution en conteneur.

Récupérer le projet
------------------------------------------------------------

Cloner la branche principale :

.. code-block:: console

   git clone --branch main https://github.com/Kiyat1724/Python-OC-Lettings-FR.git
   cd Python-OC-Lettings-FR

Créer l'environnement Python
------------------------------------------------------------

Créer un environnement isolé :

.. code-block:: console

   uv venv --python 3.14.7 .venv-modern

Sous Windows PowerShell, l'activer avec :

.. code-block:: powershell

   .\.venv-modern\Scripts\Activate.ps1

Si PowerShell bloque l'activation, autoriser les scripts uniquement
pour le terminal actuel, puis recommencer :

.. code-block:: powershell

   Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
   .\.venv-modern\Scripts\Activate.ps1

Sous Linux ou macOS :

.. code-block:: bash

   source .venv-modern/bin/activate

Vérifier l'interpréteur actif :

.. code-block:: console

   python --version
   python -c "import sys; print(sys.executable)"

Installer les dépendances
------------------------------------------------------------

Indiquer à uv le chemin de l'environnement dans le terminal actuel.

Sous Windows PowerShell :

.. code-block:: powershell

   $env:UV_PROJECT_ENVIRONMENT = "$PWD\.venv-modern"

Sous Linux ou macOS :

.. code-block:: bash

   export UV_PROJECT_ENVIRONMENT="$PWD/.venv-modern"

Synchroniser l'application et les groupes de tests et de documentation :

.. code-block:: console

   uv sync --locked --all-groups
   uv lock --check

Le fichier pyproject.toml déclare les dépendances directes.
Le fichier uv.lock verrouille les versions résolues, y compris
les dépendances indirectes. Les deux fichiers sont conservés dans Git.

L'option --locked refuse de modifier le verrouillage pendant l'installation.
Redéfinir UV_PROJECT_ENVIRONMENT dans chaque nouveau terminal avant
les commandes de projet uv, pour continuer à utiliser .venv-modern.

Après une modification volontaire des dépendances, uv lock met à jour
le verrouillage. Vérifier les changements et les tests avant publication.

Configurer Django
------------------------------------------------------------

Sous PowerShell :

.. code-block:: powershell

   $env:DJANGO_SECRET_KEY = python -c "import secrets; print(secrets.token_urlsafe(64))"
   $env:DJANGO_DEBUG = "True"
   $env:DJANGO_ALLOWED_HOSTS = "127.0.0.1,localhost"

Sous Linux ou macOS :

.. code-block:: bash

   export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(64))')"
   export DJANGO_DEBUG=True
   export DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost

Ces variables sont définies pour le terminal actuel.
Les redéfinir lors de l'ouverture d'un nouveau terminal.

Un fichier .env n'est pas chargé automatiquement par cette configuration.
Ne pas enregistrer de clé secrète dans le dépôt Git.

Choisir la base de données
------------------------------------------------------------

Lorsque DATABASE_URL est absente, Django utilise le fichier SQLite
oc-lettings-site.sqlite3 situé à la racine du projet.

Lorsqu'elle est fournie, Django utilise la connexion décrite par cette
URL. Sur Render, cette variable désigne la base PostgreSQL.

Pour le développement local décrit ici, laisser DATABASE_URL absente.
Ne pas utiliser les identifiants de production pour les tests ordinaires.

Préparer la base et démarrer le site
------------------------------------------------------------

Avant de migrer une base contenant des données importantes,
en conserver une sauvegarde.

Vérifier Django et appliquer les migrations :

.. code-block:: console

   python manage.py check
   python manage.py migrate --noinput

Démarrer le serveur de développement :

.. code-block:: console

   python manage.py runserver

Ouvrir http://127.0.0.1:8000/ dans le navigateur.
Les pages des locations et des profils sont accessibles depuis l'accueil.

Le serveur runserver est réservé au développement.
L'image Docker utilise Gunicorn.

Administration
------------------------------------------------------------

Pour créer son propre compte d'administration :

.. code-block:: console

   python manage.py createsuperuser

Suivre les instructions du terminal, puis ouvrir
http://127.0.0.1:8000/admin/.

Construire la documentation
------------------------------------------------------------

Les dépendances du groupe docs sont déjà installées avec --all-groups.
Pour resynchroniser cet environnement avant de construire la documentation :

.. code-block:: console

   uv sync --locked --all-groups

Construire les pages HTML en traitant les avertissements comme des erreurs :

.. code-block:: console

   python -m sphinx -b html -W --keep-going docs docs/_build/html

Ouvrir docs/_build/html/index.html dans un navigateur.
Les fichiers générés dans docs/_build sont exclus de Git.

Arrêter la session
------------------------------------------------------------

Arrêter le serveur avec Ctrl+C dans son terminal.

Pour quitter l'environnement virtuel :

.. code-block:: console

   deactivate
