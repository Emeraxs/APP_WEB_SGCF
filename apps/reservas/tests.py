from django.test import Client, SimpleTestCase
from django.urls import reverse


class ReservaTests(SimpleTestCase):
    def datos(self):
        return {'nombre': 'Ana Prueba', 'correo': 'ana@example.com', 'telefono': '0991234567',
                'fecha': '2027-01-15', 'hora': '10:00', 'personas': '2', 'observaciones': '',
                **{f'cantidad-{i}': '0' for i in range(1, 7)}, 'cantidad-1': '2', 'cantidad-3': '1'}

    def test_post_correcto(self):
        r = self.client.post(reverse('reservas:reservas'), self.datos())
        self.assertContains(r, 'Total estimado: $7,25')
        self.assertContains(r, 'No se guardó ninguna reserva real')

    def test_post_incorrecto(self):
        datos = self.datos()
        datos.update(nombre=' ', correo='mal', personas='7', hora='23:00', **{'cantidad-1': '99'})
        r = self.client.post(reverse('reservas:reservas'), datos)
        for mensaje in ('El nombre debe', 'El correo electrónico no es válido', 'entre 1 y 6', 'hora del horario', 'Cantidad inválida'):
            self.assertContains(r, mensaje)
        self.assertNotContains(r, 'Datos validados en el servidor')

    def test_csrf(self):
        c = Client(enforce_csrf_checks=True)
        url = reverse('reservas:reservas')
        self.assertEqual(c.post(url, self.datos()).status_code, 403)
        self.assertEqual(c.get(url).status_code, 200)
        datos = {**self.datos(), 'csrfmiddlewaretoken': c.cookies['csrftoken'].value}
        self.assertContains(c.post(url, datos), 'Total estimado: $7,25')
