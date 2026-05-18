from django.db import models # type: ignore
from notificadores.models import Notificador
from django.utils import timezone  # type: ignore # <--- IMPORTACIÓN OBLIGATORIA
from datetime import timedelta  # <--- IMPORTACIÓN OBLIGATORIA PARA CALCULAR FECHA TERMINAL


# Función auxiliar para calcular un día más al de la fecha actual
def fecha_tumorro():
    return timezone.now().date() + timedelta(days=1)

class Notificacion(models.Model):
    oficio_memo        = models.CharField(max_length=100)
    situacion          = models.CharField(max_length=50, null=True, blank=True, default='Asignada')
    fecha_bitacora     = models.DateField(null=False, default=fecha_tumorro)
    fecha_termino      = models.DateField(null=True, blank=True, )    
    destinatario       = models.CharField(max_length=255)
    expediente_asunto  = models.TextField()
    fecha_acuse        = models.DateField(null=True, blank=True)
    fecha_registro     = models.DateTimeField(auto_now_add=True)
    pdf_adjunto        = models.FileField(
                            upload_to='pdfs/',
                            null=True, blank=True,
                            help_text='Solo archivos PDF'
                         )
    capturo            = models.CharField(max_length=20)
    notificador        = models.ForeignKey(
                            'notificadores.Notificador',
                            on_delete=models.RESTRICT,
                            related_name='notificaciones'
                         )

    class Meta:
        db_table = 'notificaciones'
        ordering = ['fecha_registro']

    def __str__(self):
        return f"{self.oficio_memo} — {self.destinatario}"
