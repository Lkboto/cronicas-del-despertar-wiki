"""Datos del mod, piezas de HTML y montaje de las páginas."""
import hashlib, json, math, pathlib, re, unicodedata
from html import escape as e, unescape

RAIZ = pathlib.Path(__file__).resolve().parent.parent
lee = lambda n: json.loads((RAIZ / f'datos/{n}.json').read_text(encoding='utf-8'))
HECHIZOS, ARBOLES, OBJ, TXT = lee('hechizos'), lee('arboles'), lee('objetos'), lee('textos')
HID = {h['id']: h for h in HECHIZOS}
C = 'cronicas_despertar.'
ACTUALIZADO = '30 de diciembre de 2026'

AF = {'fuego': 'Fuego', 'agua': 'Agua', 'tierra': 'Tierra', 'viento': 'Viento', 'rayo': 'Rayo', 'metal': 'Metal', 'naturaleza': 'Naturaleza', 'luz': 'Luz', 'oscuridad': 'Oscuridad', 'espacio': 'Espacio'}
VENCE = {'agua': ['fuego'], 'fuego': ['viento', 'naturaleza'], 'viento': ['tierra'], 'tierra': ['rayo'], 'rayo': ['agua', 'metal'], 'metal': ['naturaleza'], 'naturaleza': ['tierra'], 'luz': ['oscuridad'], 'oscuridad': ['luz', 'espacio'], 'espacio': ['metal']}
VENCIDA = {a: [b for b in VENCE if a in VENCE[b]] for a in AF}
FUSIONES = {a['id']: (a['nombre'], *a['fusion']) for a in ARBOLES if a['fusion']}
CLASES = {'movilidad': 'Movilidad', 'ataque': 'Ataque', 'defensa': 'Defensa', 'curacion': 'Curación', 'invocacion': 'Invocación'}
ROMANO = {1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V', 6: 'VI'}
RANGOS = 'EDCBAS'
TOPES = [0, 10, 20, 35, 50, 65, 80, 100]
REINO = {n: TXT[f'{C}reino.{n}'] for n in range(1, 8)}
RUNAS = {
    'fuego': '....#,...#.,..#..,.#...,#....,.#...,..#..,...#.,....#',
    'agua': '#....,##...,#.#..,#..#.,#....,#....,#....,#....,#....',
    'tierra': '..#..,.#.#.,#...#,#...#,.#.#.,..#..,.#.#.,#...#,#...#',
    'viento': '#....,##...,#.#..,#..#.,##...,#.#..,#..#.,#....,#....',
    'rayo': '#....,.#...,..#..,...#.,..#..,.#...,..#..,...#.,....#',
    'metal': '..#..,.###.,#.#.#,..#..,..#..,..#..,..#..,..#..,..#..',
    'naturaleza': '##...,#.#..,#..#.,#.#..,##...,#.#..,#..#.,#.#..,##...',
    'luz': '#...#,##.##,##.##,#.#.#,#.#.#,#.#.#,##.##,##.##,#...#',
    'oscuridad': '..#..,..#..,#.#..,.##..,..##.,..#.#,..#..,..#..,..#..',
    'espacio': '#...#,##.##,#.#.#,#...#,#...#,#...#,#...#,#...#,#...#',
}

# --- Fórmulas del mod (Progreso.xpPara, Elemental.prepararRango…) ---
xp = lambda n: 100 * n ** 1.8
xp_reino = lambda r: sum(xp(k) for k in range(max(1, TOPES[r - 1]), TOPES[r]))
xp_meditar = lambda n: 3 + n * .5


def num(x, d=2):
    s = f'{round(x, d):,.{d}f}'.rstrip('0').rstrip('.') if d else f'{round(x):,}'
    return s.replace(',', '#').replace('.', ',').replace('#', '.')


def dura(s):
    """Segundos en palabras cortas."""
    if s < 90:
        return f'{num(s, 0)} s'
    if s < 5400:
        return f'{num(s / 60, 0)} min'
    return f'{num(s / 3600, 1)} h'


def llano(t):
    return ''.join(c for c in unicodedata.normalize('NFD', t) if not unicodedata.combining(c)).lower()


ancla = lambda t: re.sub(r'[^a-z0-9]+', '-', llano(re.sub('<[^>]+>', '', unescape(t)))).strip('-')
texto = lambda h: re.sub(r'\s+', ' ', unescape(re.sub(r'<svg.*?</svg>|<script.*?</script>', '', h, flags=re.S).replace('>', '> '))).strip()
texto = (lambda f: lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', f(h))).strip())(texto)


# --- Piezas ---
def runa(a):
    celdas = ''.join(f'<path d="M{x} {y}h1v1h-1z"/>' for y, f in enumerate(RUNAS[a].split(',')) for x, c in enumerate(f) if c == '#')
    return f'<svg class="runa" viewBox="0 0 5 9" aria-hidden="true">{celdas}</svg>'


# Ninguna tecla viene puesta: cada jugador elige las suyas. Aquí se nombra la acción, igual que en el juego.
ACCION = {'meditar': 'Meditar', 'conjuro_1': 'Conjuro 1', 'conjuro_2': 'Conjuro 2', 'conjuro_3': 'Conjuro 3', 'conjuro_4': 'Conjuro 4', 'panel': 'Panel de conjuros', 'sellos': 'Trazar sellos', 'habilidad': 'Usar habilidad', 'taller': 'Taller de conjuros',
    'cultivo': 'Menú de cultivo', 'interior': 'Mundo Interior', 'saberes': 'Saberes y encargos', 'impulso': 'Impulso', 'movimiento': 'Movimiento', 'ojo': 'Activar el ojo', 'cambiar_ojo': 'Cambiar de ojo', 'salto': 'Saltar', '1-9': '1 a 9'}
GASTA = {**{f'conjuro_{n}': 'mana' for n in range(1, 5)}, 'sellos': 'mana', 'ojo': 'mana', 'impulso': 'est', 'salto': 'est', 'movimiento': 'dos'}


def tecla(*ks):
    """La acción, como sale en el juego. El color dice qué gasta: maná, estamina, las dos o nada."""
    return ' '.join(f'<kbd class="{GASTA.get(k, "")}">{ACCION[k]}</kbd>' for k in ks)


def icono(i, clase='icono'):
    return f'<img class="{clase}" src="recursos/objetos/{i}.png" width="32" height="32" alt="">'


def sec(titulo, cuerpo, id=None):
    return f'<section id="{id or ancla(titulo)}"><h2>{titulo}</h2>{cuerpo}</section>'


foto = lambda n, alt, pie='': f'<figure class="foto"><img src="recursos/fotos/{n}.jpg" alt="{e(alt)}" loading="lazy"><figcaption>{pie or e(alt)}</figcaption></figure>'
P = lambda *ps: ''.join(f'<p>{p}</p>' for p in ps)
lista = lambda xs: '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
orden = lambda xs: '<ol class="pasos">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ol>'
def_ = lambda xs: '<dl class="defs">' + ''.join(f'<div{f" id={chr(34)}{ancla(n)}{chr(34)}"}><dt>{n}</dt><dd>{d}</dd></div>' for n, d in xs) + '</dl>'
ficha = lambda xs: '<dl class="ficha">' + ''.join(f'<div><dt>{n}</dt><dd>{d}</dd></div>' for n, d in xs) + '</dl>'
af = lambda a, enlace=True: f'<a class="af {a}" href="{a}.html">{AF[a]}</a>' if enlace else f'<span class="af {a}">{AF[a]}</span>'
hech = lambda i: f'<a href="{pag_hechizo(HID[i])}#{i}">{e(HID[i]["nombre"])}</a>'
afs = lambda l: ' y '.join(af(a) for a in l)
pag_hechizo = lambda h: f'fusion-{h["fusion"]}.html' if h.get('fusion') else h['afinidad'] + '.html'
pag_arbol = lambda a: f'fusion-{a["id"]}.html#arbol' if a['fusion'] else f'arboles.html#{a["id"]}'


def cuadro(cab, filas, nums=(), ids=None):
    th = ''.join(f'<th scope="col"{" class=n" if i in nums else ""}>{c}</th>' for i, c in enumerate(cab))
    cuerpo = ''
    for k, f in enumerate(filas):
        cuerpo += f'<tr{f" id={chr(34)}{ids[k]}{chr(34)}" if ids else ""}>' + ''.join(
            f'<th scope="row">{v}</th>' if i == 0 else f'<td data-t="{e(texto(cab[i]))}"{" class=n" if i in nums else ""}>{v}</td>' for i, v in enumerate(f)) + '</tr>'
    return f'<div class="rueda" tabindex="0" role="region" aria-label="Tabla: {e(texto(cab[0]))}"><table><thead><tr>{th}</tr></thead><tbody>{cuerpo}</tbody></table></div>'


# --- Páginas ---
GRUPOS = [
    ('Empezar', ['primeros-pasos', 'controles', 'camino', 'mensajes']),
    ('Mecánicas', ['meditar', 'lanzar', 'combate', 'recursos', 'reinos', 'poder', 'afinidades', 'rueda-del-destino', 'ascension', 'mundo-interior', 'moverse', 'ojos', 'artefactos', 'habilidades', 'taller', 'corrupcion', 'encargos']),
    ('Hechizos', ['hechizos', 'fuego', 'agua', 'tierra', 'viento', 'rayo', 'metal', 'naturaleza', 'luz', 'oscuridad', 'espacio', 'fusiones', 'arboles']),
    ('Mundo y objetos', ['criaturas', 'moradores', 'jefes', 'brechas', 'estructuras', 'lugares', 'objetos', 'runas', 'arcanista']),
    ('Del mod', ['ajustes', 'hoja-de-ruta']),
]
HIJAS = {}  # página → las que cuelgan de ella: solo salen en el índice estando dentro
PAGINAS = {}
EXTRA = []  # entradas sueltas del buscador: (título, dirección, tipo, texto)


def pagina(ruta, nombre, desc, cuerpo, titulo=None, entrada='', clase='', subs=None):
    """subs: qué enseña el índice debajo de la página abierta; si no se dice, sus apartados."""
    PAGINAS[ruta] = dict(ruta=ruta, nombre=nombre, desc=desc, cuerpo=cuerpo, titulo=titulo or nombre, entrada=entrada, clase=clase, subs=subs)


def _indice(actual):
    s = ''
    for g, rs in GRUPOS:
        s += f'<h2>{g}</h2><ul>'
        for r in rs:
            p = PAGINAS[r]
            cl = f' class="{r}"' if r in AF else ''
            fam = [r, *HIJAS.get(r, [])]
            if len(fam) > 1 and actual in fam:
                dentro = ''.join(f'<li><a href="{h}.html"{chr(32) + "aria-current=" + chr(34) + "page" + chr(34) if h == actual else ""}>{e(PAGINAS[h]["nombre"])}</a></li>' for h in fam[1:])
                s += f'<li><a{cl} href="{r}.html"{chr(32) + "aria-current=" + chr(34) + "page" + chr(34) if r == actual else ""}>{e(p["nombre"])}</a><ul>{dentro}</ul></li>'
            elif r == actual:
                subs = p['subs'] or [(texto(t), i) for i, t in re.findall(r'<section id="([^"]+)"[^>]*><h2>(.*?)</h2>', p['cuerpo'])]
                dentro = ''.join(f'<li><a href="#{i}">{e(t)}</a></li>' for t, i in subs)
                s += f'<li><a{cl} href="{r}.html" aria-current="page">{e(p["nombre"])}</a>' + (f'<ul>{dentro}</ul>' if dentro else '') + '</li>'
            else:
                s += f'<li><a{cl} href="{r}.html">{e(p["nombre"])}</a></li>'
        s += '</ul>'
    return s


# La versión cambia con el contenido: así el navegador no usa una copia vieja.
ver = lambda f: hashlib.md5((RAIZ / 'recursos' / f).read_bytes()).hexdigest()[:8]


def montar():
    orden_ = [x for _, rs in GRUPOS for r in rs for x in (r, *HIJAS.get(r, []))]
    busca = []
    for r in orden_:
        p = PAGINAS[r]
        if r != 'index':
            busca.append((p['nombre'], f'{r}.html', 'Página', p['desc']))
            for i_, t, c in re.findall(r'<section id="([^"]+)"[^>]*><h2>(.*?)</h2>(.*?)(?=<section|$)', p['cuerpo'], re.S):
                busca.append((texto(t), f'{r}.html#{i_}', p['nombre'], texto(c)[:260]))
    busca = [x for x in EXTRA] + busca
    vistos, limpio = set(), []
    for x in busca:
        if (x[0], x[1]) not in vistos:
            vistos.add((x[0], x[1])); limpio.append(x)
    (RAIZ / 'recursos/indice.js').write_text('window.INDICE=' + json.dumps(limpio, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
    for r in ['index'] + orden_:
        p = PAGINAS[r]
        i = orden_.index(r) if r in orden_ else -1
        sigue = ''
        if r != 'index':
            a, b = (orden_[i - 1] if i else None), (orden_[i + 1] if i + 1 < len(orden_) else None)
            sigue = '<nav class="sigue" aria-label="Página anterior y siguiente">' + (f'<a href="{a}.html"><span>Anterior</span>{e(PAGINAS[a]["nombre"])}</a>' if a else '<span></span>') + (f'<a href="{b}.html"><span>Siguiente</span>{e(PAGINAS[b]["nombre"])}</a>' if b else '') + '</nav>'
        cab = '' if r == 'index' else f'<header class="titulo">{runa(r) if r in AF else ""}<div><h1>{p["titulo"]}</h1>' + (f'<p class="entrada">{p["entrada"]}</p>' if p['entrada'] else '') + '</div></header>'
        tit = p['titulo'] if r == 'index' else f'{texto(p["titulo"])} · Crónicas del Despertar'
        (RAIZ / f'{r}.html').write_text(f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(tit)}</title>
<meta name="description" content="{e(p["desc"])}">
<link rel="icon" href="recursos/icono.svg" type="image/svg+xml">
<link rel="stylesheet" href="recursos/estilo.css?v={ver("estilo.css")}">
<script>document.documentElement.classList.add("js")</script>
<script src="recursos/indice.js?v={ver("indice.js")}" defer></script>
<script src="recursos/wiki.js?v={ver("wiki.js")}" defer></script>
</head>
<body class="{p["clase"]}">
<a class="saltar" href="#contenido">Ir al contenido</a>
<div class="lado">
<div class="marca"><a href="index.html"{' aria-current="page"' if r == "index" else ""}>Crónicas del Despertar</a><button type="button" class="abre" aria-expanded="false" aria-controls="indice">Índice</button></div>
<form class="busca" role="search"><label for="q">Buscar en la wiki</label><input id="q" type="search" placeholder="géiser, incienso, ojo…" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="hallados" aria-autocomplete="list"><kbd aria-hidden="true">/</kbd><ul id="hallados" role="listbox" aria-label="Resultados" hidden></ul></form>
<nav id="indice" aria-label="Índice de la wiki">{_indice(r)}</nav>
</div>
<main id="contenido">
{cab}{p["cuerpo"]}
{sigue}
<footer><p>Datos del mod a {ACTUALIZADO}. Proyecto de aficionado: no es un producto oficial de Minecraft, ni está aprobado por Mojang o Microsoft, ni asociado con ellos.</p></footer>
</main>
</body>
</html>
''', encoding='utf-8')
    # Direcciones de la wiki anterior
    for vieja, nueva in {'guia': 'index', 'progresion': 'reinos', 'mundo': 'lugares', 'ojos-y-movimiento': 'moverse'}.items():
        (RAIZ / f'{vieja}.html').write_text(f'<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>Página movida</title><meta http-equiv="refresh" content="0;url={nueva}.html"><link rel="canonical" href="{nueva}.html"><p>Esta página está ahora en <a href="{nueva}.html">{nueva}</a>.</p></html>\n', encoding='utf-8')
    return len(orden_) + 1, len(limpio)
