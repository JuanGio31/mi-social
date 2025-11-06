from django.contrib import admin

# Register your models here.

from api.models import Post, PostLike, Seguidor, AvatarUsuario, Usuario, Rol

admin.site.register(Post)
admin.site.register(PostLike)
admin.site.register(Seguidor)
admin.site.register(AvatarUsuario)
admin.site.register(Usuario)
admin.site.register(Rol)