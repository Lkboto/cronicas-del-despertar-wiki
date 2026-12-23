"""Genera las páginas de la wiki a partir de datos/hechizos.json.  Uso: python generar.py"""
import json, math, pathlib
from html import escape as e

AQUI = pathlib.Path(__file__).parent
lee = lambda n: json.loads((AQUI / f'datos/{n}.json').read_text(encoding='utf-8'))
HECHIZOS, ARBOLES, OBJ, TXT = lee('hechizos'), lee('arboles'), lee('objetos'), lee('textos')
C = 'cronicas_despertar.'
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
FUSIONES = {'vapor': ('Vapor', 'fuego', 'agua'), 'lava': ('Lava', 'fuego', 'tierra'), 'llama_abrasadora': ('Llama abrasadora', 'fuego', 'viento'), 'madera': ('Madera', 'agua', 'tierra'), 'hielo': ('Hielo', 'agua', 'viento')}
ROMANO = {1: 'I', 2: 'II', 3: 'III', 6: 'VI'}
CLASES = {'movilidad': 'Movilidad', 'ataque': 'Ataque', 'defensa': 'Defensa', 'curacion': 'Curación'}
CIRCULO = {'mano': 'en la mano', 'pies': 'en los pies', 'ambos': 'en la mano y en los pies', 'objetivo': 'donde apuntas'}
NAV = [
    ('index', 'Inicio', ''), ('primeros-pasos', 'Empezar', ''), ('fuego', 'Fuego', 'fuego'), ('agua', 'Agua', 'agua'),
    ('tierra', 'Tierra', 'tierra'), ('viento', 'Viento', 'viento'), ('hechizos', 'Hechizos', ''), ('progresion', 'Reinos', ''),
    ('guia', 'Guía', ''),
]
# Páginas que cuelgan de «Guía»
MAS = [
    ('arboles', 'Árboles de habilidades', 'Los 14 árboles, nodo a nodo: qué dan, qué cuestan y qué piden.'),
    ('fusiones', 'Fusiones', 'Los 10 hechizos que salen de juntar dos afinidades.'),
    ('criaturas', 'Criaturas y Brechas', 'Los cuatro elementales, los dos jefes, las oleadas y su botín.'),
    ('objetos', 'Objetos y runas', 'Recetas, altar de runas, encantamientos y lo que vende el arcanista.'),
    ('mundo', 'Mundo', 'Mundo Interior, Velo Astral, terreno, torres y arenas.'),
    ('ojos-y-movimiento', 'Ojos y movimiento', 'Impulso, saltos, paso de sombra, Viaje del Viento y los seis ojos.'),
    ('ajustes', 'Ajustes', 'Lo que se puede cambiar, en tu juego y en el mundo.'),
    ('hoja-de-ruta', 'Hoja de ruta', 'Qué se puede jugar ya y qué falta.'),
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
    if t == 'multiple':
        # Se dibuja el efecto que más ocupa.
        f = max(f['efectos'], key=lambda q: q.get('radio', 0))
        t = f['tipo']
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
    elif t == 'abanico':
        zona = {(x, y) for x, y in todo if 0 < dist(x, y, jx, jy) and y < jy and abs(math.degrees(math.atan2(x - jx, jy - y))) <= f['angulo'] / 2 + 3}
        pie = f'{f["cantidad"]} proyectiles en un abanico de {num(f["angulo"])}°. Siguen 3 s o hasta chocar.'
    elif t == 'fila':
        zona = {(x, y) for x in (5, 6, 7) for y in range(0, 9)}
        pie = f'Avanza {f["largo"]} bloques en línea recta por el suelo.' + (' El plano muestra los 10 primeros.' if f['largo'] > 10 else '')
    elif t == 'meteoros':
        zona = {(x, y) for x, y in todo if dist(x, y, 6, 4) <= f['radio'] + .15}
        pie = f'{f["cantidad"]} impactos repartidos en un radio de {num(f["radio"])} bloques. Lo pones a {h["alcance"]} bloques como mucho.'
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
    if f['tipo'] == 'multiple':
        f = {**max(f['efectos'], key=lambda q: q.get('dano', 0)), 'tipo': 'multiple'}
    datos = [('maná', num(h['coste_mana'])), ('enfriamiento', num(h['enfriamiento']) + ' s')]
    if h['grado'] > 1:
        datos.insert(0, ('grado', ROMANO[h['grado']]))
    if h.get('coste_esencia'):
        datos.append(('esencia', num(h['coste_esencia'])))
    if f.get('coste_por_segundo'):
        datos.append(('maná por segundo', num(f['coste_por_segundo'])))
    for k, n in (('dano', 'daño'), ('curar', 'cura'), ('cura', 'cura')):
        if f.get(k):
            datos.append((n, num(f[k])))
    lista = ''.join(f'<div><dt>{n}</dt><dd>{v}</dd></div>' for n, v in datos)
    aviso = ''
    return (f'<article class="hechizo" id="{h["id"]}">{plano(h)}<div><h3>{e(h["nombre"])}</h3><p>{e(h["desc"])}</p>{aviso}'
            f'<dl class="datos">{lista}</dl><p>El círculo aparece {CIRCULO[h["circulo"]]}.</p></div></article>')


def pagina(ruta, titulo, desc, cuerpo, clase='', js=False):
    barra = ''
    for n, (r, nombre, c) in enumerate(NAV, 1):
        aqui = ' aria-current="page"' if r == ruta or r == 'guia' and ruta in [m[0] for m in MAS] else ''
        barra += f'<li><a href="{r}.html" class="{(c + " f") if c else ""}"{aqui}><b aria-hidden="true">{n}</b><span>{nombre}</span></a></li>'
    pie = ''.join(f'<li><a href="{r}.html">{nombre}</a></li>' for r, nombre, _ in NAV + MAS)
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
pagina('index', 'Crónicas del Despertar: wiki del mod', 'Wiki de Crónicas del Despertar, un mod de magia para Minecraft Java: afinidades, los 66 hechizos, reinos, árboles, criaturas, objetos y controles.', f'''
<h1>Crónicas del Despertar</h1>
<p class="entrada">Un mod de magia para Minecraft Java. Entras al mundo y despiertas con una afinidad que no eliges ni conoces: solo ves su runa. Para saber cuál es, tienes que sentarte a meditar.</p>
<section><h2>Las cuatro runas</h2><ul class="bandas">{bandas}</ul></section>
<section><h2>Antes de jugar</h2>
<ol class="pasos">
<li><h3>Está en desarrollo</h3><p>Hay una primera versión jugable de principio a fin con cuatro afinidades, pero los números cambiarán. Todavía no hay descarga pública. La <a href="hoja-de-ruta.html">hoja de ruta</a> cuenta lo que viene.</p></li>
<li><h3>Versión</h3><p>Minecraft Java 26.1.2 con NeoForge. Necesita también el mod Player Animation Library, que dibuja la postura de meditar.</p></li>
<li><h3>El camino</h3><p>Meditas, subes de nivel, rompes la barrera de cada <a href="progresion.html">reino</a> y compras nodos en los <a href="arboles.html">árboles</a>. Por el camino cierras <a href="criaturas.html">Brechas</a>, vences a dos jefes y abres un <a href="mundo.html">Velo</a>.</p></li>
<li><h3>Esta wiki</h3><p>Pulsa del <kbd>1</kbd> al <kbd>9</kbd> para cambiar de página, igual que con los huecos de la barra rápida.</p></li>
</ol></section>''')

# --- Afinidades ---
for a, (nombre, significado, texto, _) in AFINIDADES.items():
    suyos = sorted((h for h in HECHIZOS if h['afinidad'] == a and not h.get('fusion')), key=lambda h: h['grado'])
    partes = ''
    for c, cn in CLASES.items():
        partes += f'<section id="{c}"><h2>{cn}</h2>' + ''.join(ficha(h) for h in suyos if h['clase'] == c) + '</section>'
    pagina(a, f'{nombre} · Crónicas del Despertar', f'Los 14 hechizos de {nombre} de Crónicas del Despertar, con su plano en bloques, su coste y su enfriamiento.', f'''
<div class="cabecera">{runa(a)}<div><h1>{nombre}</h1><p class="entrada">{e(texto)}</p><p>Su runa es {significado}.</p></div></div>
<section><h2>Cómo leer los planos</h2><p>Cada hechizo se ve desde arriba y cada cuadro es un bloque. El cuadro hueco eres tú, mirando hacia arriba. Lo oscuro es la zona a la que afecta y lo claro, el recorrido.</p><p>El daño y la cura van en puntos de vida: 2 puntos son un corazón. Son los valores base, antes de sumar estadísticas, nodos, reino y terreno.</p><p>Los de grado I te tocan al despertar o al ganar la afinidad. Los de grado II, III y VI se compran en el <a href="arboles.html#{a}">árbol de {nombre}</a>.</p></section>
{partes}''', a)

# --- Lista completa ---
orden = {c: i for i, c in enumerate(CLASES)}
filas = ''
for h in sorted(HECHIZOS, key=lambda h: (list(AFINIDADES).index(h['afinidad']), h['grado'], orden[h['clase']], h['nombre'])):
    a = h['afinidad']
    filas += (f'<tr data-afinidad="{a}" data-clase="{h["clase"]}"><th scope="row"><a href="{"fusiones" if h.get("fusion") else a}.html#{h["id"]}">{e(h["nombre"])}</a></th>'
              f'<td data-t="Afinidad"><span class="{a}"><i class="marca"></i></span>{AFINIDADES[a][0]}</td><td data-t="Clase">{CLASES[h["clase"]]}</td>'
              f'<td data-t="Grado">{ROMANO[h["grado"]]}{" · " + FUSIONES[h["fusion"]][0] if h.get("fusion") else ""}</td><td class="n" data-t="Maná">{num(h["coste_mana"])}</td><td class="n" data-t="Espera">{num(h["enfriamiento"])} s</td><td>{e(h["desc"])}</td></tr>')
boton = lambda g, v, n: f'<button type="button" data-grupo="{g}" data-valor="{v}" aria-pressed="false">{n}</button>'
pagina('hechizos', 'Los 66 hechizos · Crónicas del Despertar', 'Lista de los 66 hechizos de Crónicas del Despertar, con filtros por afinidad y clase.', f'''
<h1>Hechizos</h1>
<p class="entrada">Hay 66: diez de grado I y cuatro más altos por afinidad, y diez de fusión. Empiezas con cinco de grado I: el de movilidad de tu afinidad y otros cuatro al azar. No puedes lanzar un grado mayor que tu reino.</p>
<div class="filtros" hidden>
<div><label for="buscar">Buscar</label><input id="buscar" type="search" placeholder="cura, muro, fuego…" autocomplete="off"></div>
<fieldset><legend>Afinidad</legend>{''.join(boton('afinidad', a, v[0]) for a, v in AFINIDADES.items())}</fieldset>
<fieldset><legend>Clase</legend>{''.join(boton('clase', c, n) for c, n in CLASES.items())}</fieldset>
</div>
<p id="cuenta" class="estado" role="status">66 hechizos</p>
<div class="rueda" tabindex="0" role="region" aria-label="Tabla"><table><thead><tr><th scope="col">Hechizo</th><th scope="col">Afinidad</th><th scope="col">Clase</th><th scope="col">Grado</th><th scope="col" class="n">Maná</th><th scope="col" class="n">Espera</th><th scope="col">Qué hace</th></tr></thead><tbody>{filas}</tbody></table></div>''')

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
<tr><th scope="row"><kbd>J</kbd></th><td>Menú de cultivo: nivel, estadísticas y árboles.</td></tr>
<tr><th scope="row"><kbd>N</kbd></th><td>Meditando, entrar en tu Mundo Interior. Dentro, volver.</td></tr>
<tr><th scope="row"><kbd>R</kbd></th><td>Impulso, hacia donde te mueves.</td></tr>
<tr><th scope="row"><kbd>H</kbd> <kbd>Y</kbd></th><td>Abrir o cerrar el ojo místico, y cambiar de ojo si tienes dos.</td></tr>
<tr><th scope="row"><kbd>B</kbd></th><td>Paso de sombra (desde el reino 3).</td></tr>
<tr><th scope="row"><kbd>U</kbd></th><td>Mapa del Viaje del Viento (desde el reino 2).</td></tr>
<tr><th scope="row"><kbd>K</kbd></th><td>Abrir el panel de conjuros, donde pones cada hechizo en su hueco y su tecla.</td></tr>
</tbody></table></div><p>Se cambian en Opciones, Controles, apartado «Crónicas del Despertar». Al principio cabe un hechizo por hueco; los nodos Memoria del árbol Espíritu dan hasta tres más.</p></section>
<section><h2>La tirada</h2><ol class="pasos">
<li><h3>Afinidad</h3><p>Fuego, Agua, Tierra o Viento, con la misma probabilidad.</p></li>
<li><h3>Segunda afinidad</h3><p>Una de cada cuatro personas tiene un eco de otra. Al descifrar la runa la aprendes: tres hechizos de grado I y hasta el 60 % de su árbol. Tierra y Viento nunca salen juntas.</p></li>
<li><h3>Talento</h3><p>Un número oculto entre 0,8 y 1,5. Los altos son más raros. Multiplica toda la experiencia que ganas.</p></li>
</ol></section>
<section><h2>Maná y estamina</h2><p>Empiezas con 100 de cada. El maná vacío tarda un minuto en llenarse y la estamina, 15 segundos. Meditando, las dos van cuatro veces más rápido.</p><p>Si mueres, reapareces con las dos a cero. Pierdes también el Poder sin gastar y la experiencia del nivel en curso. Nunca pierdes un nivel, ni nodos, ni hechizos.</p></section>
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
    ('Multiplicador de experiencia', 'Toda la experiencia del mod.', '1'),
    ('Multiplicador de Poder', 'El Poder con el que se compran nodos.', '1'),
    ('PvP mágico', 'Si los hechizos dañan a otros jugadores.', 'Sí'),
    ('Daño entre jugadores', 'Por cuánto se multiplica el daño mágico entre jugadores.', '0,6'),
    ('Reino mínimo para PvP', 'Por debajo, nadie da ni recibe daño mágico de jugadores.', '2'),
    ('Brechas al azar', 'Si se abren solas cerca de los jugadores.', 'Sí'),
    ('Minutos entre Brechas', 'La media, por jugador.', '25'),
    ('Maná máximo inicial', 'Con cuánto maná empieza cada jugador.', '100'),
    ('Estamina máxima inicial', 'Lo mismo para la estamina.', '100'),
    ('Segundos para llenar el maná', 'De vacío a lleno, sin meditar.', '60'),
    ('Segundos para llenar la estamina', 'De vacía a llena, sin meditar.', '15'),
    ('Regeneración al meditar', 'Cuántas veces más rápido se llenan las dos barras.', '× 4'),
    ('Segundos para descifrar la runa', 'Meditación que hace falta para descubrir la afinidad.', '30'),
    ('Hechizos por hueco', 'De 1 a 4. Con 4, cada hueco usa las teclas Z, X, C y V.', '1')])}</section>''')

# --- Hoja de ruta ---
fases = [
    ('Magia', 'Jugable', 'Despertar, meditación con cintas de energía y 66 hechizos con efectos propios.'),
    ('Progresión', 'Jugable', 'Cien niveles, siete reinos, estadísticas, 14 árboles, Mundo Interior, runas, arcanista y Ascensión.'),
    ('Combate y mundo', 'Jugable', 'Cuatro elementales, dos jefes, Brechas, grimorios, ojos, viajes y Velo Astral.'),
    ('Ajustar los números', 'Ahora', 'Daños, costes y ritmo de subida se afinarán jugando. Todo lo que ves en esta wiki puede cambiar.'),
    ('Probar en grupo', 'Pendiente', 'El PvP y las Brechas con varios jugadores aún no se han probado.'),
    ('Estructuras definitivas', 'Pendiente', 'Las torres y arenas actuales son provisionales. Vendrán otras hechas a mano, también en las aldeas.'),
    ('Compatibilidad', 'Pendiente', 'Ver las recetas en JEI y llevar los grimorios en huecos de Curios.'),
    ('Publicación', 'Pendiente', 'Primera descarga pública.'),
]
pagina('hoja-de-ruta', 'Hoja de ruta · Crónicas del Despertar', 'Qué está hecho y qué viene en Crónicas del Despertar, fase a fase.', f'''
<h1>Hoja de ruta</h1>
<p class="entrada">La primera versión jugable está lista desde el 23 de diciembre de 2026. Ahora toca jugarla y pulirla. No hay fechas.</p>
<section><h2>Por partes</h2><ol class="pasos">{''.join(f'<li><div><h3>{n}</h3><p class="estado">{s}</p></div><p>{d}</p></li>' for n, s, d in fases)}</ol></section>
<section><h2>Más afinidades</h2><p>Rayo, Naturaleza, Metal, Luz, Oscuridad y otras llegarán después, en actualizaciones, cada una con sus hechizos.</p></section>''')

# --- Tablas ---
def cuadro(cab, filas, nums=()):
    th = ''.join(f'<th scope="col"{" class=n" if i in nums else ""}>{c}</th>' for i, c in enumerate(cab))
    cuerpo = ''.join('<tr>' + ''.join((f'<th scope="row">{v}</th>' if i == 0 else f'<td data-t="{cab[i]}"{" class=n" if i in nums else ""}>{v}</td>') for i, v in enumerate(f)) + '</tr>' for f in filas)
    return f'<div class="rueda" tabindex="0" role="region" aria-label="Tabla"><table><thead><tr>{th}</tr></thead><tbody>{cuerpo}</tbody></table></div>'


pasos = lambda xs: '<ol class="pasos">' + ''.join(f'<li><h3>{n}</h3><div>{"".join(f"<p>{p}</p>" for p in ([d] if isinstance(d, str) else d))}</div></li>' for n, d in xs) + '</ol>'
xp = lambda n: 100 * n ** 1.8
miles = lambda x: f'{round(x):,}'.replace(',', '.')
reino = lambda n: TXT[f'{C}reino.{n}']

# --- Reinos ---
TOPES = [0, 10, 20, 35, 50, 65, 80, 100]
filas = [(f'{n} · {reino(n)}', 'EDCBAS'[n - 1] if n < 7 else 'S', TOPES[n], miles(sum(xp(k) for k in range(max(1, TOPES[n - 1]), TOPES[n]))), f'+{40 * (n - 1)}' if n > 1 else '0', f'+{2 * (n - 1)}' if n > 1 else '0', f'+{5 * (n - 1)} %' if n > 1 else '0', 50 + 25 * (n - 3) if n > 2 else 'no') for n in range(1, 8)]
RUP = {
    2: 'Medita con un núcleo de rango E o mejor. Tarda 8 segundos: si te levantas, falla.',
    3: 'Medita fuera del Mundo Interior con un núcleo D. Aparecen cinco elementales de rango D y tienes tres minutos para vencerlos.',
    4: 'Medita fuera del Mundo Interior con un núcleo C. Caen diez rayos en veinte segundos. Un círculo avisa casi un segundo antes: apártate, porque cada uno quita una quinta parte de tu vida.',
    5: 'Medita dentro del Velo Astral con un núcleo B. Tarda 8 segundos.',
    6: 'Vence al Coloso de la Fragua y a la Dama de la Marea, y medita con un Fragmento de Ascensión. Tarda 8 segundos.',
    7: 'Completa una Ascensión y medita con un núcleo S. Tarda 8 segundos.'}
stats = [(TXT[f'{C}stat.{i}'], TXT[f'{C}stat.{i}.desc']) for i in range(6)]
pagina('progresion', 'Reinos y niveles · Crónicas del Despertar', 'Niveles, siete reinos, rupturas, estadísticas, Poder y Ascensión en Crónicas del Despertar, con sus números.', f'''
<h1>Reinos</h1>
<p class="entrada">Hay cien niveles repartidos en siete reinos. Cada reino tiene un tope: al llegar, la experiencia se para hasta que rompes la barrera.</p>
<section><h2>Los siete</h2>{cuadro(['Reino', 'Rango', 'Tope de nivel', 'Experiencia', 'Maná', 'Vida', 'Daño mágico', 'Esencia'], filas, (2, 3, 4, 5, 6, 7))}
<p>La experiencia es la que hace falta para recorrer ese reino entero. Un nivel n pide 100 · n<sup>1,8</sup>: {miles(xp(1))} para pasar del 1 al 2, {miles(xp(10))} en el 10 y {miles(xp(50))} en el 50. Cada nivel da 3 puntos de estadística, 3 de maná y 1 de estamina. Cada reino, 5 puntos más.</p></section>
<section><h2>Romper la barrera</h2><p>En el tope de nivel, siéntate a meditar con lo que pide el siguiente reino en el inventario. El objeto se gasta al empezar.</p>{pasos([(f'{n} · {reino(n)}', d) for n, d in RUP.items()])}</section>
<section><h2>De dónde sale la experiencia</h2>{pasos([
    ('Matar', ['4 por cada punto de vida máxima de un monstruo, y 0,8 si es un animal.', 'Los elementales multiplican por 1,5 y por su rango (E = 1, S = 6). Los jefes, por 3.', 'Desde el reino 4, las criaturas sin afinidad dan solo el 10 %.']),
    ('Meditar', '3 más la mitad de tu nivel, cada segundo, por el multiplicador de meditación.'),
    ('Cerrar una Brecha', '150 por el cuadrado de su rango: 150 en una E, 5.400 en una S. La cobran todos los que estén a menos de 48 bloques.')])}</section>
