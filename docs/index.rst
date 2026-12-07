Orange County Lettings
============================================================

Cette documentation présente l'installation, l'architecture et
l'exploitation du projet Orange County Lettings.

Le site permet de consulter des locations et des profils utilisateurs.
Il est développé avec Django et déployé sous forme d'image Docker.

Guides pratiques
------------------------------------------------------------

.. toctree::
   :maxdepth: 2

   metier
   installation
   tests
   deploiement
   reference

Liens du projet
------------------------------------------------------------

* `Code source sur GitHub <https://github.com/Kiyat1724/Python-OC-Lettings-FR/tree/main>`_
* `Site public <https://oc-lettings-muti.onrender.com/>`_
* `Exécutions CI/CD <https://github.com/Kiyat1724/Python-OC-Lettings-FR/actions>`_
* `Images Docker Hub <https://hub.docker.com/r/rouksaid/oc-lettings>`_

Architecture
------------------------------------------------------------

Le projet est organisé en trois applications Django :

``oc_lettings_site``
   Configuration du projet, routage principal et page d'accueil.

``lettings``
   Modèles des adresses et des locations, vues, routes,
   administration et tests associés.

``profiles``
   Modèle des profils, vues, routes, administration et tests associés.

Les modèles métier sont définis dans les applications correspondantes.
Les migrations historiques conservent les étapes de la refonte.

Environnements
------------------------------------------------------------

En développement local, Django utilise SQLite lorsque la variable
``DATABASE_URL`` est absente.

Sur Render, ``DATABASE_URL`` contient l'adresse interne de la base
PostgreSQL. Sa valeur reste dans les variables d'environnement du service.

L'image Docker exécute Gunicorn. WhiteNoise sert les fichiers statiques.
Au démarrage, ``docker_start.py`` applique les migrations, collecte les
fichiers statiques, puis lance Gunicorn.

Intégration et déploiement continus
------------------------------------------------------------

GitHub Actions installe les dépendances depuis ``pyproject.toml``
et ``uv.lock`` avec uv. Il vérifie la configuration Django, les migrations,
le style du code, les tests avec un seuil de couverture de 80 %
et la construction de la documentation Sphinx.

Lors d'un push sur ``main``, après la réussite des vérifications,
un second job construit et publie l'image sur Docker Hub.
La même image reçoit le SHA complet du commit et le tag ``latest``.
La construction Docker est effectuée uniquement dans ce second job.

Ce job appelle ensuite le Deploy Hook Render pour demander
le déploiement de cette image. La réussite finale du déploiement
se vérifie dans Render.

Surveillance
------------------------------------------------------------

Sentry permet de suivre les erreurs et les messages de journalisation.
Son activation dépend de la présence de ``SENTRY_DSN``.

Les tests automatisés de la CI désactivent Sentry afin de ne pas
transmettre leurs événements de simulation.

Limites de l'hébergement
------------------------------------------------------------

Le service web Render utilise l'offre Free et peut se mettre en veille.

La base PostgreSQL Render Free expire le 30 décembre 2026.
Un export des données doit être prévu avant cette échéance.

Les clés secrètes, les tokens et les adresses de connexion contenant
des mots de passe ne doivent pas être enregistrés dans le dépôt.
