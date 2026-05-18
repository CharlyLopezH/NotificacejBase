from django.db import models

class Notificador(models.Model):
    nombres = models.CharField(max_length=100)
    apellido1 = models.CharField(max_length=100)
    apellido2 = models.CharField(max_length=100)
    telefono_emergencia = models.CharField(max_length=15)
    fotografia = models.ImageField(upload_to='fotos/', null=True, blank=True)
    class Meta:
        db_table = 'notificadores'
        ordering = ['apellido1', 'apellido2', 'nombres']
    def __str__(self):
        return f"{self.apellido1} {self.apellido2}, {self.nombres}"
    def nombre_completo(self):
        return f"{self.apellido1} {self.apellido2} {self.nombres}"
    

