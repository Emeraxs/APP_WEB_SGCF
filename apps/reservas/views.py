from django.conf import settings
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.views.decorators.cache import never_cache
from apps.pedidos.servicios import productos_para_pedido
from .validaciones import HORAS, validar_reserva


@never_cache
@require_http_methods(['GET', 'POST'])
def reservas(request):
    datos = request.POST if request.method == 'POST' else {}
    errores, mensaje = [], ''
    if request.method == 'POST':
        errores, total = validar_reserva(datos)
        if not errores:
            mensaje = f'Datos validados en el servidor. Total estimado: ${total // 100},{total % 100:02d}. No se guardó ninguna reserva real.'
    productos = productos_para_pedido()
    for producto in productos:
        producto['cantidad'] = datos.get(f'cantidad-{producto["id"]}', '0')
    return render(request, 'reservas/reservas.html', {
        'productos': productos, 'pagina': 'reservas', 'horas': HORAS,
        'datos': datos, 'errores': errores, 'mensaje': mensaje,
        'es_estatico': settings.EXPORTAR_ESTATICO,
        'paso_inicial': 2 if mensaje else 0,
    })
