from django.shortcuts import render, redirect, get_object_or_404 # type: ignore
from django.utils import timezone  # type: ignore
from django.contrib import messages # type: ignore
from django.contrib.auth.decorators import login_required # type: ignore
from .models import Notificacion
from .forms import NotificacionForm

from django.core.paginator import Paginator # type: ignore
from django.db.models import Q # type: ignore
from datetime import timedelta


@login_required
def lista_notificaciones(request):
    # 1. Obtenemos el parámetro y limpiamos espacios
    q = request.GET.get('q', '').strip()
    
    # 2. Traemos todos los registros de la base de datos
    notificaciones_list = Notificacion.objects.all()

    # Capturar cuántos registros por página quiere el usuario (por defecto 10)
    per_page_options = ['5', '10', '20', '40', '80']
    per_page = request.GET.get('per_page', '10')


    # Validar que el número solicitado esté en nuestra lista permitida
    if per_page not in per_page_options:
        per_page = '10'

    # 3. Si el usuario escribió algo en el buscador, filtramos
    if q:
        notificaciones_list = notificaciones_list.filter(
            Q(oficio_memo__icontains=q) |            
            Q(destinatario__icontains=q) |
            Q(expediente_asunto__icontains=q) |
            Q(situacion__icontains=q) 
        )

    # 4. Paginamos (Mostramos 10 elementos por página)
    paginator = Paginator(notificaciones_list, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # CONTEXTO CRUCIAL: Aquí mapeamos qué variables recibe el HTML
    context = {
        'notificaciones': page_obj,  # El HTML recorre este objeto en el {% for %}
        'page_obj': page_obj,        # El HTML usa este objeto para armar las flechas << >>
        'q': q                       # Mantiene el texto en la caja de búsqueda
    }
    
        # 4. Paginación Dinámica (usamos la variable per_page convertida a entero)
    paginator = Paginator(notificaciones_list, int(per_page))
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # 5. Mandar variables al contexto
    context = {
        'notificaciones': page_obj,
        'page_obj': page_obj,
        'q': q,
        'per_page': int(per_page),  # Pasamos como entero para comparar en el HTML
    }
    
    return render(request, 'notificaciones/lista_notificaciones.html', context)

@login_required
def crear_notificacion(request):
    if request.method == 'POST':
        form = NotificacionForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Notificación creada!')
            return redirect('notificaciones:lista_notificaciones')
    else:
        # CALCULO: Obtenemos el día de hoy y le sumamos 1
        hoy = timezone.now().date()
        manana = hoy + timedelta(days=1)

        form = NotificacionForm(initial={
            'fecha_bitacora': hoy, # <-- Inicializado con hoy
            'fecha_termino': manana  # <-- inicializa lleno con el día de mañana
        })
    return render(request, 'notificaciones/form.html', {'form': form, 'titulo': 'Crear Notificación'})

@login_required
def editar_notificacion(request, pk):
    notificacion = get_object_or_404(Notificacion, pk=pk)
    if request.method == 'POST':
        form = NotificacionForm(request.POST, request.FILES, instance=notificacion)
        if form.is_valid():
            form.save()
            messages.success(request, 'Notificacion actualizada exitosamente.')
            return redirect('notificaciones:lista_notificaciones')
    else:
        form = NotificacionForm(instance=notificacion)
    return render(request, 'notificaciones/form.html', {'form': form, 'titulo': 'Actualizar Notificación'})

@login_required
def eliminar_notificacion(request, pk):
    notificacion = get_object_or_404(Notificacion, pk=pk)
    if request.method == 'POST':
        notificacion.delete()
        messages.success(request, '¡Notificacion eliminada!.')
        return redirect('notificaciones:lista_notificaciones')
    return render(request, 'notificaciones/confirmar_eliminar.html', {'object': notificacion})