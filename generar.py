"""Genera las páginas de la wiki a partir de datos/hechizos.json.  Uso: python generar.py"""
import json, math, pathlib
from html import escape as e

AQUI = pathlib.Path(__file__).parent
HECHIZOS = json.loads((AQUI / 'datos/hechizos.json').read_text(encoding='utf-8'))
ACTUALIZADO = '23 de diciembre de 2026'

RUNAS = {
    'fuego': '....#,...#.,..#..,.#...,#....,.#...,..#..,...#.,....#',
    'agua': '#....,##...,#.#..,#..#.,#....,#....,#....,#....,#....',
    'tierra': '..#..,.#.#.,#...#,#...#,.#.#.,..#..,.#.#.,#...#,#...#',
    'viento': '#....,##...,#.#..,#..#.,##...,#.#..,#..#.,#....,#....',
}
AFINIDADES = {
    'fuego': ('Fuego', 'Kenaz, la antorcha', 'Daño que sigue haciendo daño: casi todo lo que toca se queda ardiendo.', 'Te propulsas hacia donde miras.'),
    'agua': ('Agua', 'Laguz, el lago', 'Mueve a los enemigos: los atrae, los lanza al aire o los aparta. Es la única que quita efectos negativos de todo tipo.', 'Un chorro a presión te impulsa.'),
    'tierra': ('Tierra', 'Othala, la tierra propia', 'Aguanta. Levanta muros y cúpulas de bloques que se deshacen solos, y tiene la cura instantánea más grande.', 'Vuelas despacio sobre una roca.'),
    'viento': ('Viento', 'Ansuz, el aliento', 'Poco daño y mucho control: aparta, desvía flechas y desaparece. Tiene el único vuelo libre.', 'Vuelas libremente.'),
}
CLASES = {'movilidad': 'Movilidad', 'ataque': 'Ataque', 'defensa': 'Defensa', 'curacion': 'Curación'}
CIRCULO = {'mano': 'en la mano', 'pies': 'en los pies', 'ambos': 'en la mano y en los pies', 'objetivo': 'donde apuntas'}
NAV = [
    ('index', 'Inicio', ''), ('primeros-pasos', 'Empezar', ''), ('fuego', 'Fuego', 'fuego'), ('agua', 'Agua', 'agua'),
    ('tierra', 'Tierra', 'tierra'), ('viento', 'Viento', 'viento'), ('hechizos', 'Hechizos', ''), ('ajustes', 'Ajustes', ''),
    ('hoja-de-ruta', 'Ruta', ''),
]


def num(x):
    return f'{x:g}'.replace('.', ',')


def runa(a):
    celdas = ''.join(f'<path d="M{x} {y}h1v1h-1z"/>' for y, f in enumerate(RUNAS[a].split(',')) for x, c in enumerate(f) if c == '#')
    return f'<svg class="runa" viewBox="0 0 5 9" aria-hidden="true">{celdas}</svg>'


# --- Planos: cada hechizo visto desde arriba, un cuadro = un bloque ---
AN, AL = 13, 11


