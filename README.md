# Orange County Lettings

Application Django de consultation de locations et de profils utilisateurs.

Projet réalisé dans le cadre du parcours Développeur Python d’OpenClassrooms.

## Environnement validé

- Python 3.14.7, indiqué dans `.python-version`
- Django 6.1.3
- SQLite
- Docker Desktop avec conteneurs Linux
- GitHub Actions pour l’intégration continue

Les dépendances sont déclarées dans `pyproject.toml`.
Le fichier `uv.lock` verrouille les versions résolues, y compris
les dépendances indirectes. Les groupes `dev` et `docs` regroupent
les outils de vérification et de documentation.

## Architecture

- `oc_lettings_site` : configuration du projet, accueil et pages d’erreur
- `lettings` : adresses et locations
- `profiles` : profils liés aux utilisateurs Django
- `templates` : templates HTML
- `static` : fichiers CSS, JavaScript, images et polices

## Installation locale

### Prérequis

- Git
- uv
- Un terminal PowerShell sous Windows, ou un shell sous Linux/macOS

### Récupérer le projet

```bash
git clone https://github.com/Kiyat1724/Python-OC-Lettings-FR.git
cd Python-OC-Lettings-FR
```

La branche principale et la branche par défaut du dépôt sont `main`.

### Créer l’environnement

```bash
uv venv --python 3.14.7 .venv-modern
```

Sous Windows PowerShell :

```powershell
.\.venv-modern\Scripts\Activate.ps1
```

Sous Linux/macOS :

```bash
source .venv-modern/bin/activate
```

Indiquer à uv le chemin de cet environnement dans le terminal actuel.

