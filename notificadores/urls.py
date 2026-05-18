from django.urls import path
from . import views

app_name = 'notificadores'

urlpatterns = [
    path('', views.lista_notificadores, name='lista'),
    path('crear/', views.crear_notificador, name='crear'),
    path('<int:pk>/editar/', views.editar_notificador, name='editar'),
    path('<int:pk>/eliminar/', views.eliminar_notificador, name='eliminar'),
]