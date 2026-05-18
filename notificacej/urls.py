from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.conf import settings             
from django.conf.urls.static import static   
from django.views.generic import RedirectView  

from django.contrib.auth import logout  # <-- Logout
from django.shortcuts import redirect   # <-- Logout
from django.contrib import messages

#Logout
def cerrar_sesion_global(request):
    logout(request)

    # NUEVO: Almacenamos el mensaje de éxito temporal para la siguiente pantalla
    messages.success(request, "Gracias por usar el sistema. ¡Hasta pronto!")

    return redirect('login')

urlpatterns = [
    path('admin/', admin.site.urls),
    
    
   # Redirección automática de la raíz '/' hacia la pantalla de '/login/'
    path('', RedirectView.as_view(url='/login/', permanent=False)),

    # URLs de autenticación
    
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', cerrar_sesion_global, name='logout'),
    
    # App de notificadores
    path('notificadores/', include('notificadores.urls')),
    # App de notificaciones
    path('notificaciones/', include('notificaciones.urls')),

    # RUTA DE LOGOUT: Procesa el cierre de sesión de forma segura
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

]

# CRUCIAL: Vincula la carpeta media en modo desarrollo (DEBUG = True)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

