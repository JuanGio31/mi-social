from social import models


class Rol(models.Model):
    rol_id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=30)
    descripcion = models.CharField(max_length=70, blank=True, null=True)

    class Meta:
        managed = False
        db_table = "rol"

    def __str__(self):
        return self.nombre