Sous Windows PowerShell :

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$PWD\.venv-modern"
```

Sous Linux/macOS :

```bash
export UV_PROJECT_ENVIRONMENT="$PWD/.venv-modern"
```

Installer les dépendances de l'application, des tests et de la documentation :

```bash
uv sync --locked --all-groups
```

L'option `--locked` refuse une installation si le verrouillage n'est plus
cohérent avec `pyproject.toml`. Redéfinir `UV_PROJECT_ENVIRONMENT` lors
de l'ouverture d'un nouveau terminal avant les commandes de projet uv.

Vérifier l’installation :

```bash
python --version
python -m django --version
uv lock --check
```

### Configurer les variables d’environnement

Django exige une clé secrète fournie par `DJANGO_SECRET_KEY`.

Dans PowerShell, après activation de l’environnement virtuel :

```powershell
$env:DJANGO_SECRET_KEY = python -c "import secrets; print(secrets.token_urlsafe(64))"
$env:DJANGO_DEBUG = "True"
$env:DJANGO_ALLOWED_HOSTS = "127.0.0.1,localhost"
```

Ces variables restent disponibles uniquement dans le terminal actuel.
Les redéfinir après ouverture d’un nouveau terminal. Générer une nouvelle
clé locale peut invalider les sessions existantes ; une reconnexion peut
être nécessaire.

Sous Linux/macOS :

```bash
export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(64))')"
export DJANGO_DEBUG=True
export DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```

Sans `DJANGO_DEBUG`, le débogage est désactivé par défaut.
Un fichier `.env` n’est pas chargé automatiquement par cette configuration.

Pour le déploiement, fournir une clé distincte et persistante via la
configuration de l’hébergeur. Ne pas l’enregistrer dans Git.

Vérifier la configuration après avoir défini les variables :

```bash
python manage.py check
```

### Préparer la base de données

Avant de migrer une base contenant des données importantes, en conserver
une sauvegarde.

Examiner puis appliquer les migrations :

```bash
python manage.py migrate --plan
python manage.py migrate
```

Une base neuve ne contient pas automatiquement les données de démonstration.

Les migrations de copie transfèrent les données des anciennes tables
lorsqu’elles existent et contiennent des enregistrements.

### Démarrer le site

```bash
python manage.py runserver
```

Accès :

- Accueil : http://127.0.0.1:8000/
- Locations : http://127.0.0.1:8000/lettings/
- Profils : http://127.0.0.1:8000/profiles/
- Administration : http://127.0.0.1:8000/admin/

Sur une base neuve, créer un administrateur :

```bash
python manage.py createsuperuser
```

Sur une base existante, utiliser un compte administrateur connu.

## Migrations et conservation des données

La séparation des applications suit cet ordre :

1. Création des modèles et des tables de `lettings` et `profiles`.
2. Copie des données avec `RunPython` et `bulk_create`.
3. Suppression des anciens modèles et tables après les migrations de copie.

Les identifiants sont conservés. Les adresses sont copiées avant les
locations afin de préserver leurs relations. Les profils conservent leurs
liens avec les utilisateurs.

La nouvelle version des migrations de copie a été rejouée sur une copie
d’une sauvegarde antérieure à la refonte.

La comparaison avant/après a confirmé :

- 6 adresses identiques ;
- 6 locations identiques ;
- 4 profils identiques ;
- aucune relation invalide ;
- suppression des anciennes tables.

Les migrations de copie ne fournissent pas de fonction de retour arrière.
Ne pas tenter un retour à un état antérieur sans stratégie de restauration.

Le réglage `DEFAULT_AUTO_FIELD = 'django.db.models.AutoField'` conserve
le type d’identifiant défini dans les migrations existantes.

## Tests et qualité

Exécuter les tests :

```bash
python -m pytest
```

Mesurer la couverture :

```bash
python -m pytest --cov --cov-report=term-missing
```

Vérifier le code :

```bash
python -m flake8
```

Vérifier la cohérence des modèles et des migrations sans créer de fichier :

```bash
python manage.py makemigrations --check --dry-run
```

### Derniers résultats validés

- 11 tests réussis
- 92 % de couverture des lignes dans le périmètre configuré
- Aucun signalement Flake8

Le fichier `.coveragerc` exclut les tests et les migrations du calcul.
Les points d’entrée ASGI et WSGI restent inclus.

Les tests couvrent notamment :

- les listes et les fiches de locations et de profils ;
- les représentations textuelles des modèles ;
- les ressources inexistantes ;
- les pages d’erreur 404 et 500.

La couverture mesure les lignes exécutées ; elle ne garantit pas que
tous les scénarios possibles sont vérifiés.

Les rapports de couverture ne sont pas versionnés.

## Docker : développement local

### Prérequis

Docker Desktop doit être démarré avec son moteur Linux.

Vérifier que les parties Client et Server répondent :

```bash
docker version
```

### Construire l’image

Depuis la racine du projet :

```bash
docker build -t oc-lettings:dev .
```

Le Dockerfile :

- utilise Python 3.14.7 ;
- installe les dépendances de production avec uv 0.12.13 depuis
  `pyproject.toml` et `uv.lock`, avec `uv sync --locked --no-dev` ;
- copie le code du projet dans l’image ;
- lance `docker_start.py` au démarrage du conteneur.

Le script `docker_start.py` :

1. applique les migrations avec `migrate --noinput` ;
2. collecte les fichiers statiques avec `collectstatic --noinput` ;
3. démarre Gunicorn sur le port défini par `PORT`, ou sur `8000` par défaut.

La clé `DJANGO_SECRET_KEY` est fournie au lancement du conteneur.
La construction de l’image ne nécessite pas de clé Django.

### Préparer une copie SQLite dédiée à Docker

Exemple pour Windows PowerShell, depuis la racine du projet.
Définir d’abord les variables de la section « Configurer les variables
d’environnement » dans ce même terminal.

La commande suivante crée `docker-local.sqlite3`. Elle refuse de remplacer
un fichier déjà présent :

```powershell
python -c "import sqlite3; from pathlib import Path; src = Path('oc-lettings-site.sqlite3').resolve(); dst = Path('docker-local.sqlite3').resolve(); assert src.is_file(), 'Base source introuvable'; assert not dst.exists(), 'Copie Docker deja presente : utiliser la copie existante ou choisir un autre nom'; source = sqlite3.connect(src.as_uri() + '?mode=ro', uri=True); target = sqlite3.connect(str(dst)); source.backup(target); target.close(); source.close(); print(dst)"
```

La source est ouverte en lecture seule. Le conteneur utilisera la copie.

### Créer et démarrer le conteneur

Si un conteneur nommé `oc-lettings-local` existe déjà, consulter la section
« Reprendre un conteneur existant ».

Pour une première création :

```powershell
$dockerDatabase = (Resolve-Path .\docker-local.sqlite3).Path
```

```powershell
docker run -d --name oc-lettings-local -p 127.0.0.1:8001:8000 -e DJANGO_SECRET_KEY -e DJANGO_DEBUG=True -e DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost --mount "type=bind,source=$dockerDatabase,target=/app/oc-lettings-site.sqlite3" oc-lettings:dev
```

Appliquer les migrations sur la copie montée :

```bash
docker exec oc-lettings-local python manage.py migrate --noinput
docker exec oc-lettings-local python manage.py migrate --check
```

Consulter les messages :

```bash
docker logs --tail 50 oc-lettings-local
```

Ouvrir http://127.0.0.1:8001/.

Le port 8001 de l’ordinateur est relié au port 8000 du conteneur.
Le service est publié uniquement sur l’interface locale.

### Reprendre un conteneur existant

```bash
docker ps -a
docker start oc-lettings-local
```

Arrêter le conteneur :

```bash
docker stop oc-lettings-local
```

`docker start` conserve le montage, les variables et l’image définis lors
de la création. Il ne récupère pas les nouvelles variables du terminal
et ne remplace pas la base montée par un autre fichier. Un conteneur
antérieur à la configuration par variables doit être recréé pour
utiliser la nouvelle image et ces paramètres.

Les données de la copie SQLite restent sur l’ordinateur après l’arrêt
ou la suppression du conteneur.

### Vérifier l’image sans monter de base locale

```bash
docker run --rm -e DJANGO_SECRET_KEY -e DJANGO_DEBUG=False -e DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost,testserver oc-lettings:dev python manage.py check
docker run --rm -e DJANGO_SECRET_KEY -e DJANGO_DEBUG=False -e DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost,testserver oc-lettings:dev python -m pytest --cov --cov-report=term-missing
```

Les tests utilisent leur propre base temporaire.

Après une modification du code ou de la configuration des tests,
reconstruire l’image pour y intégrer les nouveaux fichiers.

Reconstruire une image ne met pas à jour un conteneur déjà créé.

### Limites actuelles

Cette section décrit les essais locaux avec Docker.
Le conteneur utilise Gunicorn et WhiteNoise. La commande locale active
le débogage ; la procédure ci-dessous permet de vérifier le fonctionnement
avec `DEBUG=False`.

## Exécution locale avec Gunicorn et WhiteNoise

Le Dockerfile démarre désormais Gunicorn à la place de `runserver`.

WhiteNoise sert les fichiers statiques regroupés pendant la construction
avec `collectstatic`, y compris lorsque `DEBUG=False`.

Le nom d’un tag Docker ne change pas le comportement du Dockerfile :
une image reconstruite avec le tag `dev` utilisera également Gunicorn.

### Construire l’image

```powershell
docker build -t oc-lettings:prod .
```

La collecte utilise une clé factice limitée à la commande de construction.
Une clé d’exécution doit toujours être fournie au démarrage du conteneur.

### Créer un conteneur de vérification

Définir les variables d’environnement dans le terminal comme indiqué
dans la section d’installation locale.

Utiliser la copie SQLite dédiée, après avoir arrêté tout autre
conteneur qui l’utiliserait :

```powershell
$dockerDatabase = (Resolve-Path .\docker-local.sqlite3).Path
```

Pour une première création du conteneur :

```powershell
docker run -d --name oc-lettings-prod-check -p 127.0.0.1:8003:8000 -e DJANGO_SECRET_KEY -e DJANGO_DEBUG=False -e DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost --mount "type=bind,source=$dockerDatabase,target=/app/oc-lettings-site.sqlite3" oc-lettings:prod
```

Si ce conteneur existe déjà, utiliser `docker start` pour le reprendre
avec sa configuration initiale, plutôt que relancer `docker run`.

Vérifier les migrations :

```powershell
docker exec oc-lettings-prod-check python manage.py migrate --noinput
docker exec oc-lettings-prod-check python manage.py migrate --check
```

### Vérifier le fonctionnement

```powershell
docker logs --tail 30 oc-lettings-prod-check
curl.exe -I http://127.0.0.1:8003/
curl.exe -I http://127.0.0.1:8003/static/css/styles.css
```

Ouvrir http://127.0.0.1:8003/ et vérifier les pages, le style et
l’administration.

### État de préparation au déploiement

Gunicorn et WhiteNoise sont configurés et testés localement.
Le déploiement public, HTTPS, les secrets persistants et le stockage
durable doivent encore être configurés sur l’hébergement retenu.

## Surveillance avec Sentry

L’application utilise le SDK Sentry avec les intégrations Django et logging.

La surveillance est activée uniquement si la variable `SENTRY_DSN`
est renseignée. Sans DSN, aucun envoi Sentry n’est initialisé.

### Activer Sentry en local

Dans PowerShell, après avoir configuré les variables Django :

```powershell
$env:SENTRY_DSN = Read-Host "Collez votre DSN Sentry"
$env:SENTRY_ENVIRONMENT = "development"
```

Saisir le DSN complet à l’invite, puis appuyer sur Entrée.
Ne pas enregistrer sa valeur dans le code.

Le logger `oc_lettings` et ses enfants transmettent les messages de
niveau INFO ou supérieur. Les messages ERROR peuvent également créer
des événements dans Issues.

Les vues enregistrent un avertissement lorsqu’une location ou un profil
demandé est introuvable, puis conservent la réponse HTTP 404.

La collecte automatique des informations utilisateur, corps de requêtes,
cookies, en-têtes, paramètres de requête et variables locales est limitée
par la configuration `data_collection`.

### Vérifications réalisées

- Réception d’une exception RuntimeError de démonstration dans Issues.
- Réception d’un message INFO dans Logs.
- Réception des avertissements des vues pour les ressources introuvables.
- Réussite des 11 tests après intégration.

### Tests ordinaires sans transmission à Sentry

Dans PowerShell, retirer temporairement le DSN avant les tests :

```powershell
Remove-Item Env:SENTRY_DSN -ErrorAction SilentlyContinue
python -m pytest --cov --cov-report=term-missing --cov-fail-under=80
```

Pour réactiver Sentry, saisir à nouveau le DSN avec Read-Host.

La CI ne fournit pas de DSN et ne transmet donc pas les erreurs simulées
par les tests.

### Exécution dans Docker

Les variables du terminal ne sont pas transmises automatiquement au
conteneur. Pour activer Sentry, ajouter à la commande docker run :

```text
-e SENTRY_DSN -e SENTRY_ENVIRONMENT
```

Ces variables doivent être définies dans le terminal avant la création
du conteneur. Redémarrer un ancien conteneur ne change pas ses variables.

L’activation sur l’hébergement sera vérifiée lors du déploiement.

## Image publiée sur Docker Hub

Dépôt public : https://hub.docker.com/r/rouksaid/oc-lettings

Image vérifiée :

```text
rouksaid/oc-lettings:5ab62ae
```

Le tag `5ab62ae` identifie le commit utilisé pour construire cette image.

### Télécharger l’image

```powershell
docker pull rouksaid/oc-lettings:5ab62ae
```

### Exécuter l’image téléchargée

Définir d’abord `DJANGO_SECRET_KEY` dans le terminal comme indiqué
dans la section de configuration.

Préparer la copie `docker-local.sqlite3` avec la procédure précédente
et arrêter tout autre conteneur utilisant cette copie.

```powershell
$dockerDatabase = (Resolve-Path .\docker-local.sqlite3).Path
```

Pour une première création :

```powershell
docker run -d --name oc-lettings-hub-check -p 127.0.0.1:8004:8000 -e DJANGO_SECRET_KEY -e DJANGO_DEBUG=False -e DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost -e SENTRY_DSN= --mount "type=bind,source=$dockerDatabase,target=/app/oc-lettings-site.sqlite3" rouksaid/oc-lettings:5ab62ae
```

Sentry est désactivé pour ce contrôle.

Si la copie nécessite des migrations :

```powershell
docker exec oc-lettings-hub-check python manage.py migrate --noinput
```

Ouvrir http://127.0.0.1:8004/.

Pour reprendre ce même conteneur après un arrêt :

```powershell
docker start oc-lettings-hub-check
```

### Vérifications effectuées

- Téléchargement de l’image depuis Docker Hub.
- Vérification de la configuration Django.
- Réponse HTTP 200 pour l’accueil.
- Réponse HTTP 200 et type text/css pour la feuille de style.

L’image ne contient pas la base SQLite. Les données sont fournies
séparément par montage.

## Intégration continue

Le workflow `.github/workflows/ci.yml` s’exécute sur les push et les
pull requests.

Le job `quality` effectue les étapes suivantes :

1. Récupération du code.
2. Installation de Python à partir de `.python-version`.
3. Installation de uv 0.12.13.
4. Installation avec `uv sync --locked --all-groups`.
5. Vérification de la configuration Django.
6. Vérification des changements de modèles non migrés.
7. Analyse Flake8.
8. Collecte des fichiers statiques.
9. Tests avec un seuil automatisé de couverture de 80 %.
10. Construction de la documentation Sphinx, sans avertissement accepté.

Les commandes sont exécutées avec `uv run --no-sync` après la synchronisation.
La construction Docker est réservée au job `deploy`.
Ce job publie la même image sous les tags SHA du commit et `latest`.
Le Deploy Hook Render reçoit la référence contenant le SHA du commit.

Sentry est désactivé pendant ces vérifications pour éviter l’envoi
d’événements issus des tests.

Une étape en échec fait échouer le job.

### Publication et déploiement continus

Lors d’un push sur la branche `main`, le job de déploiement s’exécute
uniquement après la réussite du job de vérification.

Il effectue les opérations suivantes :

1. Connexion à Docker Hub avec les secrets GitHub Actions.
2. Construction de l’image Docker.
3. Publication dans `rouksaid/oc-lettings`, avec le SHA complet du commit
   comme tag.
4. Appel du Deploy Hook Render avec l’adresse exacte de cette image.

Les pull requests et les push sur les autres branches exécutent les
vérifications, sans publier d’image ni déclencher de déploiement.

Les secrets nécessaires sont :

- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`
- `RENDER_DEPLOY_HOOK_URL`

