from pathlib import Path
import shutil
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.test import Client, override_settings


class Command(BaseCommand):
    help = 'Genera HTML estático para Live Server, GitHub Pages o el validador W3C.'

    def handle(self, *args, **options):
        destino = settings.BASE_DIR / 'dist'
        if destino.is_symlink():
            raise CommandError('dist no puede ser un enlace simbólico.')
        destino.mkdir(exist_ok=True)
        rutas = {'/': 'index.html', '/menu/': 'menu.html', '/reservas/': 'reservas.html'}
        # Usar el cliente de pruebas renderiza las vistas reales, sin abrir un puerto.
        with override_settings(ALLOWED_HOSTS=['testserver'], EXPORTAR_ESTATICO=True, SECURE_SSL_REDIRECT=False, STATIC_URL='/static/'):
            cliente = Client()
            for ruta, archivo in rutas.items():
                respuesta = cliente.get(ruta)
                if respuesta.status_code != 200:
                    raise CommandError(f'{ruta}: HTTP {respuesta.status_code}')
                html = respuesta.content.decode('utf-8')
                for url, nombre in rutas.items():
                    for atributo in ('href', 'action'):
                        html = html.replace(f'{atributo}="{url}"', f'{atributo}="{nombre}"')
                        html = html.replace(f'{atributo}="{url}#', f'{atributo}="{nombre}#')
                html = html.replace('href="/static/', 'href="').replace('src="/static/', 'src="')
                (destino / archivo).write_text(html, encoding='utf-8')
        for carpeta in sorted((settings.BASE_DIR / 'apps').glob('*/static')):
            shutil.copytree(carpeta, destino, dirs_exist_ok=True)
        self.stdout.write(self.style.SUCCESS(f'Frontend generado en {destino}'))
