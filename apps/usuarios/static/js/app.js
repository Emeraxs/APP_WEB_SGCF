// 1. Consumo de JSONPlaceholder (página principal).
const botonUsuarios = document.querySelector('#cargar-usuarios');
const estadoAPI = document.querySelector('#estado-api');
const tarjetas = document.querySelector('#usuarios');

function mostrarUsuarios(usuarios) {
  tarjetas.textContent = '';
  for (const usuario of usuarios) {
    const tarjeta = document.createElement('article');
    tarjeta.classList.add('tarjeta');
    const nombre = document.createElement('h3');
    nombre.textContent = usuario.name;
    const alias = document.createElement('p');
    alias.textContent = 'Usuario: ' + usuario.username;
    const ciudad = document.createElement('p');
    ciudad.textContent = 'Ciudad: ' + usuario.address.city;
    tarjeta.append(nombre, alias, ciudad);
    tarjetas.append(tarjeta);
  }
}

async function cargarUsuarios() {
  botonUsuarios.disabled = true;
  tarjetas.textContent = '';
  estadoAPI.textContent = 'Cargando usuarios…';
  const controlador = new AbortController();
  const espera = setTimeout(() => controlador.abort(), 12000);
  try {
    const response = await fetch(document.querySelector('#api').dataset.url, { signal: controlador.signal });
    if (!response.ok) {
      throw new Error('Respuesta HTTP no válida');
    }
    const usuarios = await response.json();
    if (!Array.isArray(usuarios)) throw new Error('Formato de datos no válido');
    mostrarUsuarios(usuarios);
    estadoAPI.textContent = usuarios.length + ' usuarios de demostración cargados.';
  } catch (error) {
    tarjetas.textContent = '';
    estadoAPI.textContent = 'No se pudieron cargar los usuarios. Revisa la conexión y vuelve a intentar.';
  } finally {
    clearTimeout(espera);
    botonUsuarios.disabled = false;
  }
}

if (botonUsuarios) {
  botonUsuarios.disabled = false;
  botonUsuarios.addEventListener('click', cargarUsuarios);
}

