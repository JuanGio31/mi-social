from social import models


class Posts(models.Model):
    post_id = models.AutoField(primary_key=True)
    usuario = models.ForeignKey("Usuarios", models.DO_NOTHING, db_column="usuario_id")
    contenido = models.CharField(max_length=255)
    numero_likes = models.IntegerField(blank=True, null=True)
    numero_comentarios = models.IntegerField(blank=True, null=True)
    numero_repost = models.IntegerField(blank=True, null=True)
    creado_en = models.DateTimeField()

    class Meta:
        managed = False
        db_table = "posts"


class ImagenPost(models.Model):
    imagen_id = models.AutoField(primary_key=True)
    post = models.ForeignKey("Posts", models.DO_NOTHING, db_column="post_id")
    imagen_url = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = "imagen_post"


class PostLikes(models.Model):
    usuario = models.ForeignKey("Usuarios", models.DO_NOTHING, db_column="usuario_id")
    post = models.ForeignKey("Posts", models.DO_NOTHING, db_column="post_id")

    class Meta:
        managed = False
        db_table = "post_likes"
        unique_together = (("usuario", "post"),)
