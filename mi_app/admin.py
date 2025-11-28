from django.contrib import admin

from django.contrib import admin
from .models import Actividad

@admin.register(Actividad)
class ActividadAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'fecha_creacion', 'completada')
    list_filter = ('completada', 'fecha_creacion')
    search_fields = ('titulo', 'descripcion')
    ordering = ('-fecha_creacion',)
