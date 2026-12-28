// Reserva: validación local, pasos y total en centavos.
const formulario = document.querySelector('#form-reserva');
if (formulario) {
  const fases = formulario.querySelectorAll('.fase');
  const indicadores = document.querySelectorAll('.ruta li');
  const pasoActual = document.querySelector('#paso-actual');
  const cantidades = formulario.querySelectorAll('.cantidad-producto');
  const total = document.querySelector('#total');
  const resultado = document.querySelector('#resultado-reserva');
  let paso = 0;

  function mostrarPaso(indice, moverFoco) {
    paso = indice;
    fases.forEach((fase, i) => { fase.hidden = i !== paso; });
    indicadores.forEach((indicador, i) => {
      if (i === paso) indicador.setAttribute('aria-current', 'step');
      else indicador.removeAttribute('aria-current');
    });
    pasoActual.textContent = 'Paso ' + (paso + 1) + ' de ' + fases.length;
    if (moverFoco) fases[paso].querySelector('input').focus();
  }

  function validarPaso(indice) {
    const campos = fases[indice].querySelectorAll('input, select, textarea');
    for (const campo of campos) {
      if (!campo.checkValidity()) {
        mostrarPaso(indice, false);
        campo.reportValidity();
        return false;
      }
    }
    return true;
  }


  formulario.querySelectorAll('button').forEach(boton => { boton.disabled = false; });
  formulario.querySelectorAll('.siguiente').forEach(boton => {
    boton.addEventListener('click', () => {
      if (validarPaso(paso)) mostrarPaso(paso + 1, true);
    });
  });
  formulario.querySelectorAll('.anterior').forEach(boton => {
    boton.addEventListener('click', () => mostrarPaso(paso - 1, true));
  });
  // Enter en los campos de los pasos 1 y 2 avanza solo si el paso es válido.
  formulario.addEventListener('keydown', evento => {
    if (evento.key === 'Enter' && paso < fases.length - 1 && evento.target.matches('input')) {
      evento.preventDefault();
      if (validarPaso(paso)) mostrarPaso(paso + 1, true);
    }
  });
  formulario.addEventListener('input', () => {
    resultado.textContent = '';
    calcularTotal(cantidades, total);
  });
  formulario.addEventListener('submit', evento => {
    for (let i = 0; i < fases.length; i += 1) {
      if (!validarPaso(i)) { evento.preventDefault(); return; }
    }
    if (formulario.dataset.modo !== 'estatico') return;
    evento.preventDefault();
    resultado.textContent = 'Validación correcta (simulación). Total estimado: ' + total.textContent + '. No se registró ninguna reserva real.';
  });
  // Si un campo oculto fuera inválido, mostrar su fase antes del foco nativo.
  let primerInvalido = false;
  formulario.addEventListener('invalid', evento => {
    if (primerInvalido) return;
    primerInvalido = true;
    setTimeout(() => { primerInvalido = false; }, 0);
    const fase = evento.target.closest('.fase');
    if (fase && fase.hidden) mostrarPaso(Array.from(fases).indexOf(fase), false);
  }, true);
  calcularTotal(cantidades, total);
  mostrarPaso(Number(formulario.dataset.paso) || 0, false);
  const respuestaServidor = document.querySelector('#respuesta-servidor');
  if (respuestaServidor) respuestaServidor.focus();
}
