from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Notificador
from .forms import NotificadorForm

from notificaciones.models import Notificacion
from notificaciones.forms import NotificacionForm




@login_required
def lista_notificadores(request):
    notificadores = Notificador.objects.all()
    return render(request, 'notificadores/lista.html', {'notificadores': notificadores})

@login_required
def crear_notificador(request):
    if request.method == 'POST':
        form = NotificadorForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Notificador creado exitosamente.')
            return redirect('notificadores:lista')
    else:
        form = NotificadorForm()
    return render(request, 'notificadores/form.html', {'form': form, 'titulo': 'Crear Notificador'})

@login_required
def editar_notificador(request, pk):
    notificador = get_object_or_404(Notificador, pk=pk)
    if request.method == 'POST':
        form = NotificadorForm(request.POST, request.FILES, instance=notificador)
        if form.is_valid():
            form.save()
            messages.success(request, 'Notificador actualizado exitosamente.')
            return redirect('notificadores:lista')
    else:
        form = NotificadorForm(instance=notificador)
    return render(request, 'notificadores/form.html', {'form': form, 'titulo': 'Editar Notificador'})

@login_required
def eliminar_notificador(request, pk):
    notificador = get_object_or_404(Notificador, pk=pk)
    if request.method == 'POST':
        notificador.delete()
        messages.success(request, 'Notificador eliminado exitosamente.')
        return redirect('notificadores:lista')
    return render(request, 'notificadores/confirmar_eliminar.html', {'object': notificador})

@login_required
def lista_notificaciones(request):
    notificaciones = Notificacion.objects.all()
    return render(request, 'notificaciones/lista.html', {'notificaciones': notificaciones})
