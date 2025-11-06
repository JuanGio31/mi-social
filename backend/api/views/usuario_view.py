from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from api.serializers.usuario_serializer import (
    CargarAvatarSerializer,
    UsuarioDetailsSerializer,
)


class MiPerfilView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UsuarioDetailsSerializer(
            request.user, context={'request': request}
        )
        return Response(serializer.data)


class PerfilUsuarioView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, username):
        from api.models import Usuario

        try:
            usuario = Usuario.objects.get(nombre_usuario=username)
        except Usuario.DoesNotExist:
            return Response(
                {"message": "El usuario no existe"}, status=status.HTTP_404_NOT_FOUND
            )
        serializer = UsuarioDetailsSerializer(usuario, context={'request': request})
        return Response(serializer.data)


class CargarAvatarView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        serializer = CargarAvatarSerializer(
            data=request.data, context={'request': request}
        )
        if serializer.is_valid():
            avatar = serializer.save()
            return Response(
                {
                    "message": "Avatar cargado exitosamente",
                    "avatar_url": request.build_absolute_uri(avatar.imagen.url),
                }
            )
        return Response(serializer.errors, status=400)
