"""Définir les profils associés aux utilisateurs."""

from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    """Associer un utilisateur à sa ville préférée."""
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='+',
    )
    favorite_city = models.CharField(max_length=64, blank=True)

    def __str__(self):
        """Retourner le nom d’utilisateur comme représentation textuelle du profil."""
        return self.user.username
