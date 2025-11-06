from django.urls import path
from api.views.auth_view import LoginView, LogoutView, RegistroView
from api.views.interaccion_view import PostLikeToggleView, SeguidorToggleView
from api.views.usuario_view import CargarAvatarView, MiPerfilView, PerfilUsuarioView

urlpatterns = [
    path('posts/like/', PostLikeToggleView.as_view(), name='post-like-toggle'),
    path('follow/', SeguidorToggleView.as_view(), name='follow-toggle'),
    path('registro/', RegistroView.as_view(), name='registro'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('cargar-avatar/', CargarAvatarView.as_view(), name='cargar-avatar'),
    path('mi-perfil/', MiPerfilView.as_view(), name='mi-perfil'),
    path(
        'perfil-usuario/<str:username>/',
        PerfilUsuarioView.as_view(),
        name='perfil-usuario',
    ),
]
