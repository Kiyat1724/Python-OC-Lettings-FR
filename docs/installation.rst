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

Dans l'environnement activé :

.. code-block:: console

   uv pip install -r requirements.txt
   uv pip check

Le fichier requirements.txt fixe les versions des dépendances
de l'application et de ses outils de vérification.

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

Installer les dépendances dédiées à la documentation :

.. code-block:: console

   uv pip install -r docs/requirements.txt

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
