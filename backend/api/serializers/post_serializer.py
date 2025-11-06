from rest_framework import serializers
from api.models import ImagenPost, Post, PostLike
from api.serializers.usuario_serializer import UsuarioSimpleSerializer


class ImagenPostSerializer(serializers.ModelSerializer):
    imagen_url = serializers.SerializerMethodField()

    class Meta:
        model = ImagenPost
        fields = ['id', 'imagen', 'imagen_url']
        read_only_fields = ['id', 'imagen_url']

    def get_imagen_url(self, obj):
        if obj.imagen:
            return self.context['request'].build_absolute_uri(obj.imagen.url)
        return None


class PostSerializer(serializers.ModelSerializer):
    usuario = UsuarioSimpleSerializer(read_only=True)
    imagenes = ImagenPostSerializer(many=True, read_only=True)
    es_mio = serializers.SerializerMethodField()
    likeado = serializers.SerializerMethodField()
    numero_respuestas = serializers.IntegerField(
        source='respuestas.count', read_only=True
    )
    post_padre = serializers.PrimaryKeyRelatedField(
        queryset=Post.objects.all(), allow_null=True, required=False
    )

    class Meta:
        model = Post
        fields = [
            'id',
            'contenido',
            'creado_en',
            'numero_likes',
            'numero_respuestas',
            'numero_repost',
            'post_padre',
            'usuario',
            'imagenes',
            'es_mio',
            'likeado',
            'numero_comentarios',
        ]
        read_only_fields = [
            'id',
            'usuario',
            'numero_likes',
            'numero_comentarios',
            'numero_repost',
            'creado_en',
        ]

    def get_es_mio(self, obj):
        return obj.usuario == self.context['request'].user

    def get_likeado(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return PostLike.objects.filter(post=obj, usuario=request.user).exists()
        return False

    def create(self, validated_data):
        validated_data['usuario'] = self.context['request'].user
        return super().create(validated_data)


class CrearPostSerializer(PostSerializer):
    imagenes = serializers.ListField(
        child=serializers.FileField(), write_only=True, required=False, max_length=4
    )

    post_padre = serializers.PrimaryKeyRelatedField(
        queryset=Post.objects.all(), allow_null=True, required=False
    )

    class Meta:
        model = Post
        fields = ['contenido', 'imagenes', 'post_padre']

    def create(self, validated_data):
        imagenes = validated_data.pop('imagenes', [])
        post = Post.objects.create(
            usuario=self.context['request'].user, **validated_data
        )
        for imagen in imagenes:
            ImagenPost.objects.create(post=post, imagen=imagen)
        return post
