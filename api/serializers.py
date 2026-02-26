from rest_framework import serializers
from dashboard.models import Utilisateur, Etudiant, Enseignant, Classe, Role, Permission


class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = ['id', 'codename', 'label']
        read_only_fields = ['id']


class RoleSerializer(serializers.ModelSerializer):
    permissions = serializers.SlugRelatedField(
        many=True,
        read_only=True,
        slug_field='codename',
    )

    class Meta:
        model = Role
        fields = ['id', 'nom', 'permissions']
        read_only_fields = ['id']


class UserSerializer(serializers.ModelSerializer):
    role = RoleSerializer(read_only=True)
    role_id = serializers.PrimaryKeyRelatedField(
        queryset=Role.objects.all(), source='role', write_only=True
    )

    class Meta:
        model = Utilisateur
        fields = ['id', 'nom', 'prenom', 'email', 'telephone', 'actif', 'role', 'role_id']
        read_only_fields = ['id']


class ClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classe
        fields = ['id', 'nom', 'niveau', 'annee_scolaire']
        read_only_fields = ['id']


class StudentSerializer(serializers.ModelSerializer):
    """
    Etudiant uses multi-table inheritance from Utilisateur.
    Parent fields (nom, prenom, email, etc.) are accessible directly.
    """
    classe = ClassSerializer(read_only=True)
    classe_id = serializers.PrimaryKeyRelatedField(
        queryset=Classe.objects.all(),
        source='classe',
        write_only=True,
        required=False,
        allow_null=True,
    )
    role = RoleSerializer(read_only=True)

    class Meta:
        model = Etudiant
        fields = [
            'id', 'nom', 'prenom', 'email', 'telephone', 'actif',
            'role', 'date_naissance', 'adresse', 'classe', 'classe_id',
        ]
        read_only_fields = ['id']


class TeacherSerializer(serializers.ModelSerializer):
    """
    Enseignant uses multi-table inheritance from Utilisateur.
    Parent fields (nom, prenom, email, etc.) are accessible directly.
    """
    classes = ClassSerializer(many=True, read_only=True)
    role = RoleSerializer(read_only=True)

    class Meta:
        model = Enseignant
        fields = [
            'id', 'nom', 'prenom', 'email', 'telephone', 'actif',
            'role', 'specialite', 'classes',
        ]
        read_only_fields = ['id']