Leurs valeurs sont configurées dans les secrets du dépôt GitHub et ne
doivent pas être enregistrées dans les fichiers du projet.

Le succès du job de déploiement indique que Render a accepté la demande.
La fin du déploiement se vérifie dans Render avec le statut
« Deploy succeeded ».

Site public : https://oc-lettings-muti.onrender.com/

### Base de données

En local, l’application utilise SQLite lorsque `DATABASE_URL` est absente.

Sur Render, `DATABASE_URL` contient l’URL interne de la base PostgreSQL.
Cette valeur est configurée dans les variables d’environnement du service
web et ne doit pas être enregistrée dans Git.

Les migrations sont appliquées automatiquement au démarrage du conteneur.

Les données ont été transférées depuis SQLite vers PostgreSQL :
5 utilisateurs, 6 adresses, 6 locations et 4 profils.
Les listes et les fiches ont été vérifiées sur le site public.

La base Render utilise l’offre Free et expire le 30 décembre 2026.
Prévoir un export des données avant cette échéance.

Consulter les exécutions :

https://github.com/Kiyat1724/Python-OC-Lettings-FR/actions

## Consulter les données

Tables métier actuelles :

- `lettings_address`
- `lettings_letting`
- `profiles_profile`

Si la commande SQLite est installée :

