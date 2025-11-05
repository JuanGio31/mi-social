from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register(Rol)
admin.site.register(Usuarios)
admin.site.register(AvatarUsuarios)
admin.site.register(PostLikes)
admin.site.register(Posts)
admin.site.register(ImagenPost)