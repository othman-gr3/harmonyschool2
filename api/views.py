from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from dashboard.models import Utilisateur, Etudiant, Enseignant, Classe
from .serializers import (
    UserSerializer,
    StudentSerializer,
    TeacherSerializer,
    ClassSerializer,
    RoleSerializer,
)

class UserViewSet(viewsets.ModelViewSet):
    queryset = Utilisateur.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=['post'], permission_classes=[permissions.AllowAny])
    def login(self, request):
        # USERNAME_FIELD on the custom model is 'email', not 'username'
        email = request.data.get('email') or request.data.get('username')
        password = request.data.get('password')
        user = authenticate(request, username=email, password=password)
        
        if user:
            refresh = RefreshToken.for_user(user)
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user': UserSerializer(user).data
            })
        return Response(
            {'error': 'Invalid credentials'},
            status=status.HTTP_401_UNAUTHORIZED
        )

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Etudiant.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [permissions.IsAuthenticated]

class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Enseignant.objects.all()
    serializer_class = TeacherSerializer
    permission_classes = [permissions.IsAuthenticated]

class ClassViewSet(viewsets.ModelViewSet):
    queryset = Classe.objects.all()
    serializer_class = ClassSerializer
    permission_classes = [permissions.IsAuthenticated] 