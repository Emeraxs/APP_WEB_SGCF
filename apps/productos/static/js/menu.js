// Buscador del menú: normalizar texto y filtrar tarjetas.
const buscador = document.querySelector('#buscador');
if (buscador) {
  const productos = document.querySelectorAll('.grupo-menu .producto');
  const grupos = document.querySelectorAll('.grupo-menu');
  const estadoBusqueda = document.querySelector('#estado-busqueda');
  buscador.disabled = false;
  buscador.addEventListener('input', () => {
    const consulta = buscador.value.trim().toLowerCase();
    let encontrados = 0;
    for (const producto of productos) {
      const nombre = producto.querySelector('h3').textContent.toLowerCase();
      producto.hidden = !nombre.includes(consulta);
      if (!producto.hidden) encontrados += 1;
    }
    for (const grupo of grupos) {
      grupo.hidden = !grupo.querySelector('.producto:not([hidden])');
    }
    estadoBusqueda.textContent = encontrados ? encontrados + ' productos encontrados.' : 'Sin resultados.';
  });
  document.querySelectorAll('.categorias a').forEach(enlace => {
    enlace.addEventListener('click', () => {
      buscador.value = '';
      for (const producto of productos) producto.hidden = false;
      for (const grupo of grupos) grupo.hidden = false;
      estadoBusqueda.textContent = '';
    });
  });
}

