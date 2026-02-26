import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


# ---------------------------------------------------------------------------
# Data migration helpers
# ---------------------------------------------------------------------------

def create_permissions_and_migrate(apps, schema_editor):
    """
    1. Create all known Permission objects.
    2. For each Role, read the old comma-separated permissions_str and link
       the matching Permission objects via the new M2M field.
    """
    Role = apps.get_model('dashboard', 'Role')
    Permission = apps.get_model('dashboard', 'Permission')

    PERMISSION_DEFS = [
        ('create_incident',     'Créer un incident'),
        ('manage_categorie',    'Gérer les catégories'),
        ('manage_lieu',         'Gérer les lieux'),
        ('manage_role',         'Gérer les rôles'),
        ('manage_utilisateur',  'Gérer les utilisateurs'),
        ('update_incident',     'Modifier un incident'),
        ('view_categorie',      'Voir les catégories'),
        ('view_incident',       'Voir tous les incidents'),
        ('view_lieu',           'Voir les lieux'),
        ('view_own_incident',   'Voir ses propres incidents'),
        ('view_role',           'Voir les rôles'),
        ('view_utilisateur',    'Voir les utilisateurs'),
    ]

    perm_map = {}
    for codename, label in PERMISSION_DEFS:
        perm, _ = Permission.objects.get_or_create(
            codename=codename,
            defaults={'label': label},
        )
        perm_map[codename] = perm

    for role in Role.objects.all():
        if role.permissions_str:
            for codename in [p.strip() for p in role.permissions_str.split(',') if p.strip()]:
                if codename in perm_map:
                    role.permissions.add(perm_map[codename])


def reverse_permissions_migration(apps, schema_editor):
    """Restore comma-separated string from M2M for reversibility."""
    Role = apps.get_model('dashboard', 'Role')
    for role in Role.objects.all():
        codenames = list(role.permissions.values_list('codename', flat=True))
        role.permissions_str = ','.join(codenames)
        role.save()


# ---------------------------------------------------------------------------
# Migration
# ---------------------------------------------------------------------------

class Migration(migrations.Migration):

    dependencies = [
        ('dashboard', '0003_classe_enseignant_etudiant'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        # ── 1. Create the Permission model ──────────────────────────────────
        migrations.CreateModel(
            name='Permission',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True,
                                           serialize=False, verbose_name='ID')),
                ('codename', models.CharField(max_length=100, unique=True)),
                ('label', models.CharField(max_length=255)),
            ],
            options={
                'ordering': ['codename'],
            },
        ),

        # ── 2. Rename old TextField so we can read it during data migration ─
        migrations.RenameField(
            model_name='role',
            old_name='permissions',
            new_name='permissions_str',
        ),

        # ── 3. Add the new M2M field ─────────────────────────────────────────
        migrations.AddField(
            model_name='role',
            name='permissions',
            field=models.ManyToManyField(
                blank=True,
                related_name='roles',
                to='dashboard.permission',
            ),
        ),

        # ── 4. Populate M2M from old TextField ───────────────────────────────
        migrations.RunPython(
            create_permissions_and_migrate,
            reverse_permissions_migration,
        ),

        # ── 5. Drop the now-redundant TextField ──────────────────────────────
        migrations.RemoveField(
            model_name='role',
            name='permissions_str',
        ),

        # ── 6. Utilisateur.role: CASCADE → PROTECT ───────────────────────────
        # Deleting a Role must not silently cascade-delete all its users.
        migrations.AlterField(
            model_name='utilisateur',
            name='role',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.PROTECT,
                to='dashboard.role',
            ),
        ),

        # ── 7. Incident.categorie: CASCADE → PROTECT ─────────────────────────
        # Deleting a Categorie must not silently delete all related Incidents.
        migrations.AlterField(
            model_name='incident',
            name='categorie',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.PROTECT,
                to='dashboard.categorie',
            ),
        ),

        # ── 8. Incident.assigne: CASCADE → SET_NULL ──────────────────────────
        migrations.AlterField(
            model_name='incident',
            name='assigne',
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name='incidents_assignes',
                to=settings.AUTH_USER_MODEL,
            ),
        ),

        # ── 9. Incident.lieu: CASCADE → SET_NULL ─────────────────────────────
        migrations.AlterField(
            model_name='incident',
            name='lieu',
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                to='dashboard.lieu',
            ),
        ),
    ]
