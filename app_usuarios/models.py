from django.db import models
from django.utils import timezone

class Usuario(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password_hash = models.CharField(max_length=255)
    fecha_registro = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'{self.nombre} {self.apellido} ({self.email})'

    class Meta:
        verbose_name_plural = "Usuarios"
