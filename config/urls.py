from django.urls import include, path
from django.http import HttpResponse

def health(request):
    return HttpResponse("OK", content_type="text/plain")

urlpatterns = [
    path("health/", health),
    path('', include('apps.inicio.urls')),
    path('menu/', include('apps.productos.urls')),
    path('reservas/', include('apps.reservas.urls')),
]
