# Aroma Café — Aplicaciones Web

Prototipo académico de un sistema de pedidos y reservas para consumo dentro de una cafetería.

## Cómo abrirlo

1. Descomprimir el ZIP completo.
2. Abrir la carpeta `Aroma_Cafe` desde Visual Studio Code.
3. Abrir `index.html` con Live Server o con el navegador. Mantener la estructura de carpetas.

## Archivos

- `index.html`: presentación, favoritos, modalidades de atención.
- `menu.html`: catálogo de seis productos, categorías y enlaces a reservas.
- `reservas.html`: datos de visita, pedido anticipado opcional y datos de contacto.
- `css/estilos.css`: hoja de estilos externa compartida, organizada por secciones.
- `img/`: fotografías de ejemplo tomadas del ZIP UniBite proporcionado por el equipo; ilustración y logotipo SVG de ejemplo.

## Alcance y accesibilidad

HTML5 y CSS3 únicamente. Se emplean etiquetas semánticas, Grid, Flexbox, variables CSS, media queries, enlaces internos, etiquetas de formulario, validación nativa y foco visible. La reserva mantiene una sola fase visible con `:target` y el selector de hermanos `~`. Cada grupo de campos se valida de forma nativa con `fieldset`, `:valid` e `:invalid`. Los datos se conservan al avanzar y retroceder dentro de la misma página. El pedido es opcional: las cantidades empiezan en cero. No hay JavaScript ni `:has()`. Las técnicas `:target`, `~` y `fieldset` son complementarias al material revisado y se conservan para cumplir el requisito de fases sin programación.

El botón Comprobar datos activa la validación nativa; no registra reservas, no guarda datos ni calcula un total. No se incluyen atributos `name` en los controles para que los datos personales no se envíen en la URL de esta demostración. Los enlaces a reservas no transfieren productos automáticamente. Horarios, precios y nombre comercial son ilustrativos. La disponibilidad, la persistencia, la lógica del pedido, la administración se dejan para una etapa posterior.

## Cambios V2
- Reserva con tres pantallas consecutivas, sin JavaScript.
- Tarjeta lateral del menú alineada con Bebidas; las categorías siguen siendo enlaces internos.
- Footer compacto en las tres páginas, inspirado en el panel interno de UniBite.

## Cambios V3
- Encabezado como en el ejercicio Mi cuenta: marca a la izquierda, menú a la derecha, sin botón redundante. No se añade una página Mi cuenta.
- Campos de cantidades numéricos con min, max y step, como en la semana 2.
- Se elimina :has() y se simplifica el control de fases.
- Se conservan los tres apartados, la paleta, las tarjetas, los filtros por enlaces y el footer compacto.

## Material de referencia del curso
- EJERCICIO.zip, mi-cuenta.html e index.html: header, nav, ul/li/a, página activa con aria-current, footer sencillo.
- HTML y HTML5 para el desarrollo web (semana 2), diapositivas 11, 15–17: semántica, formularios, tipos y validación nativa.
- CSS para el diseño y la presentación web (semana 3), diapositivas 6–8, 10, 14–19 y 21: hoja externa, selectores, caja, Flexbox, Grid, diseño responsivo y variables.
- La validación del formulario es local; los datos no tienen name para evitar enviarlos por URL. Es una decisión de esta maqueta, no un ejemplo de envío real.

## Cambios V4 — organización del código

- Indentación de dos espacios en HTML siguiendo el ejemplo `mi-cuenta.html` del curso.
- Comentarios breves en encabezado, contenido, catálogo, fases y pie de página.
- Etiquetas sencillas en una sola línea, atributos ordenados y caracteres en UTF-8.
- CSS con reglas separadas y un bloque duplicado agrupado; se conservan los selectores necesarios para las fases.
- No se modifica el contenido, los recursos, los enlaces ni la lógica del prototipo.
- Comparación estática del árbol HTML y las declaraciones CSS respecto de V3. Pendiente comprobar visualmente en navegador y herramientas W3C, WAVE y Lighthouse.
