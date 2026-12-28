// Total estimado del pedido, en centavos.
function calcularTotal(cantidades, total) {
  let centavos = 0;
  for (const campo of cantidades) {
    if (!campo.checkValidity()) {
      total.textContent = 'Revisa las cantidades';
      return;
    }
    centavos += Number(campo.value) * Number(campo.dataset.precio);
  }
  total.textContent = '$' + (centavos / 100).toFixed(2).replace('.', ',');
}

