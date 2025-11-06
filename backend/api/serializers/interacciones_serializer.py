from urllib import request
from rest_framework import serializers
from api.models import Post, PostLike, Seguidor
from django.db import transaction


class PostLikeToggleSerializer(serializers.Serializer):
    post = serializers.PrimaryKeyRelatedField(queryset=Post.objects.all())

    def validate_post(self, valor):
        if not valor:
            raise serializers.ValidationError("Post es obligatorio")
        return valor

    def create(self, validated_data):
        ususario = self.context['request'].user
        post = validated_data['post']

        with transaction.atomic():
            like = PostLike.objects.filter(usuario=ususario, post=post).first()
            if like:
                like.delete()
                post.numero_likes = max(0, post.numero_likes - 1)
                post.save(update_fields=['numero_likes'])
                return {"action": "unliked", "post_id": post.id}
            else:
                PostLike.objects.create(usuario=ususario, post=post)
                post.numero_likes += 1
                post.save(update_fields=['numero_likes'])
                return {"action": "liked", "post_id": post.id}


class SeguidorToggleSerializer(serializers.Serializer):
    siguiendo = serializers.PrimaryKeyRelatedField(queryset=Seguidor.objects.all())

    def validate_siguiendo(self, valor):
        request_usuario = self.context['request'].user
        if valor == request_usuario:
            raise serializers.ValidationError("No se puede serguir a uno mismo")
        return valor

    def create(self, validated_data):
        usuario = self.context['request'].user
        siguiendo = validated_data['siguiendo']

        with transaction.atomic():
            seguimiento = Seguidor.objects.filter(
                seguidor=usuario, siguiendo=siguiendo
            ).first()

            if seguimiento:
                seguimiento.delete()
                return {
                    "action": "unfollowed",
                    "user_id": siguiendo.id,
                    "message": f"Ya no sigues a {siguiendo.nombre_usuario}",
                }
            else:
                Seguidor.objects.create(seguidor=usuario, siguiendo=siguiendo)
                return {
                    "action": "followed",
                    "user_id": siguiendo.id,
                    "message": f"Siguiendo a {siguiendo.nombre_usuario}",
                }