<section><h2>Estadísticas</h2>{cuadro(['Estadística', 'Cada punto'], stats)}<p>Se reparten en el menú de cultivo (<kbd>J</kbd>). Un golpe crítico mágico hace un 60 % más de daño.</p></section>
<section><h2>Meditar mejor</h2><p>El multiplicador empieza en 1 y va de 0,5 a 3. El menú te enseña el desglose.</p>{cuadro(['Motivo', 'Suma', 'Cuándo'], [
    ('Entorno favorable', '+0,5', 'Terreno de tu afinidad, o su elemento cerca: lava, fuego o magma; lluvia o mucha agua; bajo tierra por debajo de Y 50; a cielo abierto por encima de Y 150. Con las dos cosas, +0,8.'),
    ('Entorno contrario', '−0,3', 'Terreno de la afinidad que vence a la tuya.'), ('Velo Astral', '+2', 'Tu cuerpo está en el Velo.'), ('Incienso', '+0,5', 'Durante 5 minutos.'),
    ('Altar de runas', '+0,25', 'A 4 bloques o menos.'), ('Cojín rúnico', '+0,25', 'En el inventario.'), ('Soledad', '+0,1', 'Sin monstruos a 16 bloques.'), ('Peligro', '−0,3', 'Con monstruos a 16 bloques.')], (1,))}</section>
