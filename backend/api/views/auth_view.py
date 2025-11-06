from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import login

from api.serializers.usuario_serializer import (
    LoginSerializer,
    RegistroSerializer,
    UsuarioDetailsSerializer,
)


class RegistroView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegistroSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response(
                {
                    "message": "Usuario creado exitosamente",
                    "user": {
                        "id": user.id,
                        "email": user.email,
                        "nombre_usuario": user.nombre_usuario,
                    },
                },
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            user = serializer.validated_data['user']
            login(request, user)
            user_data = UsuarioDetailsSerializer(user, context={'request': request}).data
            return Response({"message": "Login exitoso", "user": user_data})
        else:
            return Response(serializer.errors, status=400)


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        from django.contrib.auth import logout

        logout(request)
        return Response({"message": "Logout exitoso"})
