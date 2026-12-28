# Aroma Café — SGCF | Django modular y Render

**UTEQ · Aplicaciones Web · Quinto nivel A · Grupo 4**  
Integrantes: Robyn Willian Amagua Sacon, Erick Jhair Mera Arias y Alex Jose Mora Duarte.  
Docente: Ing. Mario Andrés Palma Jaramillo.  
Repositorio oficial: https://github.com/Emeraxs/APP_WEB_SGCF

## 1. Alcance

Prototipo académico de consumo en el local: inicio, menú, búsqueda, reserva en tres pasos, pedido anticipado con total y usuarios ficticios de JSONPlaceholder. Unidad I: HTML5/CSS3/JS ES6+, WCAG 2.1 AA y auditorías. Semana 5: Django 5.2, vistas, rutas, plantillas, POST, CSRF y validación del servidor. Render y la carpeta `apps/` son decisiones del equipo. La base de datos comercial, autenticación, pagos y persistencia quedan fuera de esta versión. El servidor recibe los datos ficticios de la reserva por POST, valida y devuelve el total; no guarda reservas.

## 2. Ejecutar

En VS Code, abre la carpeta que contiene `manage.py`. Terminal en Windows (PowerShell):

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test apps
.\.venv\Scripts\python.exe manage.py runserver
```

Abre http://127.0.0.1:8000/. En CMD puedes seguir las diapositivas: `py -m venv venv`, `venv\Scripts\activate`, `pip install -r requirements.txt`, `python manage.py runserver`. En Linux/macOS utiliza `python3 -m venv .venv` y `.venv/bin/python`. No necesitas PostgreSQL ni migraciones para estas vistas; SQLite solo está configurado como opción futura.

## 3. Apps y archivos para el compañero frontend

| App | Responsabilidad | Archivos principales |
|---|---|---|
| inicio | Inicio, base común, diseño e imágenes | `templates/inicio/`, `static/css/`, `static/img/` |
| productos | Catálogo y buscador | `catalogo.py`, `templates/productos/`, `static/js/menu.js` |
| reservas | Formulario, GET/POST, CSRF y validación | `views.py`, `validaciones.py`, `templates/reservas/`, `static/js/reservas.js` |
| pedidos | Catálogo compartido, cantidades y total | `servicios.py`, `templates/pedidos/`, `static/js/pedidos.js` |
| usuarios | API pública ficticia | `servicios.py`, `templates/usuarios/`, `static/js/app.js` |

`config/`: configuración y rutas generales. `manage.py`: comandos Django. `requirements.txt`: dependencias. `render.yaml`: despliegue. Todas las apps están registradas; pedidos y usuarios son componentes integrados, no páginas independientes. No cambiar los nombres de rutas, ids, nombres de campos ni bloques de plantillas sin coordinar con quien mantiene el JS y Python.

## 4. Vista estática

Para generar la vista estática desde la raíz del proyecto, ejecuta `.venv\Scripts\python.exe manage.py exportar_frontend`. La carpeta `dist/` sirve para revisar el frontend; no sustituye una ejecución de Django ni prueba el POST con CSRF. `vista_previa/` es auxiliar y no debe presentarse como evidencia de esa ejecución.

## 5. Resultados y alcance de la revisión

Consulta [documentacion/resultados.md](documentacion/resultados.md) para el estado de las pruebas y las evidencias. Los resultados sin capturas o registros verificables quedan pendientes. Lighthouse y WAVE no certifican por sí solos la conformidad completa con WCAG 2.1 AA.

El repositorio contiene configuración para GitHub Actions y Render; su presencia no demuestra que una ejecución o despliegue haya tenido éxito. Verifica sus resultados en los servicios correspondientes antes de afirmarlo.

