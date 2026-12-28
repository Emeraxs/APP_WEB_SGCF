from django.shortcuts import render
from .catalogo import obtener_categorias


def menu(request):
    return render(request, 'productos/menu.html', {'categorias': obtener_categorias(), 'pagina': 'menu'})
