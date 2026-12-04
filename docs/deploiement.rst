Docker et déploiement
============================================================

Fonctionnement de l'image
------------------------------------------------------------

Le Dockerfile utilise Python 3.14.7 et uv 0.12.13.
Les dépendances sont déclarées dans pyproject.toml et verrouillées
dans uv.lock. La commande uv sync --locked --no-dev les installe
dans /app/.venv. Les outils de développement et de documentation
ne sont pas installés dans l'image de production.

Le PATH contient /app/.venv/bin : Python et Gunicorn proviennent
ainsi de cet environnement.

Les environnements virtuels, les fichiers de configuration locaux,
les bases SQLite et les pages de documentation générées sont exclus
du contexte de construction par .dockerignore.

Aucune clé secrète Django n'est nécessaire pendant la construction.

Au démarrage, docker_start.py :

1. Applique les migrations.
2. Collecte les fichiers statiques.
3. Démarre Gunicorn.

Le serveur écoute sur le port défini par PORT, ou sur 8000 par défaut.
WhiteNoise sert les fichiers statiques collectés.

Construire une image locale
------------------------------------------------------------

Démarrer Docker Desktop et attendre que son moteur soit disponible.

Depuis la racine du projet :

.. code-block:: console

   docker version
   docker build -t oc-lettings:local .

Vérifier la présence de uv dans l'image :

.. code-block:: console

   docker run --rm oc-lettings:local uv --version

Lancer un conteneur de démonstration
------------------------------------------------------------

Dans PowerShell, créer une clé pour la session locale :

.. code-block:: powershell

   $env:DJANGO_SECRET_KEY = python -c "import secrets; print(secrets.token_urlsafe(64))"

Lancer le conteneur :

.. code-block:: powershell

   docker run --rm -d --name oc-lettings-demo -p 127.0.0.1:8006:8000 -e DJANGO_SECRET_KEY -e DJANGO_DEBUG=False -e DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost -e SENTRY_DSN= oc-lettings:local

Ouvrir http://127.0.0.1:8006/.

Cette commande crée une base SQLite dans le conteneur.
Les listes sont initialement vides. Les données de cette démonstration
ne sont pas conservées lorsque le conteneur est supprimé.

La commande utilise uniquement le port local 8006.
Les autres conteneurs doivent avoir des noms et des ports différents.

Consulter les logs et vérifier le service
------------------------------------------------------------

.. code-block:: console

   docker logs --tail 60 oc-lettings-demo
   docker exec oc-lettings-demo python manage.py migrate --check

Sous Windows :

.. code-block:: powershell

   curl.exe -I http://127.0.0.1:8006/
   curl.exe -I http://127.0.0.1:8006/static/css/styles.css

Les deux requêtes doivent répondre avec un statut HTTP 200.

Arrêter cette démonstration :

.. code-block:: console

   docker stop oc-lettings-demo

L'option --rm utilisée au lancement supprime le conteneur après son arrêt.

Publication sur Docker Hub
------------------------------------------------------------

Le dépôt d'images public est rouksaid/oc-lettings.

La CD publie une même image sous deux tags : le SHA complet du commit
et latest. Le SHA relie l'image à une version précise du code.
Le tag latest est mis à jour à chaque publication réussie par la pipeline.

Pour récupérer l'image publiée sous latest :

.. code-block:: console

   docker pull rouksaid/oc-lettings:latest

Pour récupérer une image publiée, remplacer SHA_COMPLET par le tag
visible dans Docker Hub :

.. code-block:: console

   docker pull rouksaid/oc-lettings:SHA_COMPLET

Pour l'exécuter, reprendre la commande de démonstration en remplaçant
oc-lettings:local par cette référence d'image.

Déploiement sur Render
------------------------------------------------------------

Le service web Render utilise une image existante provenant de Docker Hub.
Le nom du service est oc-lettings.

Les variables de configuration sont définies dans son menu Environment :

* DJANGO_SECRET_KEY : clé privée et persistante du service.
* DJANGO_DEBUG : False.
* DJANGO_ALLOWED_HOSTS : domaine autorisé du site.
* DATABASE_URL : URL interne de la base PostgreSQL Render.
* SENTRY_DSN : DSN Sentry, lorsque la surveillance est activée.
* SENTRY_ENVIRONMENT : production, lorsque Sentry est configuré.

Les valeurs secrètes ne doivent pas apparaître dans les fichiers,
les captures d'écran ou les logs.

La base oc-lettings-db et le service web sont dans la région Oregon.
Le conteneur applique les migrations avant de démarrer Gunicorn.

Le site public est accessible à l'adresse :

https://oc-lettings-muti.onrender.com/

Pipeline CI/CD
------------------------------------------------------------

Le workflow .github/workflows/ci.yml définit deux jobs.

Le job quality synchronise les dépendances avec uv sync --locked --all-groups.
Il vérifie Django, les migrations, le style du code, les tests,
la couverture et la construction Sphinx. Il ne construit pas d'image Docker.

Le job deploy dépend de la réussite de quality.
Il s'exécute uniquement pour un push sur main :

1. Connexion à Docker Hub.
2. Construction d'une image avec les tags SHA complet du commit et latest.
3. Publication des deux tags sur Docker Hub.
4. Appel du Deploy Hook Render avec imgURL contenant la référence SHA.

Les secrets GitHub nécessaires sont :

* DOCKERHUB_USERNAME.
* DOCKERHUB_TOKEN.
* RENDER_DEPLOY_HOOK_URL.

Le succès du job confirme l'acceptation de la demande par Render.
Vérifier ensuite le statut Deploy succeeded dans Render.

Vérifications après déploiement
------------------------------------------------------------

* Confirmer le tag de l'image dans le dernier déploiement Render.
* Vérifier les logs des migrations et le démarrage de Gunicorn.
* Ouvrir l'accueil, les listes et les fiches des deux applications.
* Vérifier l'accès à /static/css/styles.css.
* Contrôler que les données restent présentes après un redéploiement.

Lors d'un déploiement manuel ou d'un changement d'environnement,
vérifier la référence d'image utilisée : le tag enregistré dans les
paramètres du service peut différer de celui du dernier déploiement
déclenché par le hook.

Stockage des données
------------------------------------------------------------

En production, PostgreSQL est séparé du conteneur web.
Les données sont ainsi conservées lors du remplacement du conteneur.

L'URL interne sert aux connexions depuis le réseau Render.
L'URL externe permet les opérations autorisées depuis un ordinateur,
avec une connexion chiffrée.

Le transfert initial a conservé 5 utilisateurs, 6 adresses,
6 locations et 4 profils.

Ne pas relancer cet import sur une base déjà remplie sans procédure
de contrôle : un chargement de données peut modifier des enregistrements.

La base PostgreSQL Free expire le 30 décembre 2026.
Prévoir un export avant cette échéance.
Les exports contenant des données utilisateurs doivent rester privés
et hors du dépôt Git.
