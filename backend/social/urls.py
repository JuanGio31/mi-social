from django.urls import path, include
from rest_framework import routers
from social import views

router = routers.DefaultRouter()
router.register(r"roles", views.RolViewSet)


urlpatterns = [
    path("", views.index, name="index"),
    path("", include(router.urls)),
]
