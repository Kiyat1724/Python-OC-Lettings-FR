Référence du code
============================================================

Cette page est générée à partir des docstrings du code Python
avec l'extension Sphinx autodoc.

Les descriptions des modules, classes et fonctions proviennent
directement des sources. Leur mise à jour est prise en compte
lors de la prochaine construction de la documentation.

Modèles des locations
------------------------------------------------------------

.. automodule:: lettings.models

.. autoclass:: lettings.models.Address
   :members: __str__
   :special-members: __str__

.. autoclass:: lettings.models.Letting
   :members: __str__
   :special-members: __str__

Modèle des profils
------------------------------------------------------------

.. automodule:: profiles.models

.. autoclass:: profiles.models.Profile
   :members: __str__
   :special-members: __str__

Vue de l'accueil
------------------------------------------------------------

.. automodule:: oc_lettings_site.views
   :members: index

Vues des locations
------------------------------------------------------------

.. automodule:: lettings.views
   :members:
   :exclude-members: logger

Vues des profils
------------------------------------------------------------

.. automodule:: profiles.views
   :members:
   :exclude-members: logger

Routes du site
------------------------------------------------------------

Les modules suivants définissent les routes de l'application.
Leurs descriptions sont extraites de leurs docstrings.

.. automodule:: oc_lettings_site.urls

.. automodule:: lettings.urls

.. automodule:: profiles.urls

Démarrage du conteneur
------------------------------------------------------------

.. automodule:: docker_start
   :members: main

La construction de cette documentation importe le module,
mais n'exécute pas sa fonction de démarrage.

Vérification manuelle de Sentry
------------------------------------------------------------

.. automodule:: oc_lettings_site.management.commands.verify_sentry

.. autoclass:: oc_lettings_site.management.commands.verify_sentry.Command
   :members: handle

Cette référence décrit la commande. La construction documentaire
ne l'exécute pas et n'envoie pas d'événement à Sentry.
