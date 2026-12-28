# Resultados y evidencias — Aroma Café

Estado de preparación del commit 6. Este registro separa las cifras del plan de las pruebas comprobadas con evidencia.

## Ejecución automatizada comprobada

La ejecución de GitHub Actions del commit `fb019ac` terminó con éxito: https://github.com/Emeraxs/APP_WEB_SGCF/actions/runs/52223929117. El registro muestra 10 pruebas Django aprobadas y puntuaciones de accesibilidad Lighthouse móvil de 100 para inicio, menú y reservas. Son resultados del entorno automatizado, no capturas de Lighthouse en incógnito ni una prueba de conformidad completa con WCAG 2.1 AA.

## Estado pendiente

Lighthouse en incógnito y WAVE: pendientes de informes o capturas reales del antes y después, con página, navegador, fecha y versión. Los resultados de Actions no sustituyen esas evidencias.

Validación HTML/CSS: pendientes de informes trazables. El plan menciona indisponibilidad de los validadores oficiales W3C y alternativas; faltan el registro de la incidencia, las herramientas utilizadas y sus salidas para confirmar esos resultados.

Django local: no se ejecutaron pruebas en esta preparación; VS Code no abrió la terminal en el espacio de trabajo restringido. Las 10 pruebas indicadas arriba corresponden a Actions.

Funcional: pendientes los registros de reserva POST/CSRF y total, API real (carga, error y recuperación), búsqueda, teclado y diseño adaptable. Las capturas simuladas del ZIP no prueban estos casos en la aplicación real. Render: pendiente de verificar el despliegue en el servicio.

## Evidencias auxiliares de la vista previa estática

En `documentacion/evidencias_auxiliares/`: `comparacion_enter.png`, `reservas_320_viewport.png`, `04_reserva_simulada.png`, `05_api_simulada.png`, `06_error_simulado.png` y `RESULTADOS_REVISION.txt`.

Son pruebas auxiliares de la vista previa estática. La API y la reserva mostradas son simuladas. La comparación de Enter corresponde a una corrección funcional, no a una auditoría Lighthouse o WAVE.

## Cómo completar este registro

Para cada prueba, registra fecha, commit o versión, URL o ruta, entorno, herramienta y resultado; enlaza la captura o salida original. Para comparaciones, conserva ambos estados en condiciones equivalentes. Incorpora solo evidencias reales seleccionadas en `documentacion/evidencias_finales/` cuando estén disponibles.