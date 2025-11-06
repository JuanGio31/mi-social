from django.utils import timezone
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

class UsuarioManager(BaseUserManager):
    def create_user(self, nombre_usuario, email, password, **extra_fields):
        if not nombre_usuario:
            raise ValueError('El nombre de usuario es obligatorio')
        if not email:
            raise ValueError('El email es obligatorio')

        email = self.normalize_email(email)
        user = self.model(nombre_usuario=nombre_usuario, email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, nombre_usuario, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(nombre_usuario, email, password, **extra_fields)



class Rol(models.Model):
    nombre = models.CharField(max_length=30, unique=True)
    descripcion = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        verbose_name = 'Rol'
        verbose_name_plural = 'Roles'

    def __str__(self):
        return self.nombre

# api/models.py (solo esta clase)
class Usuario(AbstractBaseUser, PermissionsMixin):
    nombre = models.CharField(max_length=100)
    nombre_usuario = models.CharField(max_length=50, unique=True)
    email = models.EmailField(max_length=60, unique=True)
    password = models.CharField(max_length=128)
    fecha_nacimiento = models.DateField()
    rol = models.ForeignKey(
        Rol,
        on_delete=models.SET_DEFAULT,
        default=1,
        related_name='usuarios'
    )
    creado_en = models.DateTimeField(default=timezone.now)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    # SOLUCIÓN: Evita colisión con auth.User
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='api_usuario_groups',
        blank=True,
        help_text='Los grupos a los que pertenece este usuario.',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='api_usuario_permissions',
        blank=True,
        help_text='Permisos específicos para este usuario.',
    )

    objects = UsuarioManager()

    USERNAME_FIELD = 'nombre_usuario'
    REQUIRED_FIELDS = ['email', 'nombre', 'fecha_nacimiento']

    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'

    def __str__(self):
        return self.nombre_usuario


class AvatarUsuario(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, related_name='avatar')
    imagen = models.ImageField(upload_to='avatars/', blank=True, null=True)

    class Meta:
        verbose_name = 'Avatar de Usuario'
        verbose_name_plural = 'Avatares de Usuarios'

    def __str__(self):
        return f"Avatar de {self.usuario.nombre_usuario}"


class Seguidor(models.Model):
    siguiendo = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='seguidores')
    seguidor = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='siguiendo')

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['siguiendo', 'seguidor'], name='unique_seguidores'),
            models.CheckConstraint(check=~models.Q(siguiendo=models.F('seguidor')), name='no_self_follow')
        ]
        verbose_name = 'Seguidor'
        verbose_name_plural = 'Seguidores'

    def __str__(self):
        return f"{self.seguidor} sigue a {self.siguiendo}"


class Post(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='posts')
    contenido = models.CharField(max_length=255)
    numero_likes = models.PositiveIntegerField(default=0)
    numero_comentarios = models.PositiveIntegerField(default=0)
    numero_repost = models.PositiveIntegerField(default=0)
    creado_en = models.DateTimeField(default=timezone.now)
    post_padre = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='respuestas')

    class Meta:
        ordering = ['-creado_en']
        verbose_name = 'Post'
        verbose_name_plural = 'Posts'

    def __str__(self):
        return f"Post de {self.usuario.nombre_usuario}"


class ImagenPost(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='imagenes')
    imagen = models.ImageField(upload_to='posts/')

    class Meta:
        verbose_name = 'Imagen de Post'
        verbose_name_plural = 'Imágenes de Posts'

    def __str__(self):
        return f"Imagen de {self.post}"


class PostLike(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['usuario', 'post'], name='unique_post_like')
        ]
        verbose_name = 'Like de Post'
        verbose_name_plural = 'Likes de Posts'

    def __str__(self):
        return f"{self.usuario} dio like a {self.post}"