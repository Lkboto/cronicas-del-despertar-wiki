const $ = (s, d = document) => d.querySelector(s), $$ = (s, d = document) => [...d.querySelectorAll(s)];
const plano = t => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
const num = (x, d = 1) => x.toLocaleString('es-ES', { maximumFractionDigits: d });

// --- Índice en pantallas estrechas ---
const lado = $('.lado'), abre = $('.abre');
const menu = si => { lado.classList.toggle('menu', si); abre.setAttribute('aria-expanded', si); abre.textContent = si ? 'Cerrar' : 'Índice'; };
abre.addEventListener('click', () => menu(!lado.classList.contains('menu')));
$('#indice').addEventListener('click', e => e.target.closest('a') && menu(false));
const aqui = $('#indice [aria-current]');
if (aqui) $('#indice').scrollTop = aqui.offsetTop - $('#indice').offsetTop - 120;

// Marca en el índice el apartado que se está leyendo.
const subs = $$('#indice li ul a'), sitios = subs.map(a => document.getElementById(decodeURIComponent(a.hash.slice(1))));
if (subs.length) {
  const marca = () => {
    let k = -1;
    sitios.forEach((s, i) => { if (s && s.getBoundingClientRect().top < innerHeight * .3) k = i; });
    subs.forEach((a, i) => a.classList.toggle('aqui', i === k));
  };
  addEventListener('scroll', marca, { passive: true }); marca();
}

// --- Buscador ---
const q = $('#q'), hall = $('#hallados');
const datos = (window.INDICE || []).map(([t, u, k, x]) => ({ t, u, k, x, pt: plano(t), px: plano(t + ' ' + k + ' ' + x) }));
let sel = -1, res = [];
function buscar() {
  const v = plano(q.value.trim()), ps = v.split(/\s+/).filter(Boolean);
  sel = -1; res = [];
  if (v) {
    const una = v.length === 1; // una sola letra: se busca la tecla
    res = datos.map(d => {
      if (una ? !(d.k === 'Tecla' && d.pt.startsWith(v + ' ')) : !ps.every(p => d.px.includes(p))) return null;
      return { d, n: (d.pt === v ? 0 : d.pt.startsWith(v) ? 1 : d.pt.split(/[^a-z0-9]+/).some(w => w.startsWith(v)) ? 2 : d.pt.includes(v) ? 3 : 5) + (d.k === 'Mensaje' ? .5 : 0) };
    }).filter(Boolean).sort((a, b) => a.n - b.n).slice(0, 12).map(r => r.d);
  }
  hall.replaceChildren(...res.map((d, i) => {
    const li = document.createElement('li'), b = document.createElement('b'), s = document.createElement('span');
    li.role = 'option'; li.id = 'r' + i; b.textContent = d.t; s.textContent = d.k + (d.x ? '. ' + d.x.slice(0, 90) + (d.x.length > 90 ? '…' : '') : '');
    li.append(b, s);
    li.addEventListener('mousedown', e => { e.preventDefault(); ir(d); });
    return li;
  }));
  if (v && !res.length) {
    const li = document.createElement('li'); li.className = 'nada'; li.textContent = 'Nada con «' + q.value.trim() + '». Prueba con una sola palabra.'; hall.append(li);
  }
  hall.hidden = !v; q.setAttribute('aria-expanded', !!v); q.removeAttribute('aria-activedescendant');
}
function ir(d) { hall.hidden = true; q.value = ''; q.blur(); menu(false); location.href = d.u; }
function elige(n) {
  if (!res.length) return;
  sel = (n + res.length) % res.length;
  [...hall.children].forEach((li, i) => li.setAttribute('aria-selected', i === sel));
  hall.children[sel].scrollIntoView({ block: 'nearest' }); q.setAttribute('aria-activedescendant', 'r' + sel);
}
q.addEventListener('input', buscar);
q.addEventListener('focus', () => q.value && buscar());
q.addEventListener('blur', () => { hall.hidden = true; q.setAttribute('aria-expanded', false); });
q.addEventListener('keydown', e => {
  if (e.key === 'ArrowDown') { e.preventDefault(); elige(sel + 1); }
  else if (e.key === 'ArrowUp') { e.preventDefault(); elige(sel - 1); }
  else if (e.key === 'Escape') { q.value = ''; buscar(); q.blur(); }
});
$('.busca').addEventListener('submit', e => { e.preventDefault(); if (res.length) ir(res[Math.max(0, sel)]); });

