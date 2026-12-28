# Catálogo ilustrativo del PFC; no es inventario ni base de datos real.
# Los valores se guardan en centavos para compartirlos con pedidos.
PRODUCTOS = [
    {'id': 1, 'nombre': 'Capuchino', 'categoria': 'Bebidas', 'imagen': 'img/cafe.svg', 'alt': 'Taza de café', 'descripcion': 'Café con leche y espuma suave.', 'centavos': 250},
    {'id': 2, 'nombre': 'Jugo de naranja', 'categoria': 'Bebidas', 'imagen': 'img/jugo.jpg', 'alt': 'Vaso de jugo de naranja', 'descripcion': 'Una bebida frutal y refrescante.', 'centavos': 200},
    {'id': 3, 'nombre': 'Brownie de chocolate', 'categoria': 'Postres', 'imagen': 'img/brownies.jpg', 'alt': 'Brownies de chocolate', 'descripcion': 'Chocolate intenso y textura suave.', 'centavos': 225},
    {'id': 4, 'nombre': 'Dona decorada', 'categoria': 'Postres', 'imagen': 'img/donas.jpg', 'alt': 'Donas con chocolate', 'descripcion': 'Dona dulce con cobertura.', 'centavos': 175},
    {'id': 5, 'nombre': 'Tostada con huevo', 'categoria': 'Salados', 'imagen': 'img/tostada.jpg', 'alt': 'Tostada con huevo frito', 'descripcion': 'Tostada crujiente con huevo.', 'centavos': 350},
    {'id': 6, 'nombre': 'Empanadas', 'categoria': 'Salados', 'imagen': 'img/empanadas.jpg', 'alt': 'Empanadas servidas en un plato', 'descripcion': 'Porción de empanadas doradas.', 'centavos': 275},
]


def obtener_productos():
    productos = []
    for producto in PRODUCTOS:
        precio = producto['centavos']
        texto = f'${precio // 100},{precio % 100:02d}'
        productos.append({**producto, 'precio': texto})
    return productos


def obtener_favoritos():
    return [p for p in obtener_productos() if p['id'] in (1, 3, 5)]


def obtener_categorias():
    productos = obtener_productos()
    return [
        {'id': nombre.lower(), 'nombre': nombre,
         'productos': [p for p in productos if p['categoria'] == nombre]}
        for nombre in ('Bebidas', 'Postres', 'Salados')
    ]
