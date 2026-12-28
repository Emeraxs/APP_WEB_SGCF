"""Reglas del servidor para la demostración; no almacena datos."""
from datetime import date
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from apps.productos.catalogo import obtener_productos

HORAS = [f'{hora:02d}:{minuto:02d}' for hora in range(9, 18) for minuto in (0, 30)]


def validar_reserva(datos):
    errores = []
    nombre = datos.get('nombre', '').strip()
    if not 3 <= len(nombre) <= 80:
        errores.append('El nombre debe tener entre 3 y 80 caracteres.')
    telefono = datos.get('telefono', '').strip()
    if len(telefono) != 10 or not telefono.isascii() or not telefono.isdigit():
        errores.append('El teléfono debe tener 10 dígitos.')
    correo = datos.get('correo', '').strip()
    try:
        validate_email(correo)
    except ValidationError:
        errores.append('El correo electrónico no es válido.')
    try:
        fecha = datos.get('fecha', '')
        if date.fromisoformat(fecha).isoformat() != fecha:
            raise ValueError
    except ValueError:
        errores.append('Selecciona una fecha válida.')
    if datos.get('hora') not in HORAS:
        errores.append('Selecciona una hora del horario disponible.')
    try:
        if not 1 <= int(datos.get('personas', '')) <= 6:
            raise ValueError
    except (ValueError, TypeError):
        errores.append('El número de personas debe ser un entero entre 1 y 6.')
    if len(datos.get('observaciones', '')) > 200:
        errores.append('Las observaciones no pueden superar 200 caracteres.')
    total = 0
    for producto in obtener_productos():
        try:
            cantidad = int(datos.get(f'cantidad-{producto["id"]}', ''))
            if not 0 <= cantidad <= 10:
                raise ValueError
            total += cantidad * producto['centavos']
        except (ValueError, TypeError):
            errores.append(f'Cantidad inválida para {producto["nombre"]} (0 a 10).')
    return errores, total
