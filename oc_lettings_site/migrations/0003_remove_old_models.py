"""Supprimer les anciens modèles après la copie de leurs données."""

from django.db import migrations


class Migration(migrations.Migration):

    """Décrire les opérations et dépendances de cette migration."""
    dependencies = [
        ('oc_lettings_site', '0002_auto_20261029_1655'),
        ('lettings', '0002_copy_existing_data'),
        ('profiles', '0002_copy_existing_data'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='letting',
            name='address',
        ),
        migrations.RemoveField(
            model_name='profile',
            name='user',
        ),
        migrations.DeleteModel(
            name='Address',
        ),
        migrations.DeleteModel(
            name='Letting',
        ),
        migrations.DeleteModel(
            name='Profile',
        ),
    ]
    