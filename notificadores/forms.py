from django import forms
from .models import Notificador
from notificaciones.models import Notificacion

class NotificadorForm(forms.ModelForm):
    class Meta:
        model = Notificador
        fields = ['nombres', 'apellido1', 'apellido2', 'telefono_emergencia', 'fotografia']
        widgets = {
            'nombres': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido1': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido2': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono_emergencia': forms.TextInput(attrs={'class': 'form-control'}),
            'fotografia': forms.FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'nombres': 'Nombres',
            'apellido1': 'Apellido Paterno',
            'apellido2': 'Apellido Materno',
            'telefono_emergencia': 'Teléfono de Emergencia',
            'fotografia': 'Fotografía',
        }

class NotificacionForm(forms.ModelForm):            
    class Meta:
            model  = Notificacion
            fields = [
            'oficio_memo', 'fecha_bitacora', 'destinatario',
            'expediente_asunto', 'fecha_acuse', 'pdf_adjunto',
            'notificador'
        ]
    widgets = {
            'oficio_memo': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Oficio o Memo'}),
            'fecha_bitacora': forms.DateInput(
                attrs={'class': 'form-control', 'type': 'date'}),
            'destinatario': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Destinatario'}),
            'expediente_asunto': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 3}),
            'fecha_acuse': forms.DateInput(
                attrs={'class': 'form-control', 'type': 'date'}),
            'pdf_adjunto': forms.ClearableFileInput(
                attrs={'class': 'form-control', 'accept': '.pdf'}),
            'notificador': forms.Select(
                attrs={'class': 'form-select'}),
        }
    labels = {
            'oficio_memo':       'Oficio / Memo',
            'fecha_bitacora':    'Fecha Bitácora',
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

   