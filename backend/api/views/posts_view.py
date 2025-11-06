from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from rest_framework.response import Response
from rest_framework import status

from api.models import Post
from api.serializers.post_serializer import CrearPostSerializer, PostSerializer


class CrearPostView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        serializer = CrearPostSerializer(
            data=request.data, context={'request': request}
        )

        if serializer.is_valid():
            post = serializer.save()
            post_serializer = PostSerializer(post, context={'request': request})
            return Response(post_serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PostLikeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        siguiendo = request.user.siguiendo.values_list('siguiendo', flat=True)
        posts = Post.objects.filter(
            Q(usuario__in=siguiendo) | Q(usuario=request.user)
        ).order_by('-creado_en')

        serializer = PostSerializer(posts, many=True, context={'request': request})
        return Response(serializer.data)


class PostDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, post_id):
        try:
            post = Post.objects.get(id=post_id)
        except Post.DoesNotExist:
            return Response(
                {"message": "El post no existe"}, status=status.HTTP_404_NOT_FOUND
            )

        serializer = PostSerializer(post, context={'request': request})
        return Response(serializer.data)
