from django.shortcuts import render, get_object_or_404
from .models import Obra

def lista_obras(request):
    obras = Obra.objects.all().order_by('anio')
    return render(request, 'galeria/lista_obras.html', {'obras': obras})

def detalle_obra(request, pk):
    obra = get_object_or_404(Obra, pk=pk)
    return render(request, 'galeria/detalle_obra.html', {'obra': obra})

def inicio(request):
    return render(request, 'galeria/inicio.html')
