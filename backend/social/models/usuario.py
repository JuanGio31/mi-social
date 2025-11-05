from social import models
from social.models.rol import Rol


class Usuarios(models.Model):
    usuario_id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    nombre_usuario = models.CharField(unique=True, max_length=50)
    email = models.CharField(unique=True, max_length=60)
    contrasenia = models.CharField(max_length=255)
    fecha_nacimiento = models.DateField()
    rol = models.ForeignKey(
        Rol, models.DO_NOTHING, db_column="rol_id", blank=True, null=True
    )
    creado_en = models.DateTimeField()

    class Meta:
        managed = False
        db_table = "usuarios"

    def __str__(self):
        return self.nombre_usuario
