# Orange County Lettings

Application Django permettant de consulter des locations immobilières,
leurs adresses et des profils utilisateurs.

Projet réalisé dans le cadre du parcours Développeur Python
d’OpenClassrooms.

## Liens du projet

- [Code source](https://github.com/Kiyat1724/Python-OC-Lettings-FR)
- [Site public](https://oc-lettings-muti.onrender.com/)
- [Documentation ReadTheDocs](https://oc-lettings-kiyat1724.readthedocs.io/fr/latest/)
- [Exécutions GitHub Actions](https://github.com/Kiyat1724/Python-OC-Lettings-FR/actions)
- [Images Docker Hub](https://hub.docker.com/r/rouksaid/oc-lettings)

## Environnement

- Python 3.14.7, indiqué dans `.python-version`
- Django 6.1.3
- uv 0.12.13
- SQLite en développement local
- PostgreSQL sur Render
- Docker avec conteneurs Linux
- Gunicorn et WhiteNoise
- GitHub Actions pour la CI/CD
- Sphinx et ReadTheDocs pour la documentation
- Sentry pour la surveillance

Les dépendances sont déclarées dans `pyproject.toml`.
Le fichier `uv.lock` verrouille les versions résolues, y compris les
dépendances indirectes.

Les groupes `dev` et `docs` regroupent les outils de vérification et de
documentation. Les installations utilisent directement ces fichiers avec
uv ; aucun fichier `requirements.txt` n’est nécessaire.

## Architecture

| Élément | Responsabilité |
| --- | --- |
| `oc_lettings_site` | Configuration Django, routage principal, accueil et gestion des erreurs |
| `lettings` | Modèles des adresses et locations, vues, URL, administration et tests |
| `profiles` | Modèle des profils, vues, URL, administration et tests |
| `templates` | Gabarits HTML, dont les pages 404 et 500 |
| `static` | CSS, JavaScript, images et polices |
| `docs` | Documentation Sphinx |
| `docker_start.py` | Migrations, collecte des fichiers statiques et lancement de Gunicorn |
| `.github/workflows/ci.yml` | Vérifications, construction, publication et demande de déploiement |

La refonte sépare les deux domaines métier dans les applications
`lettings` et `profiles`. Le projet conserve les parcours utilisateurs
et les données existantes.

Les URL applicatives sont nommées pour permettre leur utilisation avec
`reverse` et la balise Django `url`.

Le pluriel du modèle `Address` est défini avec `Meta.verbose_name_plural`
afin d’afficher correctement « Addresses » dans l’administration.

## Installation locale

Les commandes suivantes sont exécutées depuis la racine du dépôt.

### Prérequis

- Git
- uv
- PowerShell sous Windows, ou un shell sous Linux/macOS
- Docker Desktop avec son moteur Linux pour les procédures Docker

### Récupérer le projet

```bash
git clone https://github.com/Kiyat1724/Python-OC-Lettings-FR.git
cd Python-OC-Lettings-FR
```

La branche principale et la branche par défaut du dépôt sont `main`.

### Créer l’environnement Python

```bash
uv venv --python 3.14.7 .venv-modern
```

Sous Windows PowerShell :

```powershell
.\.venv-modern\Scripts\Activate.ps1
$env:UV_PROJECT_ENVIRONMENT = "$PWD\.venv-modern"
```

Sous Linux/macOS :

```bash
source .venv-modern/bin/activate
export UV_PROJECT_ENVIRONMENT="$PWD/.venv-modern"
```

Si un autre environnement virtuel est déjà actif, le désactiver avec
`deactivate` avant d’activer `.venv-modern`.

Installer les dépendances de l’application, des tests et de la
documentation :

```bash
uv sync --locked --all-groups
```

L’option `--locked` refuse une installation si le verrouillage n’est
plus cohérent avec `pyproject.toml`.

Redéfinir `UV_PROJECT_ENVIRONMENT` lors de l’ouverture d’un nouveau
terminal avant les commandes de projet uv.

Vérifier l’environnement :

```bash
uv run --no-sync python --version
uv run --no-sync python -m django --version
uv lock --check
```

Les commandes suivantes utilisent `uv run --no-sync` pour exécuter
les outils dans l’environnement préparé, sans nouvelle synchronisation.

### Configurer les variables d’environnement

Django exige une clé fournie par `DJANGO_SECRET_KEY`.

Sous Windows PowerShell :

```powershell
$env:DJANGO_SECRET_KEY = uv run --no-sync python -c "import secrets; print(secrets.token_urlsafe(64))"
$env:DJANGO_DEBUG = "True"
$env:DJANGO_ALLOWED_HOSTS = "127.0.0.1,localhost,testserver"
$env:SENTRY_DSN = ""
Remove-Item Env:DATABASE_URL -ErrorAction SilentlyContinue
```

Sous Linux/macOS :

```bash
export DJANGO_SECRET_KEY="$(uv run --no-sync python -c 'import secrets; print(secrets.token_urlsafe(64))')"
export DJANGO_DEBUG=True
export DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost,testserver
export SENTRY_DSN=
unset DATABASE_URL
```

Ces variables restent disponibles uniquement dans le terminal actuel.
Les redéfinir après l’ouverture d’un nouveau terminal.

Une nouvelle clé locale peut invalider les sessions existantes et
nécessiter une reconnexion.

Sans `DJANGO_DEBUG`, le débogage est désactivé par défaut.
Un fichier `.env` n’est pas chargé automatiquement.

En production, fournir une clé distincte et persistante dans
l’environnement de l’hébergeur. Ne pas enregistrer les secrets dans Git.

Vérifier la configuration :

```bash
uv run --no-sync python manage.py check
```

### Préparer la base de données

En local, SQLite est utilisée lorsque `DATABASE_URL` est absente.

Avant de migrer une base contenant des données importantes, conserver
une sauvegarde.

Examiner puis appliquer les migrations :

```bash
uv run --no-sync python manage.py migrate --plan
uv run --no-sync python manage.py migrate
```

Une base neuve ne contient pas automatiquement les données de
démonstration. Les migrations de copie transfèrent les données des
anciennes tables lorsque celles-ci contiennent des enregistrements.

### Démarrer le site

```bash
uv run --no-sync python manage.py runserver
```

| Page | Adresse locale |
| --- | --- |
| Accueil | http://127.0.0.1:8000/ |
| Locations | http://127.0.0.1:8000/lettings/ |
| Profils | http://127.0.0.1:8000/profiles/ |
| Administration | http://127.0.0.1:8000/admin/ |

Sur une base neuve, créer un administrateur :

```bash
uv run --no-sync python manage.py createsuperuser
```

Sur une base existante, utiliser un compte administrateur connu.

## Migrations et conservation des données

La séparation des applications suit cet ordre :

1. Création des modèles et tables de `lettings` et `profiles`.
2. Copie des données avec `RunPython` et `bulk_create`.
3. Suppression des anciens modèles et tables après les copies.

Fichiers principaux :

- `lettings/migrations/0001_initial.py`
- `lettings/migrations/0002_copy_existing_data.py`
- `profiles/migrations/0001_initial.py`
- `profiles/migrations/0002_copy_existing_data.py`
- `oc_lettings_site/migrations/0003_remove_old_models.py`

Les dépendances entre migrations définissent leur ordre d’exécution.
La suppression des anciens modèles attend les deux migrations de copie.

Les fonctions utilisent `apps.get_model` pour accéder aux modèles
historiques correspondant à l’étape de migration.

Les identifiants sont conservés. Les adresses sont copiées avant les
locations afin de préserver leurs relations. Les profils conservent
leurs liens avec les utilisateurs.

La procédure a été rejouée sur une copie d’une sauvegarde antérieure à
la refonte. La comparaison avant/après a confirmé :

- 6 adresses identiques ;
- 6 locations identiques ;
- 4 profils identiques ;
- aucune relation invalide ;
- la suppression des anciennes tables.

Ces opérations sont réalisées par les migrations Django, sans
création ni suppression manuelle des tables.

Les migrations de copie ne fournissent pas de fonction de retour arrière.
Une restauration nécessite une stratégie et une sauvegarde vérifiée.

Le réglage `DEFAULT_AUTO_FIELD = 'django.db.models.AutoField'` conserve
le type d’identifiant défini dans les migrations existantes.

Le transfert initial de SQLite vers PostgreSQL est une opération
distincte : `migrate` ne transfère pas automatiquement les données
entre ces deux bases.

## Tests et qualité

Configurer d’abord l’environnement et les variables Django comme
indiqué dans la section d’installation.

Désactiver Sentry dans le terminal de vérification :

```powershell
$env:SENTRY_DSN = ""
```

Exécuter les tests :

```bash
uv run --no-sync python -m pytest
```

Mesurer la couverture et vérifier le seuil :

```bash
uv run --no-sync python -m pytest --cov --cov-report=term-missing --cov-fail-under=80
```

Vérifier le style :

```bash
uv run --no-sync python -m flake8
```

Vérifier la cohérence des modèles et des migrations sans créer de fichier :

```bash
uv run --no-sync python manage.py makemigrations --check --dry-run
```

### Résultats validés

Mesure locale du 9 décembre 2026 :

- 11 tests réussis ;
- 147 instructions mesurées, dont 27 non exécutées ;
- couverture exacte de 81,63 %, affichée à 82 % après arrondi ;
- seuil automatisé de 80 % atteint.

Flake8 a également été exécuté sans signalement lors des vérifications
du projet. `oc_lettings_site/views.py` n’est pas exclu du linting.

Le fichier `.coveragerc` exclut les tests et les migrations du calcul.
Les points d’entrée ASGI et WSGI restent inclus.

Les tests vérifient notamment :

- les listes et les fiches de locations et de profils ;
- les représentations textuelles des modèles ;
- les réponses aux ressources inexistantes ;
- les pages personnalisées 404 et 500.

Les requêtes effectuées avec le client de test Django vérifient ensemble
le routage, les vues, les templates et, selon les cas, la base de test.

La couverture mesure les lignes exécutées. Elle ne garantit pas que
tous les scénarios possibles sont vérifiés.

Les rapports de couverture ne sont pas versionnés.

## Docker

### Construction de l’image

Démarrer Docker Desktop avec son moteur Linux et vérifier que les parties
Client et Server répondent :

```bash
docker version
```

Depuis la racine du projet :

```bash
docker build -t oc-lettings:dev .
```

Le Dockerfile :

- utilise Python 3.14.7 ;
- récupère uv 0.12.13 depuis son image versionnée ;
- copie `pyproject.toml` et `uv.lock` avant le code ;
- installe les dépendances avec
  `uv sync --locked --no-dev --no-cache` ;
- donne la priorité aux exécutables de `/app/.venv/bin` ;
- copie les fichiers autorisés par `.dockerignore` ;
- définit `docker_start.py` comme commande de démarrage.

L’image de production ne contient pas pytest ni les outils du groupe
`dev`. Les tests sont exécutés avant sa construction, en local et dans
le job `quality`.

La construction ne nécessite pas de clé Django.
`DJANGO_SECRET_KEY` est fournie au lancement du conteneur.

### Démarrage du conteneur

Le script `docker_start.py` :

1. applique les migrations avec `migrate --noinput` ;
2. collecte les fichiers statiques avec `collectstatic --noinput` ;
3. lance Gunicorn sur `PORT`, ou sur `8000` par défaut.

Si les migrations ou la collecte échouent, le démarrage s’interrompt.

WhiteNoise sert les fichiers statiques collectés au démarrage, y compris
lorsque `DEBUG=False`.

Le nom du tag ne modifie pas le comportement du Dockerfile :
une image appelée `dev` utilise également Gunicorn.

### Vérification avec une base neuve

Définir d’abord `DJANGO_SECRET_KEY` dans le terminal avec la procédure
d’installation locale.

Sous PowerShell :

```powershell
docker run --rm -d --name oc-lettings-check -p 127.0.0.1:8003:8000 -e DJANGO_SECRET_KEY -e DJANGO_DEBUG=False -e DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost -e SENTRY_DSN= oc-lettings:dev
```

Consulter les logs et attendre le démarrage de Gunicorn :

```powershell
docker logs --tail 60 oc-lettings-check
```

Vérifier l’accueil, les fichiers statiques et le Python utilisé :

```powershell
curl.exe -I http://127.0.0.1:8003/
curl.exe -I http://127.0.0.1:8003/static/css/styles.css
docker exec oc-lettings-check python -c "import sys; print(sys.executable)"
```

Résultats attendus :

- réponse HTTP 200 pour l’accueil ;
- réponse HTTP 200 pour la feuille de style ;
- exécutable Python `/app/.venv/bin/python`.

Ouvrir http://127.0.0.1:8003/.

Sans montage ni connexion PostgreSQL, le conteneur utilise une SQLite
neuve : les listes de locations et de profils sont donc vides.

Arrêter le conteneur :

```powershell
docker stop oc-lettings-check
```

L’option `--rm` supprime ce conteneur après son arrêt, avec sa base
interne de vérification.

### Utiliser une copie des données locales

Pour retrouver les données locales dans Docker, utiliser une copie
SQLite dédiée.

Depuis la racine du projet, la commande suivante crée
`docker-local.sqlite3` et refuse de remplacer un fichier existant :

```powershell
uv run --no-sync python -c "import sqlite3; from pathlib import Path; src = Path('oc-lettings-site.sqlite3').resolve(); dst = Path('docker-local.sqlite3').resolve(); assert src.is_file(), 'Base source introuvable'; assert not dst.exists(), 'Copie Docker deja presente : utiliser la copie existante ou choisir un autre nom'; source = sqlite3.connect(src.as_uri() + '?mode=ro', uri=True); target = sqlite3.connect(str(dst)); source.backup(target); target.close(); source.close(); print(dst)"
```

La source est ouverte en lecture seule.

Pour une première création du conteneur :

```powershell
$dockerDatabase = (Resolve-Path .\docker-local.sqlite3).Path
docker run -d --name oc-lettings-local -p 127.0.0.1:8001:8000 -e DJANGO_SECRET_KEY -e DJANGO_DEBUG=False -e DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost -e SENTRY_DSN= --mount "type=bind,source=$dockerDatabase,target=/app/oc-lettings-site.sqlite3" oc-lettings:dev
```

Les migrations sont appliquées automatiquement au démarrage sur cette
copie.

```powershell
docker logs --tail 60 oc-lettings-local
docker exec oc-lettings-local python manage.py migrate --check
```

Ouvrir http://127.0.0.1:8001/ pour vérifier les données, le style et
l’administration.

Ne pas utiliser simultanément cette copie dans plusieurs conteneurs.

Pour arrêter puis reprendre le même conteneur :

```powershell
docker stop oc-lettings-local
docker start oc-lettings-local
```

`docker start` conserve l’image, le montage et les variables définis lors
de la création. Il ne récupère pas les nouvelles variables du terminal
et ne remplace pas l’image.

La copie SQLite montée reste sur l’ordinateur après la suppression du
conteneur.

### Éviter les conflits de conteneurs

Lister les conteneurs existants :

```powershell
docker ps -a
```

Si le nom choisi existe déjà, reprendre le conteneur correspondant avec
`docker start`, ou choisir un autre nom pour une nouvelle création.

Après une modification du code, reconstruire l’image puis créer un
nouveau conteneur pour utiliser cette version.

## Images publiées sur Docker Hub

Dépôt public :

https://hub.docker.com/r/rouksaid/oc-lettings

La CI construit une seule image et la publie sous deux tags :

- le SHA complet du commit, pour identifier la version ;
- `latest`, pour la dernière image publiée.

### Télécharger la dernière image publiée

```powershell
docker pull rouksaid/oc-lettings:latest
```

### Récupérer l’image d’un commit précis

Dans le dépôt local, après la réussite de la publication par la CI
pour le commit courant :

```powershell
$shaImage = git rev-parse HEAD
$imagePubliee = "docker.io/rouksaid/oc-lettings:$shaImage"
docker pull $imagePubliee
```

Si le commit courant n’a pas encore été publié, attendre la réussite
du job `deploy` ou sélectionner le SHA complet d’un commit déjà publié.

### Lancer la même image localement

Définir d’abord `DJANGO_SECRET_KEY` dans le terminal.

```powershell
docker run --rm -d --name oc-lettings-hub-check -p 127.0.0.1:8004:8000 -e DJANGO_SECRET_KEY -e DJANGO_DEBUG=False -e DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost -e SENTRY_DSN= $imagePubliee
docker logs --tail 60 oc-lettings-hub-check
```

Après le démarrage :

```powershell
curl.exe -I http://127.0.0.1:8004/
curl.exe -I http://127.0.0.1:8004/static/css/styles.css
```

Ouvrir http://127.0.0.1:8004/.

Cette procédure réutilise l’image publiée sans reconstruction locale.
Sans montage de données, elle utilise une SQLite neuve.

Pour utiliser les données locales, ajouter le montage décrit dans la
section précédente.

Après vérification :

```powershell
docker stop oc-lettings-hub-check
```

## Intégration et déploiement continus

Le workflow `.github/workflows/ci.yml` s’exécute sur les push et les
pull requests.

### Job quality

Le job `quality` effectue les opérations suivantes :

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

Les commandes sont exécutées avec `uv run --no-sync` après la
synchronisation.

Sentry est désactivé afin de ne pas transmettre les événements simulés
par les vérifications.

Une étape en échec fait échouer le job.
Aucune image Docker n’est construite dans ce job.

### Job deploy

Lors d’un push sur `main`, `deploy` s’exécute uniquement après la
réussite de `quality`.

Il réalise les opérations suivantes :

1. Connexion à Docker Hub avec les secrets GitHub Actions.
2. Construction de l’image Docker.
3. Publication de cette même image sous les tags SHA complet et `latest`.
4. Appel du Deploy Hook Render avec la référence contenant le SHA complet.

Les pull requests et les push sur les autres branches exécutent les
vérifications, sans publier d’image ni demander de déploiement.

La configuration suivante limite les jobs de déploiement concurrents :

```yaml
concurrency:
  group: render-production
  cancel-in-progress: false
```

Un seul job du groupe s’exécute à la fois. Un nouveau lancement n’annule
pas le job déjà en cours. Cette configuration ne garantit pas que chaque
commit intermédiaire sera déployé si plusieurs exécutions s’accumulent.

### Secrets GitHub Actions

Les secrets nécessaires sont :

- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`
- `RENDER_DEPLOY_HOOK_URL`

Leurs valeurs sont configurées dans les paramètres du dépôt et ne
doivent pas être enregistrées dans Git.

Le succès du job `deploy` indique que Render a accepté la demande.
La réussite finale doit être vérifiée dans Render avec
`Deploy succeeded | Live`, puis sur le site public.

## Hébergement sur Render

Site public :

https://oc-lettings-muti.onrender.com/

L’application est déployée en HTTPS à partir de l’image Docker publiée
par GitHub Actions.

Les variables de production comprennent notamment :

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG=False`
- `DJANGO_ALLOWED_HOSTS`, avec le nom d’hôte du site public
- `DATABASE_URL`
- `SENTRY_DSN`
- `SENTRY_ENVIRONMENT=production`

Leurs valeurs sont gérées dans l’environnement du service Render.

`docker_start.py` utilise le port fourni par `PORT` lorsqu’il est défini.
Le champ Docker Command reste vide pour utiliser le démarrage normal
du Dockerfile.

### Base de données de production

`DATABASE_URL` contient l’adresse interne de PostgreSQL.

Les données persistent indépendamment du remplacement du conteneur web.
Les migrations sont appliquées automatiquement au démarrage.

Les données transférées et vérifiées comprennent :

- 5 utilisateurs ;
- 6 adresses ;
- 6 locations ;
- 4 profils.

Les listes, les fiches, les fichiers statiques et l’accès à
l’administration ont été vérifiés sur le site public.

### Limites de l’hébergement

Le service web Render utilise l’offre Free et peut se mettre en veille.
Le premier accès après une période d’inactivité peut être plus lent.

La base PostgreSQL Free est annoncée comme expirant le 30 décembre 2026.
Prévoir un export des données et une solution de maintien de la base
avant cette échéance.

## Démontrer le déploiement continu

1. Modifier le titre visible dans `templates/index.html`.
2. Vérifier le diff.
3. Créer un commit limité à ce fichier.
4. Pousser sur `main`.
5. Suivre la nouvelle exécution GitHub Actions.
6. Vérifier le déploiement du même SHA dans Render.
7. Actualiser le site public et montrer le titre modifié.
8. Télécharger l’image de ce SHA et la lancer localement si nécessaire.

Exemple de commandes Git :

```powershell
git diff --check
git diff -- templates/index.html
git add -- templates/index.html
git diff --cached --name-only
git commit -m "Démontrer le déploiement continu avec le titre de l'accueil"
git push
git rev-parse HEAD
```

Vérifier que seul le fichier prévu est préparé avant le commit.

Après la démonstration, rétablir le titre initial avec un nouveau commit
et un push, puis vérifier le nouveau déploiement.

### Diagnostiquer un incident

- Vérifier le SHA du commit et l’exécution concernée.
- Ouvrir le premier job et la première étape en échec.
- Consulter les logs GitHub Actions, puis ceux de Render si le
  déploiement a été demandé.
- Corriger la cause identifiée avant de relancer.
- Pour un incident transitoire, relancer le même workflow après examen
  des logs et vérifier à nouveau le résultat complet.

Lors d’une répétition, un dépassement de délai est survenu dans
`Set up job`, avant les tests. La relance du même commit a ensuite réussi
sans modification du code. La cause exacte n’a pas été établie.

## Surveillance avec Sentry

L’application utilise le SDK Sentry avec les intégrations Django et
logging.

La surveillance est activée uniquement lorsque `SENTRY_DSN` est
renseignée. Sans DSN, aucun envoi Sentry n’est initialisé.

Le logger `oc_lettings` et ses enfants transmettent les messages de
niveau INFO ou supérieur. Les messages ERROR peuvent également créer
des événements dans Issues.

La collecte automatique des informations utilisateur, corps de requêtes,
cookies, en-têtes, paramètres de requête et variables locales est limitée
par la configuration `data_collection`.

### Activation locale

Après avoir configuré les variables Django dans PowerShell :

```powershell
$env:SENTRY_DSN = Read-Host "Collez votre DSN Sentry"
$env:SENTRY_ENVIRONMENT = "development"
```

Saisir le DSN à l’invite et ne pas l’enregistrer dans les fichiers du
projet. Éviter de l’afficher pendant un partage d’écran.

Pour activer Sentry dans un conteneur, ajouter à `docker run` :

```text
-e SENTRY_DSN -e SENTRY_ENVIRONMENT
```

Ces variables doivent être définies dans le terminal avant la création
du conteneur. Redémarrer un ancien conteneur ne change pas ses variables.

### Vérifications en production

Les vues enregistrent un avertissement lorsqu’une location ou un profil
demandé est introuvable, tout en conservant la réponse HTTP 404.

Les messages suivants ont été reçus dans Sentry avec l’environnement
`production` :

- `Location demandee introuvable.`
- `Profil demande introuvable.`

La réception d’une exception contrôlée a également été vérifiée depuis
Render avec la commande Django `verify_sentry`.

L’événement apparaît dans Issues avec le message :

```text
Projet 13 : verification controlee des exceptions Sentry
```

Cette exception est volontairement capturée et transmise à Sentry.
Elle ne correspond pas à une panne du site.

Après vérification, la commande temporaire a été retirée du champ
Docker Command de Render afin de rétablir le démarrage normal.

### Vérification d’une exception non gérée

Une exception `RuntimeError` non gérée a été déclenchée séparément dans
un processus local.

Elle a été reçue dans Sentry avec :

- le message `Projet 13 : verification exception non geree` ;
- l’environnement `verification-locale` ;
- le statut `Unhandled` ;
- `handled: false` ;
- le mécanisme `excepthook`.

Cette vérification locale est distincte de l’exception contrôlée
transmise depuis Render.

Lors de la consultation, sélectionner le bon projet, l’environnement
concerné et une période incluant l’événement.

### Tests sans transmission

Avant les tests ordinaires :

```powershell
$env:SENTRY_DSN = ""
uv run --no-sync python -m pytest --cov --cov-report=term-missing --cov-fail-under=80
```

Pour réactiver Sentry, saisir de nouveau le DSN dans le terminal.

La CI et la construction de la documentation désactivent Sentry afin
de ne pas transmettre leurs événements de simulation.

## Documentation

La documentation est publiée sur ReadTheDocs :

https://oc-lettings-kiyat1724.readthedocs.io/fr/latest/

Elle comprend :

- le fonctionnement métier et les parcours utilisateurs ;
- l’architecture et les relations entre les données ;
- l’installation et la configuration locale ;
- les tests et la couverture ;
- Docker, la CI/CD et le déploiement ;
- la surveillance et les limites d’hébergement ;
- la référence du code générée depuis les docstrings.

### Construire la documentation localement

Installer les groupes de dépendances puis construire les pages :

```bash
uv sync --locked --all-groups
uv run --no-sync python -m sphinx -E -b html -W --keep-going docs docs/_build/html
```

Sous Windows :

```powershell
Start-Process .\docs\_build\html\index.html
```

L’option `-W` traite les avertissements Sphinx comme des erreurs.

### Référence générée depuis les docstrings

L’extension `sphinx.ext.autodoc` importe les modules et extrait leurs
docstrings à partir des directives de `docs/reference.rst`.

`docs/conf.py` prépare Django avec une base SQLite en mémoire et
Sentry désactivé pour cette construction.

La référence publiée est accessible ici :

https://oc-lettings-kiyat1724.readthedocs.io/fr/latest/reference.html

La configuration `.readthedocs.yaml` définit la construction en ligne.
ReadTheDocs reconstruit la documentation à partir du dépôt connecté.

## Consulter les données locales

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

Les changements de structure sont gérés par les migrations Django.

## Précautions de versionnement

- Ne pas enregistrer de clé secrète, token, DSN ou adresse de connexion
  contenant un mot de passe.
- Ne pas ajouter les environnements virtuels, les rapports de couverture
  ou les pages HTML générées.
- Ne pas committer une modification locale de la base SQLite sans
  intention explicite de modifier les données livrées.
- Préparer les fichiers nécessaires avec `git add -- chemin/du/fichier`
  et vérifier `git diff --cached` avant chaque commit.
