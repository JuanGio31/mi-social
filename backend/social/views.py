from rest_framework.response import Response
from rest_framework import viewsets

from social.models import Rol
from social.serializers import RolSerializer


# funciones que responden a las peticiones
# Create your views here.


def index(request):
    return Response({"message:": "API de Social funcionando!"})


class RolViewSet(viewsets.ModelViewSet):
    queryset = Rol.objects.all()
    serializer_class = RolSerializer
