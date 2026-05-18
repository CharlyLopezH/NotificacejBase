from django import forms

from notificadores.models import Notificador
from .models import Notificacion

class NotificacionForm(forms.ModelForm):
    class Meta:
        model = Notificacion
        fields = '__all__'
        
        widgets = {
            'oficio_memo': forms.TextInput(attrs={'class': 'form-control form-control-sm'}),
            'situacion': forms.TextInput(attrs={'class': 'form-control form-control-sm'}),
            'notificador': forms.Select(attrs={'class': 'form-select form-select-sm'}),
            'destinatario': forms.TextInput(attrs={'class': 'form-control form-control-sm'}),
            'expediente_asunto': forms.Textarea(attrs={'class': 'form-control form-control-sm', 'rows': 3}),
            'capturo': forms.TextInput(attrs={'class': 'form-control form-control-sm'}),
            
            # Calendarios HTML5 con formato correcto
            'fecha_bitacora': forms.DateInput(format='%Y-%m-%d', attrs={'type': 'date', 'class': 'form-control form-control-sm'}),
            'fecha_acuse': forms.DateInput(format='%Y-%m-%d', attrs={'type': 'date', 'class': 'form-control form-control-sm'}),
            'fecha_termino': forms.DateInput(format='%Y-%m-%d', attrs={'type': 'date', 'class': 'form-control form-control-sm'}),
            
            'pdf_adjunto': forms.FileInput(attrs={'class': 'form-control form-control-sm', 'accept': '.pdf'}),
        }
        labels = {
            'oficio_memo':       'Oficio / Memo',
            'fecha_bitacora':    'Fecha Bitácora',
            'fecha_termino':    'Fecha Término',
            'destinatario':      'Destinatario',
            'expediente_asunto': 'Expediente / Asunto',
            'fecha_acuse':       'Fecha Acuse',
            'pdf_adjunto':       'PDF Adjunto',
            'notificador':       'Notificador',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['notificador'].queryset = (
            Notificador.objects.all().order_by('apellido1', 'apellido2')
        )
        self.fields['notificador'].empty_label = '— Selecciona un notificador —'

    def clean_pdf_adjunto(self):
        archivo = self.cleaned_data.get('pdf_adjunto')
        if archivo and hasattr(archivo, 'name'):
            if not archivo.name.lower().endswith('.pdf'):
                raise forms.ValidationError('Solo se permiten archivos en formato PDF.')
        return archivo