from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Actividad
from .forms import ActividadForm

def lista_actividades(request):
    """Listar todas las actividades"""
    actividades = Actividad.objects.all().order_by('-fecha_creacion')
    return render(request, 'mi_app/lista_actividades.html', {
        'actividades': actividades
    })

def crear_actividad(request):
    """Crear nueva actividad"""
    if request.method == 'POST':
        form = ActividadForm(request.POST)
        if form.is_valid():
            actividad = form.save()
            print(f"Actividad creada: {actividad.titulo}")  # Para debug
            return redirect('mi_app:lista_actividades')
        else:
            print("Formulario inválido:", form.errors)  # Para debug
    else:
        form = ActividadForm()
    
    return render(request, 'mi_app/form_actividad.html', {
        'form': form,
        'titulo_pagina': 'Crear Nueva Actividad'
    })

def editar_actividad(request, id):
    """Editar actividad existente"""
    actividad = get_object_or_404(Actividad, id=id)
    
    if request.method == 'POST':
        form = ActividadForm(request.POST, instance=actividad)
        if form.is_valid():
            actividad_editada = form.save()
            print(f"Actividad editada: {actividad_editada.titulo}")  # Para debug
            return redirect('mi_app:lista_actividades')
        else:
            print("Formulario inválido:", form.errors)  # Para debug
    else:
        form = ActividadForm(instance=actividad)
    
    return render(request, 'mi_app/form_actividad.html', {
        'form': form,
        'titulo_pagina': 'Editar Actividad',
        'actividad': actividad
    })

def eliminar_actividad(request, id):
    """Eliminar actividad"""
    actividad = get_object_or_404(Actividad, id=id)
    
    if request.method == 'POST':
        print(f"Eliminando actividad: {actividad.titulo}")  # Para debug
        actividad.delete()
        return redirect('mi_app:lista_actividades')
    
    return render(request, 'mi_app/confirmar_eliminar.html', {
        'actividad': actividad
    })

def detalle_actividad(request, id):
    """Ver detalles de una actividad"""
    actividad = get_object_or_404(Actividad, id=id)
    return render(request, 'mi_app/detalle_actividad.html', {
        'actividad': actividad
    })