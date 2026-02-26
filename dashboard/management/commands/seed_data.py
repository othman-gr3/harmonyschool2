from django.core.management.base import BaseCommand
from django.db import transaction
from dashboard.models import Role, Utilisateur, Categorie, Lieu, Permission


PERMISSION_DEFS = [
    ('create_incident',    'Créer un incident'),
    ('manage_categorie',   'Gérer les catégories'),
    ('manage_lieu',        'Gérer les lieux'),
    ('manage_role',        'Gérer les rôles'),
    ('manage_utilisateur', 'Gérer les utilisateurs'),
    ('update_incident',    'Modifier un incident'),
    ('view_categorie',     'Voir les catégories'),
    ('view_incident',      'Voir tous les incidents'),
    ('view_lieu',          'Voir les lieux'),
    ('view_own_incident',  'Voir ses propres incidents'),
    ('view_role',          'Voir les rôles'),
    ('view_utilisateur',   'Voir les utilisateurs'),
]

DEFAULT_CATEGORIES = [
    ('Infrastructure',  'Problèmes liés aux bâtiments, salles, etc.'),
    ('Informatique',    'Problèmes informatiques, réseau, etc.'),
    ('Sécurité',        'Problèmes de sécurité, accidents, etc.'),
    ('Pédagogie',       'Questions pédagogiques, cours, etc.'),
    ('Administrative',  'Questions administratives, inscriptions, etc.'),
]

DEFAULT_LOCATIONS = [
    ('Bâtiment Principal', 'A', 'RDC',  'Hall'),
    ('Bibliothèque',       'B', '1er',  'B101'),
    ('Gymnase',            'C', 'RDC',  'G001'),
    ('Laboratoire',        'A', '2ème', 'A201'),
    ('Salle Informatique', 'B', '2ème', 'B205'),
]


class Command(BaseCommand):
    help = 'Seed the database with default permissions, roles, users, categories and locations.'

    def handle(self, *args, **options):
        self._seed_permissions()
        self._seed_roles()
        self._seed_users()
        self._seed_categories()
        self._seed_locations()
        self.stdout.write(self.style.SUCCESS('✔  Initial data setup complete.'))

    # ──────────────────────────────────────────────────────────────────────────
    def _seed_permissions(self):
        with transaction.atomic():
            self.perm_map = {}
            for codename, label in PERMISSION_DEFS:
                perm, created = Permission.objects.get_or_create(
                    codename=codename,
                    defaults={'label': label},
                )
                self.perm_map[codename] = perm
        self.stdout.write('  Permissions … OK')

    def _seed_roles(self):
        with transaction.atomic():
            # Admin — all permissions
            admin_role, _ = Role.objects.get_or_create(nom='Admin')
            admin_role.permissions.set(Permission.objects.all())

            # Teacher
            enseignant_role, _ = Role.objects.get_or_create(nom='Enseignant')
            enseignant_role.permissions.set([
                self.perm_map[c] for c in [
                    'create_incident', 'view_incident', 'update_incident',
                    'view_categorie', 'view_lieu',
                ]
            ])

            # Staff
            personnel_role, _ = Role.objects.get_or_create(nom='Personnel')
            personnel_role.permissions.set([
                self.perm_map[c] for c in [
                    'create_incident', 'view_incident',
                    'view_categorie', 'view_lieu',
                ]
            ])

            # Student
            etudiant_role, _ = Role.objects.get_or_create(nom='Etudiant')
            etudiant_role.permissions.set([
                self.perm_map[c] for c in ['create_incident', 'view_own_incident']
            ])

            # Store for user seeding below
            self._roles = {
                'admin':      admin_role,
                'enseignant': enseignant_role,
                'personnel':  personnel_role,
                'etudiant':   etudiant_role,
            }
        self.stdout.write('  Roles … OK')

    def _seed_users(self):
        test_users = [
            {
                'email':       'admin@harmonyschool2.com',
                'nom':         'Admin',
                'prenom':      'System',
                'mot_de_passe': 'admin123',
                'role':        self._roles['admin'],
                'is_staff':    True,
                'is_superuser': True,
            },
            {
                'email':       'enseignant@harmonyschool2.com',
                'nom':         'Dupont',
                'prenom':      'Marie',
                'mot_de_passe': 'password123',
                'role':        self._roles['enseignant'],
            },
            {
                'email':       'personnel@harmonyschool2.com',
                'nom':         'Martin',
                'prenom':      'Pierre',
                'mot_de_passe': 'password123',
                'role':        self._roles['personnel'],
            },
            {
                'email':       'etudiant@harmonyschool2.com',
                'nom':         'Petit',
                'prenom':      'Julie',
                'mot_de_passe': 'password123',
                'role':        self._roles['etudiant'],
            },
        ]

        with transaction.atomic():
            for data in test_users:
                password = data.pop('mot_de_passe')
                email = data['email']
                if not Utilisateur.objects.filter(email=email).exists():
                    user = Utilisateur.objects.create_user(mot_de_passe=password, **data)
                    self.stdout.write(f'  Created user {email}')
                else:
                    self.stdout.write(f'  User {email} already exists — skipped')
        self.stdout.write('  Users … OK')

    def _seed_categories(self):
        with transaction.atomic():
            for nom, description in DEFAULT_CATEGORIES:
                Categorie.objects.get_or_create(nom=nom, defaults={'description': description})
        self.stdout.write('  Categories … OK')

    def _seed_locations(self):
        with transaction.atomic():
            for nom, batiment, etage, salle in DEFAULT_LOCATIONS:
                Lieu.objects.get_or_create(
                    nom=nom,
                    batiment=batiment,
                    etage=etage,
                    salle=salle,
                )
        self.stdout.write('  Locations … OK')
