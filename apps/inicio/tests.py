from django.apps import apps
from django.contrib.staticfiles import finders
from django.test import SimpleTestCase
from django.urls import reverse


class PaginasTests(SimpleTestCase):
    def test_apps_registradas(self):
        for nombre in ('inicio', 'productos', 'reservas', 'pedidos', 'usuarios'):
            self.assertTrue(apps.is_installed('apps.' + nombre))

    def test_inicio(self):
        respuesta = self.client.get(reverse('inicio:inicio'))
        self.assertContains(respuesta, 'Usuarios de demostración')
        self.assertContains(respuesta, 'https://jsonplaceholder.typicode.com/users')
        self.assertContains(respuesta, '/static/js/app.js')
        self.assertTemplateUsed(respuesta, 'usuarios/consulta.html')

    def test_menu(self):
        respuesta = self.client.get(reverse('productos:menu'))
        self.assertContains(respuesta, 'Capuchino')
        self.assertContains(respuesta, 'Empanadas')
        self.assertTemplateUsed(respuesta, 'productos/tarjeta.html')

    def test_reservas(self):
        respuesta = self.client.get(reverse('reservas:reservas'))
        self.assertContains(respuesta, 'data-precio="250"')
        self.assertContains(respuesta, 'type="email"')
        self.assertContains(respuesta, '/static/js/pedidos.js')
        self.assertTemplateUsed(respuesta, 'pedidos/seleccion.html')

    def test_recursos(self):
        for ruta in ('css/estilos.css', 'img/logo.svg', 'js/app.js', 'js/menu.js', 'js/pedidos.js', 'js/reservas.js'):
            self.assertIsNotNone(finders.find(ruta))

    def test_health(self):
        self.assertContains(self.client.get("/health/"), "OK")
