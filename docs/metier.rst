Fonctionnement métier
============================================================

Objectif du site
------------------------------------------------------------

Orange County Lettings présente un catalogue de locations immobilières
et des profils utilisateurs.

Le visiteur peut consulter les informations disponibles depuis
la page d'accueil, sans authentification.

L'application propose une consultation des données. Elle ne propose
pas de réservation, de paiement ni de création de compte depuis
les pages publiques.

Utilisateurs et droits
------------------------------------------------------------

Visiteur
   Consulte les listes et les fiches des locations et des profils.

Utilisateur autorisé à administrer les données
   Accède à l'administration Django avec un compte disposant
   des droits nécessaires. Les opérations accessibles dépendent
   des permissions attribuées à ce compte.

Consulter les locations
------------------------------------------------------------

Depuis la page d'accueil :

1. Cliquer sur ``Lettings``.
2. Consulter la liste des locations.
3. Cliquer sur le titre d'une location.
4. Consulter sa fiche et son adresse.

Chaque location possède un titre et une adresse associée.

Une adresse comprend un numéro, une rue, une ville, un État,
un code postal et un code pays.

Consulter les profils
------------------------------------------------------------

Depuis la page d'accueil :

1. Cliquer sur ``Profiles``.
2. Consulter la liste des profils.
3. Cliquer sur un nom d'utilisateur.
4. Consulter les informations affichées sur sa fiche.

Chaque profil est associé à un utilisateur Django.
Il peut renseigner une ville préférée.

Les profils ne sont pas reliés aux locations dans le modèle actuel.
Le site ne présente donc pas de relation de propriétaire,
de locataire ou de réservation entre ces éléments.

Organisation des données
------------------------------------------------------------

``Address``
   Représente une adresse postale.

``Letting``
   Représente une location et référence une adresse par une relation
   un-à-un. Une adresse ne peut pas être associée à plusieurs locations
   dans ce modèle.

``Profile``
   Référence un utilisateur Django par une relation un-à-un
   et contient une ville préférée facultative.

``User``
   Modèle d'utilisateur fourni par Django. Un utilisateur peut exister
   sans profil associé.

La relation entre une location et son adresse est obligatoire.
La relation entre un profil et son utilisateur est obligatoire.

Administration des données
------------------------------------------------------------

L'administration est accessible à l'adresse ``/admin/``.

Un compte autorisé peut gérer les données selon les permissions
qui lui sont attribuées.

Les modèles métier sont enregistrés dans l'administration
de leurs applications respectives :

* ``lettings`` pour les adresses et les locations ;
* ``profiles`` pour les profils.

Le libellé pluriel du modèle d'adresse est ``Addresses``.

Les modifications effectuées dans l'administration sont répercutées
dans les pages publiques lors de leur consultation suivante.

Les suppressions doivent être effectuées avec attention :
la suppression d'une adresse entraîne celle de la location associée,
et la suppression d'un utilisateur entraîne celle de son profil.

Gestion des situations particulières
------------------------------------------------------------

Liste vide
   La page ne présente aucune entrée lorsque la base ne contient
   pas encore de location ou de profil.

Ressource inexistante
   Une location, un profil ou une URL introuvable produit
   une réponse HTTP 404 avec une page personnalisée.

Erreur interne
   Une erreur interne du serveur produit une réponse HTTP 500.
   Lorsque le débogage est désactivé, une page personnalisée
   est présentée au visiteur.

Les vues de détail journalisent les demandes de locations
et de profils inexistants. Lorsque Sentry est configuré,
ces messages permettent de suivre ces situations.

Données et environnements
------------------------------------------------------------

En développement local, le projet utilise SQLite lorsque
``DATABASE_URL`` est absente.

En production, PostgreSQL conserve les données indépendamment
du conteneur web.

Le transfert initial vers PostgreSQL a été vérifié avec :

* 5 utilisateurs ;
* 6 adresses ;
* 6 locations ;
* 4 profils.

Ces nombres décrivent le jeu de données transféré.
Ils ne constituent pas une limite de l'application.

Un conteneur de démonstration utilisant une nouvelle base SQLite
peut présenter des listes vides. Les migrations créent les tables,
mais ne récupèrent pas automatiquement les données de production.
