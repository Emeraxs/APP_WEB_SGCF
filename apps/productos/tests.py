from django.test import SimpleTestCase
from .catalogo import obtener_productos, obtener_favoritos, obtener_categorias
from apps.pedidos.servicios import productos_para_pedido


class CatalogoTests(SimpleTestCase):
    def test_catalogo_compartido(self):
        productos = obtener_productos()
        self.assertEqual(len(productos), 6)
        self.assertEqual(len({p['id'] for p in productos}), 6)
        self.assertEqual(productos, productos_para_pedido())
        self.assertEqual(productos[0]['precio'], '$2,50')
        self.assertEqual(len(obtener_favoritos()), 3)
        self.assertEqual(sum(len(c['productos']) for c in obtener_categorias()), 6)
