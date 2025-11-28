from django.urls import path
from . import views

app_name = 'mi_app'

urlpatterns = [
    path('', views.lista_actividades, name='lista_actividades'),
    path('crear/', views.crear_actividad, name='crear_actividad'),
    path('editar/<int:id>/', views.editar_actividad, name='editar_actividad'),
    path('eliminar/<int:id>/', views.eliminar_actividad, name='eliminar_actividad'),
    path('detalle/<int:id>/', views.detalle_actividad, name='detalle_actividad'),
    
]