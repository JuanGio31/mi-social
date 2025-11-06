from urllib import request
from django.utils import timezone
from rest_framework import serializers
from api.models import AvatarUsuario, Seguidor, Usuario
from api.serializers.rol_serializer import RolSerializer
from django.contrib.auth.backends import ModelBackend


class UsuarioSimpleSerializer(serializers.ModelSerializer):
    """
    Serializer para obtener la información básica de un usuario
    que sera mostrada en post, comentarios likes...
    """

    avatar_url = serializers.SerializerMethodField()
    esta_siguiendo = serializers.SerializerMethodField()

    class Meta:
        model = Usuario
        fields = ['id', 'nombre_usuario', 'nombre', 'avatar_url', 'esta_siguiendo']

    def get_avatar_url(self, obj):
        avatar = obj.avatar.first()
        if avatar and avatar.imagen:
            return self.context['request'].build_absolute_uri(avatar.imagen.url)
        return None

    def get_esta_siguiendo(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Seguidor.objects.filter(
                seguidor=request.user, siguiendo=obj
            ).exists()
        return False


class RegistroSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Usuario
        fields = ['nombre', 'nombre_usuario', 'email', 'password', 'fecha_nacimiento']

    def validate(self, data):
        if data['fecha_nacimiento'] > timezone.now().date():
            raise serializers.ValidationError(
                "La fecha de nacimiento no puede ser en el futuro"
            )
        return data

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = super().create(validated_data)
        user.set_password(password)
        user.save()
        return user


class LoginSerializer(serializers.Serializer):
    nombre_usuario = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        try:
            user = Usuario.objects.get(nombre_usuario=data['nombre_usuario'])
        except Usuario.DoesNotExist:
            raise serializers.ValidationError(
                {"non_field_errors": ["El usuario no existe."]}
            )

        if not user.check_password(data['password']):
            raise serializers.ValidationError(
                {"non_field_errors": ["Nombre de usuario o contraseña incorrectos."]}
            )

        if not user.is_active:
            raise serializers.ValidationError(
                {"non_field_errors": ["El usuario está inactivo."]}
            )

        data['user'] = user
        return data  # ← ¡OBLIGATORIO!


class UsuarioDetailsSerializer(serializers.ModelSerializer):
    rol = RolSerializer(read_only=True)
    avatar_url = serializers.SerializerMethodField()
    numero_seguidores = serializers.IntegerField(
        source='seguidores.count', read_only=True
    )
    numero_siguiendo = serializers.IntegerField(
        source='siguiendo.count', read_only=True
    )

    class Meta:
        model = Usuario
        fields = [
            'id',
            'nombre',
            'nombre_usuario',
            'email',
            'fecha_nacimiento',
            'rol',
            'avatar_url',
            'numero_seguidores',
            'numero_siguiendo',
        ]
        read_only_fields = ['id', 'creado_en']

    def get_avatar_url(self, obj):
        try:
            avatar = obj.avatar
            if avatar and avatar.imagen:
                return self.context['request'].build_absolute_uri(avatar.imagen.url)
            return None
        except AvatarUsuario.DoesNotExist:
            return None


class CargarAvatarSerializer(serializers.ModelSerializer):
    imagen = serializers.ImageField(required=True)

    class Meta:
        model = AvatarUsuario
        fields = ['imagen']

    def create(self, validated_data):
        usuario = self.context['request'].user
        AvatarUsuario.objects.filter(usuario=usuario).delete()
        return AvatarUsuario.objects.create(usuario=usuario, **validated_data)