```bash
sqlite3 oc-lettings-site.sqlite3
```

Puis, dans SQLite :

```sql
.tables
PRAGMA table_info(profiles_profile);
SELECT user_id, favorite_city FROM profiles_profile;
.quit
```
## Documentation

La documentation est publiée sur ReadTheDocs :

https://oc-lettings-kiyat1724.readthedocs.io/fr/latest/

Elle présente l’architecture, l’installation locale, les tests,
Docker et le déploiement sur Render.

## Vérification de Sentry en production

Sentry est configuré sur Render avec les variables `SENTRY_DSN`
et `SENTRY_ENVIRONMENT=production`. Leurs valeurs sont gérées
dans l’environnement du service.

La consultation d’une location et d’un profil inexistants affiche
la page 404 personnalisée et génère les avertissements suivants :

- `Location demandee introuvable.`
- `Profil demande introuvable.`

La réception de ces logs a été vérifiée dans Sentry.
Le détail de chaque log indique `environment: production`.

La réception d’une exception contrôlée a également été vérifiée
depuis le service Render avec la commande Django `verify_sentry`.
L’événement apparaît dans Sentry > Issues avec le message
`Projet 13 : verification controlee des exceptions Sentry`,
le niveau `error` et l’environnement `production`.

Cette exception est volontairement capturée et transmise à Sentry :
elle ne correspond pas à une panne du site.

Après vérification, la commande temporaire `python verify_sentry_start.py`
a été retirée du champ Docker Command de Render. Le démarrage normal
défini dans le Dockerfile a été rétabli. Le déploiement a réussi
et les 6 locations ainsi que les 4 profils sont toujours accessibles.
