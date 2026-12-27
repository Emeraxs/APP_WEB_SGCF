from django.shortcuts import render
from apps.productos.catalogo import obtener_favoritos
from apps.usuarios.servicios import URL_API_USUARIOS


def inicio(request):
    return render(request, 'inicio/index.html', {
        'favoritos': obtener_favoritos(),
        'url_api': URL_API_USUARIOS,
        'pagina': 'inicio',
    })
