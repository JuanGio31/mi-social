# api/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from ..serializers.interacciones_serializer import (
    PostLikeToggleSerializer,
    SeguidorToggleSerializer,
)


class PostLikeToggleView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = PostLikeToggleSerializer(
            data=request.data, context={'request': request}
        )
        if serializer.is_valid():
            result = serializer.save()
            return Response(result)
        return Response(serializer.errors, status=400)


class SeguidorToggleView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = SeguidorToggleSerializer(
            data=request.data, context={'request': request}
        )
        if serializer.is_valid():
            result = serializer.save()
            return Response(result, status=200)
        return Response(serializer.errors, status=400)
