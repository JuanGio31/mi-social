from social import models


class Seguidores(models.Model):
    siguiendo = models.ForeignKey(
        "Usuarios",
        models.DO_NOTHING,
        db_column="siguiendo",
        related_name="siguiendo_set",
    )
    seguidor = models.ForeignKey(
        "Usuarios",
        models.DO_NOTHING,
        db_column="seguidor",
        related_name="seguidores_set",
    )

    class Meta:
        managed = False
        db_table = "seguidores"
        unique_together = (("siguiendo", "seguidor"),)

    def __str__(self):
        return f"{self.seguidor} sigue a {self.siguiendo}"