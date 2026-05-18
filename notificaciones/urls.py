from django.urls import path
from . import views

app_name = 'notificaciones'

urlpatterns = [
    path('', views.lista_notificaciones, name='lista_notificaciones'),
    path('crear/', views.crear_notificacion, name='crear_notificacion'),
    path('<int:pk>/editar/', views.editar_notificacion, name='editar'),
    path('<int:pk>/eliminar/', views.eliminar_notificacion, name='eliminar'),
]