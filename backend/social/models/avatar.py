from social import models


class AvatarUsuarios(models.Model):
    avatar_id = models.AutoField(primary_key=True)
    usuario = models.ForeignKey("Usuarios", models.DO_NOTHING, db_column="usuario_id")
    imagen_url = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = "avatar_usuarios"
