from apps.productos.catalogo import obtener_productos


def productos_para_pedido():
    """Reutiliza el mismo catálogo del menú y la página principal."""
    return obtener_productos()