// --- Teclado: se puede pulsar en la pantalla o en el teclado de verdad ---
const teclas = $$('.viva'), visor = $('.visor');
const cual = k => { k = k === ' ' ? 'Espacio' : k.toUpperCase(); return /^[1-9]$/.test(k) ? '1-9' : k; };
function ensena(k) {
  if (!teclas.some(t => t.dataset.k === k)) return false;
  teclas.forEach(t => t.classList.toggle('sel', t.dataset.k === k));
  if (visor) $$('.mando', visor).forEach(m => { m.hidden = m.dataset.de !== k; });
  else location.hash = teclas.find(t => t.dataset.k === k).hash;
  return true;
}
if (teclas.length) {
  if (visor) {
    teclas.forEach(t => t.addEventListener('click', e => { if (e.ctrlKey || e.metaKey || e.shiftKey) return; e.preventDefault(); ensena(t.dataset.k); }));
    ensena('M');
  }
}
addEventListener('keydown', e => {
  if (e.ctrlKey || e.altKey || e.metaKey || e.target.closest('input,select,textarea')) return;
  if (e.key === '/') { e.preventDefault(); q.focus(); }
  else if (teclas.length && e.key.length === 1 && !(e.key === ' ' && (!visor || e.target.closest('a,button')))) {
    if (ensena(cual(e.key)) && e.key === ' ') e.preventDefault();
  }
});

// --- Tabla de hechizos ---
const filtro = $('#buscar');
if (filtro) {
  const cuerpo = $('.hechizos tbody'), filas = $$('tr', cuerpo), elegido = {};
  filas.forEach(f => { f.txt = plano(f.textContent); });
  const aplicar = () => {
    const ps = plano(filtro.value.trim()).split(/\s+/); let n = 0;
    for (const f of filas) {
      f.hidden = !(Object.entries(elegido).every(([g, v]) => !v || f.dataset[g] === v) && ps.every(p => f.txt.includes(p)));
      n += !f.hidden;
    }
    $('#cuenta').textContent = n === 1 ? '1 hechizo' : n ? n + ' hechizos' : 'Ningún hechizo coincide. Quita un filtro o cambia la palabra.';
  };
  filtro.addEventListener('input', aplicar);
  $$('.filtros button').forEach(b => b.addEventListener('click', () => {
    const { grupo, valor } = b.dataset;
    elegido[grupo] = elegido[grupo] === valor ? '' : valor;
    $$(`[data-grupo=${grupo}]`).forEach(x => x.setAttribute('aria-pressed', x.dataset.valor === elegido[grupo]));
    aplicar();
  }));
  $$('.ord').forEach(b => b.addEventListener('click', () => {
    const d = b.dataset.dir === '1' ? -1 : 1, k = b.dataset.ord;
    $$('.ord').forEach(x => { delete x.dataset.dir; x.closest('th').removeAttribute('aria-sort'); });
    b.dataset.dir = d; b.closest('th').setAttribute('aria-sort', d > 0 ? 'ascending' : 'descending');
    cuerpo.append(...filas.toSorted((x, y) => d * (x.dataset[k] - y.dataset[k])));
  }));
}

// --- Calculadoras: las mismas fórmulas que usa el mod ---
const tiempo = s => s < 90 ? num(s, 0) + ' s' : s < 5400 ? num(s / 60, 0) + ' min' : num(s / 3600) + ' h';
const CUENTAS = {
  meditar(c, v) {
    const m = Math.min(3, Math.max(.5, 1 + v('entorno') + $$('[data-v]', c).reduce((s, i) => s + (i.checked ? +i.dataset.v : 0), 0) + ($('#c-ene', c).checked ? 0 : .1)));
    const n = v('nivel'), bonus = 1 + v('nodos') + .02 * v('espiritu'), s = (3 + .5 * n) * m * bonus;
    return `<strong>×${num(m, 2)}</strong> ${num(s)} de experiencia y ${num(m * bonus, 2)} de Poder de tu afinidad por segundo. Del nivel ${n} al ${n + 1}: ${tiempo(100 * n ** 1.8 / s)} con talento 1.`;
  },
  dano(c, v) {
    const m = 1 + .015 * v('int') + v('nodos') / 100 + .003 * v('dominio') + .05 * (v('reino') - 1) + v('terreno') + ($('[name=grimorio]', c).checked ? .1 : 0);
    const d = v('base') * m * v('ojo') * v('rival');
    return `<strong>${num(d)}</strong> de daño, ${num(d / 2)} corazones. Crítico: ${num(d * 1.6)}. A otro jugador: ${num(v('base') * m * v('ojo') * .6)}.`;
  },
};
$$('.calc').forEach(c => {
  const v = n => { const i = $(`[name=${n}]`, c), x = +i.value || 0; return i.type === 'number' ? Math.min(+i.max, Math.max(+i.min, x)) : x; };
  const pinta = () => { $('output', c).innerHTML = CUENTAS[c.dataset.calc](c, v); };
  c.addEventListener('input', pinta); pinta();
});
