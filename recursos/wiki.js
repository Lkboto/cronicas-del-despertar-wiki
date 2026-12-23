// Las teclas 1 a 9 cambian de página, como los huecos de la barra rápida.
addEventListener('keydown', e => {
  if (e.ctrlKey || e.altKey || e.metaKey || e.target.closest('input')) return;
  if (/^[1-9]$/.test(e.key)) document.querySelectorAll('.barra a')[e.key - 1]?.click();
});
const buscar = document.querySelector('#buscar');
if (buscar) {
  document.querySelector('.filtros').hidden = false;
  const filas = [...document.querySelectorAll('tbody tr')];
  const cuenta = document.querySelector('#cuenta');
  const plano = t => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const elegido = { afinidad: '', clase: '' };
  const aplicar = () => {
    const q = plano(buscar.value.trim());
    let n = 0;
    for (const f of filas) {
      const ve = (!elegido.afinidad || f.dataset.afinidad === elegido.afinidad)
        && (!elegido.clase || f.dataset.clase === elegido.clase)
        && plano(f.textContent).includes(q);
      f.hidden = !ve;
      n += ve;
    }
    cuenta.textContent = n === 1 ? '1 hechizo' : n ? n + ' hechizos' : 'Ningún hechizo coincide. Prueba con otra palabra o quita un filtro.';
  };
  buscar.addEventListener('input', aplicar);
  document.querySelectorAll('.filtros button').forEach(b => b.addEventListener('click', () => {
    const { grupo, valor } = b.dataset;
    elegido[grupo] = elegido[grupo] === valor ? '' : valor;
    document.querySelectorAll(`[data-grupo=${grupo}]`).forEach(x => x.setAttribute('aria-pressed', x.dataset.valor === elegido[grupo]));
    aplicar();
  }));
}