<section><h2>Poder</h2><p>Es la moneda de los <a href="arboles.html">árboles</a>, y cada árbol tiene la suya. Meditando ganas cada segundo 1 en los de tus afinidades y 0,6 en los demás, por el multiplicador. Golpear a monstruos con hechizos da más al árbol de esa afinidad; repetir sobre el mismo enemigo da cada vez menos. Pegar cuerpo a cuerpo e impulsarte da Poder de Cuerpo.</p><p>Si mueres, pierdes el que no hayas gastado.</p></section>
<section><h2>Dominio</h2><p>Cada golpe con una afinidad sube su dominio 0,12, hasta 100. Cada punto suma un 0,3 % de daño a esa afinidad: un 30 % al máximo.</p></section>
<section><h2>Ascensión</h2><p>No sube de reino: abre más parte de los árboles. Se puede hacer dos veces.</p>{cuadro(['', 'Primera', 'Segunda'], [('Nivel', '40', '60'), ('Fragmentos de Ascensión', '2', '4'), ('Segunda afinidad', 'sube al 60 %, o al 100 % si ya la tenías', 'al 100 %'), ('Tercera afinidad', 'revelada, sin nodos', 'al 60 %')])}
{pasos([('Prepara el sitio', 'Un altar de runas con 8 bloques de amatista o más a su alrededor, en el suelo, a 3 bloques como mucho.'), ('Empieza', 'Con el maná al 95 % o más, haz clic en el altar con las manos vacías.'), ('Aguanta', 'Veinte segundos a menos de 4 bloques y medio, sin recibir daño. Si falla, pierdes el maná y la mitad de los fragmentos.')])}</section>''')

# --- Árboles ---
porid = {h['id']: h for h in HECHIZOS}


def arbol(a):
    # Dibujo: cada nodo es un cuadro con su número; la tabla de debajo los explica.
    ns = a['nodos']; num_ = {n['id']: i for i, n in enumerate(ns, 1)}
    x0, x1, y1 = min(n['x'] for n in ns), max(n['x'] for n in ns), max(n['y'] for n in ns)
    px = lambda n: (n['x'] - x0) * 3 + 1; py = lambda n: n['y'] * 3 + 1
    lin = ''
    for n in ns:
        for q in n['requiere']:
            m = next(k for k in ns if k['id'] == q)
            lin += f'M{px(m) + 1} {py(m) + 2}V{(py(m) + 2 + py(n)) / 2}H{px(n) + 1}V{py(n)}'
    caj = ''.join(f'<rect x="{px(n)}" y="{py(n)}" width="2" height="2"/><text x="{px(n) + 1}" y="{py(n) + 1.55}">{num_[n["id"]]}</text>' for n in ns)
    w, al = (x1 - x0) * 3 + 4, y1 * 3 + 4
    filas = []
    for n in ns:
        if 'hechizo' in n:
            h = porid[n['hechizo']]; da = f'<a href="{"fusiones" if h.get("fusion") else h["afinidad"]}.html#{h["id"]}">{e(h["nombre"])}</a>'
        else:
            da = e(n['da'])
        pide = [f'nivel {n["nivel"]}'] if n['nivel'] > 1 else []
        pide += [f'reino {n["reino"]}'] if n['reino'] > 1 else []
        pide += [f'{n["ascension"]}.ª Ascensión'] if n.get('ascension') else []
        pide += ['nodo ' + ' y '.join(str(num_[q]) for q in n['requiere'])] if n['requiere'] else []
        filas.append((f'{num_[n["id"]]}. {e(n["nombre"])}', da, n['coste'], ', '.join(pide) or 'nada'))
    c = a['afinidad'] or ''
    abre = f'<p>Se abre con {AFINIDADES[a["fusion"][0]][0]} y {AFINIDADES[a["fusion"][1]][0]}.</p>' if a['fusion'] else ''
    return (f'<section id="{a["id"]}" class="arbol"><h2>{e(a["nombre"])}</h2>{abre}<div class="ramas"><svg class="dibujo {c}" viewBox="0 0 {w} {al}" role="img" aria-label="Forma del árbol {e(a["nombre"])}: {len(ns)} nodos. La tabla dice de cuál depende cada uno."><path d="{lin}"/>{caj}</svg>'
            + cuadro(['Nodo', 'Qué da', 'Poder', 'Pide'], filas, (2,)) + '</div></section>')


indice = ''.join(f'<li><a href="#{a["id"]}">{e(a["nombre"])}</a></li>' for a in ARBOLES)
pagina('arboles', 'Árboles de habilidades · Crónicas del Despertar', f'Los {len(ARBOLES)} árboles de habilidades de Crónicas del Despertar con sus {sum(len(a["nodos"]) for a in ARBOLES)} nodos: qué dan, cuánto Poder cuestan y qué piden.', f'''
<h1>Árboles</h1>
<p class="entrada">{len(ARBOLES)} árboles y {sum(len(a["nodos"]) for a in ARBOLES)} nodos. Se compran con el Poder de cada árbol, meditando o dentro de tu Mundo Interior.</p>
<ul class="indice">{indice}</ul>
<section><h2>Cuánto puedes abrir</h2><p>Tu afinidad principal, el árbol entero. La segunda, hasta el 60 % de los nodos; el 100 % tras una Ascensión. Los árboles de fusión se abren al tener las dos afinidades. El de Ojos, al tener uno.</p></section>
{''.join(arbol(a) for a in ARBOLES)}''')

# --- Fusiones ---
pagina('fusiones', 'Fusiones · Crónicas del Despertar', 'Los 10 hechizos de fusión de Crónicas del Despertar: Vapor, Lava, Llama abrasadora, Madera y Hielo.', f'''
<h1>Fusiones</h1>
<p class="entrada">Con dos afinidades abres su árbol conjunto. Cada uno tiene dos hechizos, y otro nodo con un 12 % más de daño mágico.</p>
<section><h2>Quién las consigue</h2><p>Quien despierta con una segunda afinidad, quien estudia un <a href="objetos.html#grimorios">grimorio</a> y quien hace una <a href="progresion.html">Ascensión</a>. Tierra y Viento no tienen fusión.</p><p>Desde el reino 3 gastan además esencia, que solo se recupera meditando: 1,5 por segundo y por el multiplicador.</p></section>
{''.join(f'<section id="{f}"><h2>{n}</h2><p>{AFINIDADES[a][0]} y {AFINIDADES[b][0]}.</p>' + ''.join(ficha(h) for h in sorted(HECHIZOS, key=lambda h: h['grado']) if h.get('fusion') == f) + '</section>' for f, (n, a, b) in FUSIONES.items())}''')

# --- Criaturas ---
ent = lambda i: TXT[f'entity.{C}{i}']
base = {'fuego': (22, 4, 'Dispara a distancia y prende. El agua y la lluvia la dañan.'), 'agua': (22, 4, 'Dispara a distancia y empuja. En el agua y bajo la lluvia se cura.'), 'tierra': (34, 6, 'Lenta y con armadura 8. Golpea el suelo y te frena.'), 'viento': (16, 4, 'La más rápida. Te lanza por los aires y no sufre caídas.')}
suelta = {'fuego': 'polvo de blaze', 'agua': 'cristales de prismarina', 'tierra': 'bolas de arcilla', 'viento': 'cargas de viento o plumas'}
DONDE = {'fuego': 'Desiertos, sabanas, badlands y el Nether', 'agua': 'Océanos, ríos, playas y pantanos', 'tierra': 'Montañas, colinas y cuevas frondosas o de espeleotemas', 'viento': 'Llanuras, praderas, cerezales, colinas azotadas por el viento y el End'}
rng = [(f'{l}', f'×{num(round(1 + .55 * i, 2))}', f'×{num(round(1 + .35 * i, 2))}', f'desde {miles(1500 * i)} bloques' if i else 'desde el origen') for i, l in enumerate('EDCBAS')]
pagina('criaturas', 'Criaturas y Brechas · Crónicas del Despertar', 'Elementales, jefes y Brechas de Crónicas del Despertar: vida, daño, rangos, botín y debilidades.', f'''
<h1>Criaturas</h1>
<p class="entrada">Cuatro elementales, dos jefes y unas grietas que los sueltan por oleadas.</p>
<section><h2>Quién vence a quién</h2><p>Agua vence a Fuego, Fuego a Viento, Viento a Tierra y Tierra a Agua. Con ventaja haces un 50 % más de daño; en contra, un 30 % menos; contra tu misma afinidad, un 40 % menos.</p></section>
<section><h2>Elementales</h2>{cuadro(['Criatura', 'Afinidad', 'Vida', 'Daño', 'Cómo pelea', 'Dónde'], [(ent('elemental_' + a), f'<span class="{a}"><i class="marca"></i></span>{AFINIDADES[a][0]}', *base[a], DONDE[a]) for a in AFINIDADES], (2, 3))}<p>Salen de noche o en la oscuridad, como el resto de monstruos. En el Velo Astral, siempre.</p></section>
<section><h2>Rangos</h2><p>Cuanto más lejos del centro del mundo, más fuertes. Uno de cada ocho sale con un rango más, y en el Velo son B como mínimo.</p>{cuadro(['Rango', 'Vida', 'Daño', 'Distancia'], rng, (1, 2))}<p>Al matarlos tú, más de la mitad (55 %) suelta un núcleo de su rango. También amatista y materiales de su elemento.</p></section>
<section><h2>{ent('coloso_brasa')}</h2><p>Fuego. 320 de vida, 14 de daño y armadura 10. De cerca golpea el suelo: la onda no te da si saltas a tiempo. De lejos escupe 3 bolas de fuego, y a ratos hace llover 8 brasas donde estás; un círculo avisa un segundo antes. No le afecta el fuego.</p></section>
<section><h2>{ent('dama_marea')}</h2><p>Agua. 260 de vida, 9 de daño y armadura 4. Dispara 5 esferas en abanico, llama 6 géiseres bajo tus pies y empuja con una onda si te acercas. En el agua o bajo la lluvia se cura 2 por segundo.</p></section>
<section><h2>A media vida</h2><p>Los dos rugen, se mueven un 30 % más deprisa, atacan cada 2,5 segundos en vez de cada 4 y lanzan más proyectiles.</p></section>
<section><h2>Qué sueltan los jefes</h2>{pasos([('Siempre', '1 o 2 núcleos A, 1 o 2 Fragmentos de Ascensión, amatista, 2 a 5 diamantes y un grimorio. Los grimorios no se repiten hasta que te han salido los cuatro.'), ('Raro', 'La Piedra del Renacer: 2 % por jefe. Desde el intento 20 sube un 4 % cada vez, y en el 40 es segura.')])}</section>
<section><h2>Brechas</h2><p>Se abre una cerca de ti cada 25 minutos de media, a 28 bloques, con el rango de tu reino, uno más o uno menos. También puedes abrirlas con una llave.</p>{cuadro(['Rango', 'Oleadas', 'Jefe final', 'Experiencia'], [(l, 2 + (i + 1) // 2, 'sí' if i >= 2 else 'no', miles(150 * (i + 1) ** 2)) for i, l in enumerate('EDCBAS')], (1, 3))}
<p>Hay cinco minutos para cerrarla. Si no, se rompe y sus monstruos se quedan. Solo avanza con alguien a menos de 40 bloques. Al cerrarla suelta 2 núcleos de su rango y de 1 a 3 amatistas talladas. Desde el rango D, un 4 % de las veces te abre un ojo místico.</p></section>''')

# --- Objetos ---
VAN = {'amethyst_shard': 'fragmento de amatista', 'book': 'libro', 'deepslate_tiles': 'losas de pizarra profunda', 'lapis_block': 'bloque de lapislázuli', 'honeycomb': 'panal', 'charcoal': 'carbón vegetal', '#minecraft:small_flowers': 'flor pequeña', 'leather': 'cuero', '#minecraft:wool': 'lana', 'emerald': 'esmeralda', 'lapis_lazuli': 'lapislázuli',
    'gold_ingot': 'lingote de oro', 'blaze_powder': 'polvo de blaze', 'feather': 'pluma', 'snowball': 'bola de nieve', 'turtle_scute': 'escama de tortuga', 'glowstone_dust': 'polvo de piedra luminosa', 'iron_ingot': 'lingote de hierro'}


def nombre(i):
    p = i.split(':')[1]
    if i.startswith('cronicas'):
        return OBJ['nombres'].get(p) or OBJ['bloques'][p]
    return VAN.get(i) or VAN[p]


def receta(i):
    r_ = OBJ['recetas'][i]; cuenta = {}
    for f in r_['pattern']:
        for c in f:
            if c != ' ':
                cuenta[c] = cuenta.get(c, 0) + 1
    letra = {c: chr(65 + k) for k, c in enumerate(cuenta)}
    alto, ancho = len(r_['pattern']), max(map(len, r_['pattern']))
    q = ''.join(f'<rect x="{x}" y="{y}" width="1" height="1"/>' + (f'<text x="{x + .5}" y="{y + .74}">{letra[r_["pattern"][y][x]]}</text>' if y < alto and x < len(r_['pattern'][y]) and r_['pattern'][y][x] != ' ' else '') for y in range(3) for x in range(3))
    lista = ', '.join(f'<b>{letra[c]}</b> {nombre(r_["key"][c])}' + (f' ×{n}' if n > 1 else '') for c, n in cuenta.items())
    da = r_['result']['count']
    return f'<figure class="receta"><svg viewBox="-.05 -.05 3.1 3.1" role="img" aria-label="Receta en la mesa de trabajo">{q}</svg><figcaption>{lista}.{f" Salen {da}." if da > 1 else ""}</figcaption></figure>'


def cosa(i, texto):
    return f'<article class="hechizo" id="{i}">{receta(i)}<div><h3>{nombre(C[:-1] + ":" + i)}</h3><p>{texto}</p></div></article>'


trato = lambda q: f'{q["count"]} {nombre(q["id"])}'
desc = lambda i: OBJ['nombres'][i + '.desc'].split(' Se graba')[0]
pagina('objetos', 'Objetos y runas · Crónicas del Despertar', 'Recetas, altar de runas, ocho piedras rúnicas, encantamientos, grimorios y tratos del arcanista en Crónicas del Despertar.', f'''
<h1>Objetos</h1>
<p class="entrada">Casi todo empieza con amatista. Las letras de cada receta dicen qué va en cada casilla de la mesa de trabajo.</p>
<section><h2>Para fabricar</h2>
{cosa('amatista_tallada', 'La base de runas, cristales y llaves.')}
{cosa('altar_runas', 'Inscribe runas, las graba en tu equipo y sirve para la Ascensión. A 4 bloques, mejora la meditación.')}
{cosa('cristal_mana', 'Guarda hasta 200 de maná. Se carga solo mientras meditas con él en el inventario. Úsalo para recuperar lo que lleve.')}
{cosa('incienso', 'Al usarlo, 5 minutos de +0,5 al multiplicador de meditación.')}
{cosa('cojin_runico', 'Con él en el inventario, +0,25 al multiplicador de meditación.')}
{cosa('llave_brecha', 'Úsala sobre un bloque: abre ahí una Brecha del rango de tu reino.')}</section>
<section><h2>Núcleos</h2><p>Los sueltan elementales, Brechas y jefes, en rangos E, D, C, B, A y S. Se gastan al romper la barrera de un reino. Ocho de un rango y una amatista tallada dan uno del siguiente:</p>{receta('nucleo_d')}</section>
<section><h2>Runas</h2>{pasos([('Inscribir', 'Amatista tallada en la mano principal, catalizador en la otra, y clic en el altar. Cuesta 40 de maná.'), ('Grabar', 'Runa en la mano principal, arma o armadura en la otra, y clic en el altar. Cada pieza admite una y no se puede quitar.')])}
{cuadro(['Runa', 'Catalizador', 'Efecto'], [(OBJ['runas'][r_], nombre(v['catalizador']), desc('runa_' + r_)) for r_, v in sorted(OBJ['inscripciones'].items())])}</section>
<section id="grimorios"><h2>Grimorios</h2><p>Uno por afinidad. Salen de los jefes y, el 35 % de las veces, del cofre de una arena. Llévalo en la mano secundaria mientras meditas.</p>{pasos([('Si no tienes la afinidad', 'La aprendes entera: árbol al 100 % y tres hechizos de grado I. La primera pide 300 segundos de meditación, la segunda 600 y la tercera 1.200, divididos por el multiplicador.'), ('Si ya la tienes', '120 segundos y un 10 % más de daño con ella para siempre.')])}</section>
<section><h2>Encantamientos</h2><p>Salen en la mesa de encantamientos normal.</p>{cuadro(['Encantamiento', 'Va en', 'Máximo', 'Efecto'], [('Conducto de maná', 'casco', 'III', '5 % menos de coste de maná por nivel.'), ('Eco de hechizo', 'mano principal', 'II', '12 % por nivel de que un hechizo de ataque se repita solo.'), ('Absorción vital', 'peto', 'II', 'Te cura el 5 % del daño mágico que haces, por nivel.')])}</section>
<section><h2>Raros</h2>{pasos([('Fragmento de Ascensión', 'Lo sueltan los jefes. Para romper al reino 6 y para la Ascensión.'), ('Piedra del Renacer', 'Tira otra vez tu despertar: afinidad, eco, talento y ojos. Conservas nivel, reino y estadísticas, y pierdes los nodos de afinidad y fusión. No se puede deshacer.')])}</section>
<section id="arcanista"><h2>Arcanista</h2><p>Es un aldeano. Vive en las torres del mago, o consigue el oficio cualquier aldeano sin trabajo junto a una mesa de encantamientos. En cada nivel ofrece dos de estos tratos.</p>{cuadro(['Nivel', 'Pide', 'Da'], [(n, trato(x['wants']), trato(x['gives'])) for n in '12345' for x in OBJ['tratos'][n]])}</section>''')

# --- Mundo ---
pagina('mundo', 'Mundo · Crónicas del Despertar', 'Mundo Interior, Velo Astral, terreno favorable, torres del mago y arenas elementales de Crónicas del Despertar.', f'''
<h1>Mundo</h1>
<p class="entrada">Dos dimensiones nuevas, dos construcciones que buscar y un motivo para fijarte en qué bioma pisas.</p>
<section><h2>Terreno</h2><p>En tu terreno haces un 25 % más de daño y los hechizos cuestan un 15 % menos. En el de la afinidad que te vence, al revés. Una línea bajo las barras te lo dice.</p>{cuadro(['Afinidad', 'Le favorecen'], [(AFINIDADES[a][0], DONDE[a]) for a in AFINIDADES])}</section>
<section><h2>Mundo Interior</h2>{pasos([('Entrar', 'Meditando y con la runa descifrada, pulsa <kbd>N</kbd>. Otra vez <kbd>N</kbd> y vuelves.'), ('Qué hay', 'Una isla solo tuya, con el suelo de tus afinidades. Crece y gana un pilar con cada reino. Dentro puedes volar.'), ('Para qué', 'Sigues meditando mientras te mueves: ganas lo mismo y puedes comprar nodos.'), ('El riesgo', 'Tu cuerpo se queda fuera, a la vista. Si algo lo golpea, vuelves de golpe y recibes ese daño.')])}</section>
<section><h2>Velo Astral</h2><p>Se abre desde el menú de cultivo a partir del reino 4 y cuesta 150 de maná. Volver es gratis y te deja donde estabas. Son islas flotantes: mira dónde pisas.</p><p>Meditar allí suma 2 al multiplicador. A cambio, los elementales salen a cualquier hora y son de rango B o más. Es el único sitio donde se rompe la barrera del reino 5.</p></section>
<section><h2>Torre del mago</h2><p>Una torre de tres plantas con tejado morado. Abajo vive un arcanista; arriba hay un altar de runas y un cofre con amatista, incienso, núcleos E y a veces un cristal o una runa. El muro cambia en desiertos y zonas frías.</p></section>
<section><h2>Arena elemental</h2><p>Un círculo de columnas con el color de una afinidad y tres elementales que lo guardan: uno de rango C y dos D. El cofre lleva núcleos D y C, diamantes, runas y, el 35 % de las veces, un grimorio.</p></section>
<section><h2>Dónde buscarlas</h2><p>En llanuras, bosques, taigas, sabanas, desiertos, badlands, praderas, cerezales y nieve. Hay una torre cada 24 chunks de media y una arena cada 34. Son construcciones provisionales.</p></section>''')

# --- Ojos y movimiento ---
ojo = lambda k: TXT[f'{C}ojo.{k}']
pagina('ojos-y-movimiento', 'Ojos y movimiento · Crónicas del Despertar', 'Impulso, saltos en el aire, paso de sombra, Viaje del Viento y los seis ojos místicos de Crónicas del Despertar.', f'''
<h1>Ojos y movimiento</h1>
<p class="entrada">Moverse gasta estamina. Ver más de la cuenta gasta maná.</p>
<section><h2>Movimiento</h2>{pasos([
    ('Impulso', ['<kbd>R</kbd>. 22 de estamina. Sales hacia donde te mueves y durante un instante no recibes daño.', 'Empiezas con una carga, que vuelve en 2 segundos. El árbol Cuerpo da otra.']),
    ('Salto en el aire', 'Salta otra vez en el aire. 14 de estamina. Los dos saltos se compran en el árbol Cuerpo.'),
    ('Paso de sombra', '<kbd>B</kbd>, desde el reino 3. 25 de maná. Apunta a un sitio oscuro (luz 7 o menos) a 28 bloques como mucho y apareces ahí.')])}</section>
<section><h2>Viaje del Viento</h2><p>Desde el reino 2. Pulsa <kbd>U</kbd>, marca un punto en el mapa y viajas a saltos de unos 32 bloques. El mapa enseña lo que tienes cargado, y la rueda del ratón cambia la escala.</p>{cuadro(['', 'Cuánto'], [('Maná', '0,12 por bloque, más 0,4 por cada bloque que subas'), ('Estamina', '0,05 por bloque'), ('Distancia máxima', '400 bloques más 250 por reino'), ('Con el nodo Viajero', 'un 25 % menos')])}<p>Si no te llega, la ruta se vuelve roja donde te quedarías. Recibir daño lo corta. No puedes viajar en los 10 segundos siguientes a un combate.</p></section>
<section><h2>Los ojos</h2><p>Al descifrar tu runa hay un 5 % de tener uno, y un 0,1 % de tener la Mirada Velada. También puede abrirlos una Brecha. Duermen hasta el reino 3, salvo la Mirada Velada. Se abren y cierran con <kbd>H</kbd>.</p>{cuadro(['Ojo', 'Maná por segundo', 'Qué hace'], [
    (ojo('ambar'), 3, 'Ves a los seres vivos a través de las paredes hasta 40 bloques, y de noche. Esquivas uno de cada cuatro golpes.'),
    (ojo('espejo'), 4, 'Copias durante 60 segundos los hechizos que veas lanzar a menos de 24 bloques, también a los elementales que disparan.'),
    (ojo('abisal'), 5, 'Atrae y frena a los enemigos a 9 bloques. Haces un 15 % más de daño mágico.'),
    (ojo('niebla'), 5, 'Te vuelve invisible, y los enemigos cercanos te pierden de vista a ratos.'),
    (ojo('eclipse'), 5, 'Debilita a los enemigos cercanos y marchita a los que estén a 8 bloques. Haces un 25 % más de daño mágico.'),
    (ojo('velada'), 0, 'El mundo se oscurece y solo brilla lo que tiene maná, incluso tras las paredes. Nace abierta.')], (1,))}<p>Usarlos baja su gasto hasta un 60 %, tras 100 minutos abiertos. El árbol Ojos lo baja más.</p></section>''')

# --- Guía ---
pagina('guia', 'Guía · Crónicas del Despertar', 'Índice de la guía de Crónicas del Despertar.', f'''
<h1>Guía</h1>
<p class="entrada">Lo que no cabe en la barra de abajo.</p>
<section><ol class="pasos">{''.join(f'<li><h2><a href="{r_}.html">{n}</a></h2><p>{d}</p></li>' for r_, n, d in MAS)}</ol></section>''')

(AQUI / 'recursos/icono.svg').write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-3 -1 11 11" shape-rendering="crispEdges"><path fill="#ff8b36" d="M-3-1h11v11h-11z"/><path fill="#220d02" d="'
    + ''.join(f'M{x} {y}h1v1h-1z' for y, f in enumerate(RUNAS['fuego'].split(',')) for x, c in enumerate(f) if c == '#') + '"/></svg>', encoding='utf-8')
print('Páginas generadas:', len(NAV) + len(MAS))