def plano(h):
    f, t = h['efecto'], h['efecto']['tipo']
    zona, via = set(), set()
    centrado = t in ('onda', 'propio', 'vuelo') or f.get('forma') == 'cupula' or f.get('en_lanzador')
    jx, jy = 6, 5 if centrado else 10
    todo = [(x, y) for x in range(AN) for y in range(AL)]
    dist = lambda x, y, cx, cy: math.hypot(x - cx, y - cy)
    if t == 'proyectil':
        via = {(6, y) for y in range(0, 10)}
        pie = ('Cae con la gravedad.' if f.get('gravedad') else 'Vuela recto 3 s o hasta chocar.')
    elif t == 'rayo':
        largo = h['alcance']
        via = {(6, y) for y in range(max(0, 10 - largo), 10)}
        pie = f'Línea recta de {largo} bloques.' + (' El plano muestra los 10 primeros.' if largo > 10 else '')
    elif t == 'cono':
        zona = {(x, y) for x, y in todo if 0 < dist(x, y, jx, jy) <= f['alcance'] + .3 and y < jy
                and abs(math.degrees(math.atan2(x - jx, jy - y))) <= f['angulo'] / 2 + 4}
        pie = f'Abanico de {num(f["alcance"])} bloques y {num(f["angulo"])}°.'
    elif t in ('explosion', 'zona') and not centrado and f.get('forma') != 'muro':
        zona = {(x, y) for x, y in todo if dist(x, y, 6, 4) <= f['radio'] + .15}
        pie = f'Radio de {num(f["radio"])} bloques. Lo pones a {h["alcance"]} bloques como mucho.'
    elif f.get('forma') == 'muro':
        a = int(f['ancho'])
        zona = {(x, 5) for x in range(6 - a // 2, 7 + a // 2)}
        pie = f'{a} de ancho por {num(f["alto"])} de alto. Lo pones a {h["alcance"]} bloques como mucho.'
    elif f.get('forma') == 'cupula':
        zona = {(x, y) for x, y in todo if f['radio'] - .5 <= dist(x, y, jx, jy) < f['radio'] + .5}
        pie = f'Cúpula de radio {f["radio"]}. Tú quedas dentro.'
    elif t == 'onda' or f.get('en_lanzador') or f.get('radio_aliados'):
        r = f.get('radio_aliados') or f['radio']
        zona = {(x, y) for x, y in todo if 0 < dist(x, y, jx, jy) <= r + .15}
        pie = f'Radio de {num(r)} bloques a tu alrededor.'
    elif t == 'impulso':
        via = {(6, y) for y in range(4, 10)}
        pie = 'Sales despedido hacia donde miras.'
    elif t == 'vuelo':
        via = {(6, y) for y in (0, 1, 2, 3)} | {(x, 5) for x in (1, 2, 3, 4, 8, 9, 10, 11)} | {(6, y) for y in (7, 8, 9, 10)}
        pie = 'Te mueves en cualquier dirección.'
    else:
        pie = 'Solo te afecta a ti.'
    zona.discard((jx, jy))
    malla = ''.join(f'M{x} 0V{AL}' for x in range(AN + 1)) + ''.join(f'M0 {y}H{AN}' for y in range(AL + 1))
    bloque = lambda cs, k: f'<path class="{k}" d="' + ''.join(f'M{x} {y}h1v1h-1z' for x, y in sorted(cs)) + '"/>' if cs else ''
    return (f'<figure><svg class="plano" viewBox="-.05 -.05 {AN + .1} {AL + .1}" role="img" aria-label="Plano desde arriba. {e(pie)}">'
            f'<path class="c" d="{malla}"/>{bloque(via, "v")}{bloque(zona, "z")}'
            f'<path class="j" d="M{jx + .16} {jy + .16}h.68v.68h-.68z"/></svg><figcaption>{e(pie)}</figcaption></figure>')


def ficha(h):
    f = h['efecto']
    datos = [('maná', num(h['coste_mana'])), ('enfriamiento', num(h['enfriamiento']) + ' s')]
    if f.get('coste_por_segundo'):
        datos.append(('maná por segundo', num(f['coste_por_segundo'])))
    for k, n in (('dano', 'daño'), ('curar', 'cura'), ('cura', 'cura')):
        if f.get(k):
            datos.append((n, num(f[k])))
    lista = ''.join(f'<div><dt>{n}</dt><dd>{v}</dd></div>' for n, v in datos)
    aviso = ''
    if f.get('elevar') and f['tipo'] == 'explosion':
        aviso = '<p class="nota">La caída suma daño: en las pruebas, el total se acerca al doble o más del indicado.</p>'
    return (f'<article class="hechizo" id="{h["id"]}">{plano(h)}<div><h3>{e(h["nombre"])}</h3><p>{e(h["desc"])}</p>{aviso}'
            f'<dl class="datos">{lista}</dl><p>El círculo aparece {CIRCULO[h["circulo"]]}.</p></div></article>')


def pagina(ruta, titulo, desc, cuerpo, clase='', js=False):
    barra = ''
    for n, (r, nombre, c) in enumerate(NAV, 1):
        aqui = ' aria-current="page"' if r == ruta else ''
        barra += f'<li><a href="{r}.html" class="{(c + " f") if c else ""}"{aqui}><b aria-hidden="true">{n}</b><span>{nombre}</span></a></li>'
    pie = ''.join(f'<li><a href="{r}.html">{nombre}</a></li>' for r, nombre, _ in NAV)
    html = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<link rel="icon" href="recursos/icono.svg" type="image/svg+xml">
<link rel="stylesheet" href="recursos/estilo.css">
</head>
<body class="{clase}">
<a class="saltar" href="#contenido">Ir al contenido</a>
<main id="contenido">
{cuerpo}
</main>
<footer>
<ul>{pie}</ul>
<p>Datos del mod a {ACTUALIZADO}. Crónicas del Despertar es un proyecto de aficionado. No es un producto oficial de Minecraft ni está aprobado por Mojang o Microsoft, ni asociado con ellos.</p>
</footer>
<nav class="barra" aria-label="Páginas"><ol>{barra}</ol></nav>
<script src="recursos/wiki.js"></script>
</body>
</html>
'''
    (AQUI / f'{ruta}.html').write_text(html, encoding='utf-8')


# --- Inicio ---
bandas = ''.join(
    f'<li><a class="{a}" href="{a}.html">{runa(a)}<div><strong>{n}</strong><span>{e(mov)}</span></div></a></li>'
    for a, (n, _, _, mov) in AFINIDADES.items())
pagina('index', 'Crónicas del Despertar: wiki del mod', 'Wiki de Crónicas del Despertar, un mod de magia para Minecraft Java: afinidades, los 40 hechizos, controles y ajustes.', f'''
<h1>Crónicas del Despertar</h1>
<p class="entrada">Un mod de magia para Minecraft Java. Entras al mundo y despiertas con una afinidad que no eliges ni conoces: solo ves su runa. Para saber cuál es, tienes que sentarte a meditar.</p>
<section><h2>Las cuatro runas</h2><ul class="bandas">{bandas}</ul></section>
<section><h2>Antes de jugar</h2>
<ol class="pasos">
<li><h3>Está en desarrollo</h3><p>Ya funcionan el despertar, la meditación y los 40 hechizos de grado I. Todavía no hay descarga pública. La <a href="hoja-de-ruta.html">hoja de ruta</a> cuenta lo que viene.</p></li>
<li><h3>Versión</h3><p>Minecraft Java 26.1.2 con NeoForge. Necesita también el mod Player Animation Library, que dibuja la postura de meditar.</p></li>
<li><h3>Esta wiki</h3><p>Pulsa del <kbd>1</kbd> al <kbd>9</kbd> para cambiar de página, igual que con los huecos de la barra rápida.</p></li>
</ol></section>''')

# --- Afinidades ---
for a, (nombre, significado, texto, _) in AFINIDADES.items():
    suyos = [h for h in HECHIZOS if h['afinidad'] == a]
    partes = ''
    for c, cn in CLASES.items():
        partes += f'<section id="{c}"><h2>{cn}</h2>' + ''.join(ficha(h) for h in suyos if h['clase'] == c) + '</section>'
    pagina(a, f'{nombre} · Crónicas del Despertar', f'Los 10 hechizos de {nombre} de Crónicas del Despertar, con su plano en bloques, su coste y su enfriamiento.', f'''
<div class="cabecera">{runa(a)}<div><h1>{nombre}</h1><p class="entrada">{e(texto)}</p><p>Su runa es {significado}.</p></div></div>
<section><h2>Cómo leer los planos</h2><p>Cada hechizo se ve desde arriba y cada cuadro es un bloque. El cuadro hueco eres tú, mirando hacia arriba. Lo oscuro es la zona a la que afecta y lo claro, el recorrido.</p><p>El daño y la cura van en puntos de vida: 2 puntos son un corazón.</p></section>
{partes}''', a)

# --- Lista completa ---
orden = {c: i for i, c in enumerate(CLASES)}
filas = ''
for h in sorted(HECHIZOS, key=lambda h: (list(AFINIDADES).index(h['afinidad']), orden[h['clase']], h['nombre'])):
    a = h['afinidad']
    filas += (f'<tr data-afinidad="{a}" data-clase="{h["clase"]}"><th scope="row"><a href="{a}.html#{h["id"]}">{e(h["nombre"])}</a></th>'
              f'<td data-t="Afinidad"><span class="{a}"><i class="marca"></i></span>{AFINIDADES[a][0]}</td><td data-t="Clase">{CLASES[h["clase"]]}</td>'
              f'<td class="n" data-t="Maná">{num(h["coste_mana"])}</td><td class="n" data-t="Espera">{num(h["enfriamiento"])} s</td><td>{e(h["desc"])}</td></tr>')
boton = lambda g, v, n: f'<button type="button" data-grupo="{g}" data-valor="{v}" aria-pressed="false">{n}</button>'
pagina('hechizos', 'Los 40 hechizos · Crónicas del Despertar', 'Lista de los 40 hechizos de Crónicas del Despertar, con filtros por afinidad y clase.', f'''
<h1>Hechizos</h1>
<p class="entrada">Hay 40 de grado I, diez por afinidad. Tu personaje recibe cinco: el de movilidad de su afinidad y otros cuatro al azar.</p>
<div class="filtros" hidden>
<div><label for="buscar">Buscar</label><input id="buscar" type="search" placeholder="cura, muro, fuego…" autocomplete="off"></div>
<fieldset><legend>Afinidad</legend>{''.join(boton('afinidad', a, v[0]) for a, v in AFINIDADES.items())}</fieldset>
<fieldset><legend>Clase</legend>{''.join(boton('clase', c, n) for c, n in CLASES.items())}</fieldset>
</div>
<p id="cuenta" class="estado" role="status">40 hechizos</p>
<div class="rueda" tabindex="0" role="region" aria-label="Tabla"><table><thead><tr><th scope="col">Hechizo</th><th scope="col">Afinidad</th><th scope="col">Clase</th><th scope="col" class="n">Maná</th><th scope="col" class="n">Espera</th><th scope="col">Qué hace</th></tr></thead><tbody>{filas}</tbody></table></div>''')

# --- Primeros pasos ---
pagina('primeros-pasos', 'Primeros pasos · Crónicas del Despertar', 'Cómo despertar, descubrir tu afinidad meditando y lanzar tu primer hechizo en Crónicas del Despertar.', '''
<h1>Primeros pasos</h1>
<p class="entrada">De entrar al mundo a lanzar tu primer hechizo pasa más o menos un minuto. La mitad la pasas sentado.</p>
<section><h2>Tu primer minuto</h2><ol class="pasos">
<li><h3>Despiertas</h3><p>Ocurre solo, la primera vez que entras. Ves la runa de tu elemento, sin nombre. La tirada ya está hecha y no se puede elegir.</p></li>
<li><h3>Meditas</h3><p>Pulsa <kbd>M</kbd> de pie en el suelo, fuera del agua. Te sientas y la cámara pasa a tercera persona. Si te mueves o te hacen daño, se corta, pero el tiempo que llevas no se pierde.</p></li>
<li><h3>Descifras la runa</h3><p>A los 30 segundos de meditación sabes tu afinidad y aprendes cinco hechizos.</p></li>
<li><h3>Lanzas</h3><p>Tus hechizos ocupan los huecos 1 a 5 de la barra rápida. Elige un hueco y pulsa <kbd>Z</kbd>.</p></li>
</ol></section>
<section><h2>Teclas</h2><div class="rueda" tabindex="0" role="region" aria-label="Tabla"><table><thead><tr><th scope="col">Tecla</th><th scope="col">Para qué</th></tr></thead><tbody>
<tr><th scope="row"><kbd>M</kbd></th><td>Meditar y levantarte.</td></tr>
<tr><th scope="row"><kbd>Z</kbd> <kbd>X</kbd> <kbd>C</kbd> <kbd>V</kbd></th><td>Lanzar el hechizo que ese hueco tenga en esa tecla.</td></tr>
<tr><th scope="row"><kbd>K</kbd></th><td>Abrir el panel de conjuros, donde pones cada hechizo en su hueco y su tecla.</td></tr>
</tbody></table></div><p>Se cambian en Opciones, Controles, apartado «Crónicas del Despertar». Al principio cabe un hechizo por hueco.</p></section>
<section><h2>La tirada</h2><ol class="pasos">
<li><h3>Afinidad</h3><p>Fuego, Agua, Tierra o Viento, con la misma probabilidad.</p></li>
<li><h3>Segunda afinidad</h3><p>Una de cada cuatro personas tiene un eco de otra. Al descifrar la runa te enteras de cuál es, pero todavía no da hechizos. Tierra y Viento nunca salen juntas.</p></li>
<li><h3>Talento</h3><p>Un número oculto entre 0,8 y 1,5. Los altos son más raros. Servirá para ganar experiencia más deprisa cuando lleguen los niveles.</p></li>
</ol></section>
<section><h2>Maná y estamina</h2><p>Empiezas con 100 de cada. El maná vacío tarda un minuto en llenarse y la estamina, 15 segundos. Meditando, las dos van cuatro veces más rápido.</p><p>Si mueres, reapareces con las dos a cero. Los hechizos y la afinidad se conservan.</p></section>
<section><h2>Si un hechizo no sale</h2><ol class="pasos">
<li><h3>«Aún no está listo»</h3><p>Está en enfriamiento. Los segundos que faltan aparecen junto al nombre, abajo a la derecha.</p></li>
<li><h3>«No tienes maná»</h3><p>Espera o medita. Volar también gasta maná cada segundo: si se acaba en el aire, tienes 5 segundos de caída lenta.</p></li>
<li><h3>Estás meditando</h3><p>No se puede lanzar nada sentado. Pulsa <kbd>M</kbd> para levantarte.</p></li>
<li><h3>A otro jugador no le hace nada</h3><p>Por ahora los hechizos no dañan a jugadores ni a tus mascotas.</p></li>
</ol></section>''')

# --- Ajustes ---
fila = lambda n, d, v: f'<tr><th scope="row">{n}</th><td data-t="De serie">{v}</td><td>{d}</td></tr>'
tabla = lambda fs: '<div class="rueda" tabindex="0" role="region" aria-label="Tabla"><table><thead><tr><th scope="col">Ajuste</th><th scope="col">De serie</th><th scope="col">Qué cambia</th></tr></thead><tbody>' + ''.join(fila(*f) for f in fs) + '</tbody></table></div>'
pagina('ajustes', 'Ajustes · Crónicas del Despertar', 'Todos los ajustes de Crónicas del Despertar: barras, cámara, efectos, maná y meditación.', f'''
<h1>Ajustes</h1>
<p class="entrada">Están dentro del juego: Mods, Crónicas del Despertar, Configuración.</p>
<section><h2>Los tuyos</h2><p>Solo cambian lo que ves tú.</p>{tabla([
    ('Disposición de las barras', 'Esquina superior izquierda, verticales a los lados, o bajo los corazones y el hambre.', 'Esquina superior izquierda'),
    ('Mostrar números', 'Escribe el valor junto a cada barra.', 'Sí'),
    ('Tercera persona al meditar', 'La cámara cambia sola al sentarte y vuelve al levantarte.', 'Sí'),
    ('Efectos mágicos', '«Siempre» los muestra aunque tengas las partículas al mínimo. Los círculos se ven en los dos casos.', 'Siempre')])}</section>
<section><h2>Los del mundo</h2><p>En un servidor los decide quien lo administra y valen para todos.</p>{tabla([
    ('Maná máximo inicial', 'Con cuánto maná empieza cada jugador.', '100'),
    ('Estamina máxima inicial', 'Lo mismo para la estamina.', '100'),
    ('Segundos para llenar el maná', 'De vacío a lleno, sin meditar.', '60'),
    ('Segundos para llenar la estamina', 'De vacía a llena, sin meditar.', '15'),
    ('Regeneración al meditar', 'Cuántas veces más rápido se llenan las dos barras.', '× 4'),
    ('Segundos para descifrar la runa', 'Meditación que hace falta para descubrir la afinidad.', '30'),
    ('Hechizos por hueco', 'De 1 a 4. Con 4, cada hueco usa las teclas Z, X, C y V.', '1')])}</section>''')

# --- Hoja de ruta ---
fases = [
    ('0 · Cimientos', 'Hecha', 'Barras de maná y estamina, configuración y guardado.'),
    ('1 · Magia básica', 'Casi cerrada', 'Despertar, meditación y los 40 hechizos de grado I. Los hechizos ya están probados uno a uno; quedan comprobaciones con varios jugadores.'),
    ('2 · Animaciones', 'La siguiente', 'Cintas de energía alrededor de quien medita, y las demás animaciones que se decidan.'),
    ('3 · Progresión', 'Prevista', 'Niveles, reinos, árboles de habilidades, el Mundo Interior, el altar de runas y un aldeano mago con su torre.'),
    ('4 · Combate y mundo', 'Prevista', 'Criaturas con afinidad, brechas con oleadas, los dos primeros jefes y grimorios.'),
    ('5 · Profundidad', 'Prevista', 'Fusiones entre afinidades, ojos especiales y viaje por el mapa a saltos.'),
    ('6 · Final del juego', 'Prevista', 'Una dimensión propia, los reinos altos y la Ascensión.'),
    ('7 · Estructuras', 'Prevista', 'Arenas, torres, islas flotantes y mazmorras.'),
]
pagina('hoja-de-ruta', 'Hoja de ruta · Crónicas del Despertar', 'Qué está hecho y qué viene en Crónicas del Despertar, fase a fase.', f'''
<h1>Hoja de ruta</h1>
<p class="entrada">El mod se hace por fases y cada una se juega antes de empezar la siguiente. No hay fechas. Lo previsto puede cambiar.</p>
<section><h2>Las fases</h2><ol class="pasos">{''.join(f'<li><div><h3>{n}</h3><p class="estado">{s}</p></div><p>{d}</p></li>' for n, s, d in fases)}</ol></section>
<section><h2>Más afinidades</h2><p>Rayo, Naturaleza, Metal, Luz, Oscuridad y otras llegarán después, en actualizaciones, cada una con sus diez hechizos.</p></section>''')

(AQUI / 'recursos/icono.svg').write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-3 -1 11 11" shape-rendering="crispEdges"><path fill="#ff8b36" d="M-3-1h11v11h-11z"/><path fill="#220d02" d="'
    + ''.join(f'M{x} {y}h1v1h-1z' for y, f in enumerate(RUNAS['fuego'].split(',')) for x, c in enumerate(f) if c == '#') + '"/></svg>', encoding='utf-8')
print('Páginas generadas:', len(NAV))
