"""Buscador, páginas de afinidad, fusiones y árboles."""
from .base import *

EFECTO = {'regeneration': 'Regeneración', 'resistance': 'Resistencia', 'slowness': 'Lentitud', 'absorption': 'Absorción', 'blindness': 'Ceguera', 'invisibility': 'Invisibilidad', 'speed': 'Velocidad', 'strength': 'Fuerza', 'fire_resistance': 'Resistencia al fuego', 'weakness': 'Debilidad',
    'inamovible': 'Sin retroceso', 'inmovil': 'Inmóvil', 'manto_igneo': 'Manto ígneo', 'water_breathing': 'Respiración acuática', 'barrera_viento': 'Barrera de viento', 'poison': 'Veneno', 'wither': 'Wither'}
SIN_NIVEL = ('water_breathing', 'inamovible', 'inmovil', 'manto_igneo', 'barrera_viento', 'invisibility', 'blindness', 'fire_resistance')
NODO = {}
for a_ in ARBOLES:
    for n_ in a_['nodos']:
        if n_.get('hechizo'):
            NODO[n_['hechizo']] = (a_, n_)


def estado(x):
    k = x['efecto'].split(':')[1]
    s = EFECTO[k] + ('' if k in SIN_NIVEL else ' ' + ROMANO[x['nivel']])
    return f'{s} {num(x["segundos"], 1)} s' + (f' (absorbe {x["nivel"] * 4})' if k == 'absorption' else '')


estados = lambda xs: ', '.join(estado(x) for x in xs)
arde = lambda s: f'{num(s)} s, 1 de vida por segundo'
PULSOS = lambda f: int((round(f['segundos'] * 20) - 1) // f['cada_ticks'])


def detalle(f, h):
    """Todo lo que dice el JSON de un efecto, en filas (nombre, valor)."""
    t, s = f['tipo'], []
    sube = lambda: [('Levanta', 'sí')] if f.get('elevar') else []
    if t == 'proyectil':
        s += [('Cura', num(f['cura']))] if f.get('cura') else [('Daño', num(f['dano']))]
        s += [('Vuelo', '3 s o hasta chocar' + (', y va cayendo' if f.get('gravedad') else ', en línea recta')), ('Velocidad', f'{num(f["velocidad"] * 20, 0)} bloques por segundo')]
        s += [('Alcanza', f'hasta {f["atraviesa"] + 1} enemigos en línea')] if f.get('atraviesa') else []
    elif t == 'abanico':
        s += [('Daño', f'{num(f["dano"])} cada uno'), ('Proyectiles', f'{f["cantidad"]} en un abanico de {num(f["angulo"])}°'), ('Vuelo', '2,5 s o hasta chocar'), ('Velocidad', f'{num(f["velocidad"] * 20, 0)} bloques por segundo'), ('Alcanza', f'cada uno, hasta {f.get("atraviesa", 0) + 1} enemigos')]
        s += [('Congela', f'Lentitud IV {num(f["segundos_hielo"])} s')] if f.get('segundos_hielo') else []
    elif t == 'rayo':
        s += [('Daño', num(f['dano']))] if f.get('dano') else []
        s += [('Cura', num(f['cura']))] if f.get('cura') else []
        s += [('Alcance', f'{h["alcance"]} bloques')]
        s += [('Quita', 'todos los efectos negativos')] if f.get('quitar_negativos') else []
        s += [('Atrae', 'al objetivo hacia ti')] if f.get('atraer') else []
    elif t == 'cono':
        s += [('Daño', num(f['dano']))] if f.get('dano') else [('Daño', 'ninguno')]
        s += [('Zona', f'cono de {num(f["alcance"])} bloques y {num(f["angulo"])}°')]
    elif t == 'explosion':
        s += [('Daño', num(f['dano'])), ('Radio', f'{num(f["radio"])} bloques'), ('Alcance', f'{h["alcance"]} bloques')] + sube()
    elif t == 'onda':
        s += [('Daño', num(f['dano']) if f.get('dano') else 'ninguno'), ('Radio', f'{num(f["radio"])} bloques a tu alrededor')]
    elif t == 'fila':
        s += [('Daño', f'{num(f["dano"])}, una vez por enemigo'), ('Zona', f'{f["largo"]} bloques en línea por el suelo, {num(f["radio"] * 2)} de ancho')] + sube()
    elif t == 'meteoros':
        s += [('Daño', f'{num(f["dano"])} cada impacto'), ('Impactos', f'{f["cantidad"]} en {num((f["cantidad"] - 1) * f["cada_ticks"] / 20 + .6, 1)} s, en sitios al azar'), ('Zona', f'radio de {num(f["radio"])} bloques; cada impacto, {num(f["radio_impacto"])}'), ('Alcance', f'{h["alcance"]} bloques')] + sube()
    elif t == 'zona':
        n, cada = PULSOS(f), num(f['cada_ticks'] / 20)
        s += [('Zona', f'muro de {num(f["ancho"])} de ancho y {num(f["alto"])} de alto' if f.get('forma') == 'muro' else f'radio de {num(f["radio"])} bloques' + (', contigo en el centro' if f.get('en_lanzador') else '')), ('Dura', f'{num(f["segundos"])} s')]
        s += [('Daño', f'{num(f["dano_por_pulso"])} cada {cada} s: {num(n * f["dano_por_pulso"])} si aguanta dentro hasta el final')] if f.get('dano_por_pulso') else []
        al = f.get('aliados', {})
        s += [('Cura', f'{num(al["cura"])} cada {cada} s: {num(n * al["cura"])} en total')] if al.get('cura') else []
        s += [('Da a los aliados', estados([{**x} for x in al['efectos']]) + ', y se renueva mientras estés dentro')] if al.get('efectos') else []
        s += [] if f.get('en_lanzador') else [('Alcance', f'{h["alcance"]} bloques')]
        s += [('Atrae', 'hacia el centro')] if f.get('atraer') else []
        s += sube()
    elif t == 'bloques':
        s += [('Tamaño', f'{f["ancho"]} de ancho por {f["alto"]} de alto' if f['forma'] == 'muro' else f'cúpula de {f["radio"]} bloques de radio, contigo dentro'), ('Dura', f'{num(f["segundos"])} s')] + ([('Alcance', f'{h["alcance"]} bloques')] if f['forma'] == 'muro' else [])
    elif t == 'propio':
        s += [('Cura', num(f['curar']))] if f.get('curar') else []
        s += [('Estamina', f'+{num(f["estamina"])}')] if f.get('estamina') else []
        s += [('Quita', ' y '.join(EFECTO[x.split(':')[1]] for x in f['quitar']))] if f.get('quitar') else []
        s += [('Alcanza', f'a ti y a los aliados a {num(f["radio_aliados"])} bloques')] if f.get('radio_aliados') else []
    elif t == 'impulso':
        s += [('Sin daño por caída', f'{num(f["segundos_sin_caida"])} s')] + ([('En el agua', f'Gracia del delfín {num(f["segundos_delfin"])} s')] if f.get('segundos_delfin') else [])
    elif t == 'vuelo':
        s += [('Mientras vuelas', f'{num(f["coste_por_segundo"])} de maná por segundo'), ('Velocidad', {.03: '60 % de la del modo creativo', .06: '120 % de la del modo creativo'}.get(f.get('velocidad'), 'la del modo creativo')), ('Sin maná', '5 s de caída lenta')]
    if f.get('segundos_fuego'):
        s.append(('Arde', arde(f['segundos_fuego'])))
    if f.get('empuje') and t != 'multiple':
        s.append(('Empuja', 'flojo' if f['empuje'] < .7 else 'fuerte' if f['empuje'] >= 1.3 else 'medio'))
    if f.get('apaga_fuego') or f.get('apagar_fuego'):
        s.append(('Apaga el fuego', 'el tuyo' if t == 'propio' else 'el tuyo y el del rival' if t == 'cono' else 'el del rival'))
    for k, n in (('efectos', 'Deja al rival' if t in ('onda', 'cono') else 'Da a todos' if f.get('radio_aliados') else 'Te da'), ('efectos_enemigos', 'Deja al rival'), ('efectos_lanzador', 'Te da')):
        if f.get(k) and t != 'multiple':
            s.append((n, estados(f[k])))
    return s


NOTAS = {
    'brasa_vital': 'La Regeneración va poco a poco: lánzala antes de que te haga falta.',
    'aliento_llamas': 'Da a todo lo que haya en el cono a la vez. Rinde contra grupos pegados a ti.',
    'estallido_brasas': 'No rompe bloques, pero <a href="lanzar.html#terreno">prende fuego</a> donde cae.', 'saeta_ignea': 'El ataque más barato de Fuego. Va recta, sin caída.',
    'muro_llamas': 'Se levanta de través a donde miras y empuja hacia delante a quien lo cruza. Los proyectiles lo atraviesan.',
    'manto_igneo': 'Solo prende a quien te pega con la mano o con un arma, no a quien dispara. También te deja pisar lava 10 segundos.',
    'onda_calor': 'No hace daño: sirve para quitarte a los que te rodean.', 'llama_hogar': 'La hoguera se queda donde la pones. Si te vas del mundo deja de curar.',
    'cauterizar': 'Quita solo Veneno y Wither. El resto de efectos se queda.', 'propulsion_ignea': 'Conserva la mitad de la velocidad que llevas, así que encadenándola avanzas por el aire.',
    'lluvia_ascuas': 'Los impactos caen al azar dentro del círculo: mejor contra grupos que contra uno solo.', 'alas_fenix': 'Es el único vuelo de grado II. Lánzalo otra vez para apagarlo.',
    'lanza_solar': 'Las tres salen en menos de medio segundo. Contra un solo enemigo solo cuenta la primera, por la <a href="combate.html#varios-golpes-seguidos">protección entre golpes</a>.',
    'ocaso_carmesi': 'Los 40 tardan 6 segundos en caer y cubren un círculo de 24 bloques de lado a lado.',
    'esfera_agua': 'Contra Fuego hace la mitad más de daño, pero apaga lo que otro haya prendido.', 'geiser': 'El radio es de bloque y medio: apunta al enemigo, no al suelo de al lado.', 'latigo_agua': 'Si no hay nadie a 8 bloques, falla y pagas igual.',
    'ola_marea': 'No hace daño. Aparta y te apaga.', 'burbuja_protectora': 'Son 4 corazones dorados y 10 segundos respirando bajo el agua.', 'velo_niebla': 'La nube te sigue. Solo eres invisible los 3 primeros segundos.',
    'purificar': 'Vale también para tu mascota domada. Es el único hechizo de grado I que quita cualquier efecto negativo.', 'lluvia_curativa': 'Alcanza a todos los jugadores que estén dentro.', 'agua_sanadora': 'Solo te cura a ti. Para otros, Purificar o Lluvia curativa.',
    'chorro_presion': 'Fuera del agua empuja más que Propulsión ígnea. Dentro, los 8 segundos de nado se renuevan cada vez.', 'prision_agua': 'Los sujeta en el centro. Buena antes de un hechizo de zona.', 'marea_vital': 'Cura a cualquier jugador cercano, no solo a tu grupo.',
    'colmillo_marea': 'Cada esfera sale hacia donde miras en ese momento. Contra un solo enemigo solo cuenta la primera, por la <a href="combate.html#varios-golpes-seguidos">protección entre golpes</a>.', 'diluvio_primordial': 'Medio segundo después de empezar, suelta también una onda de 20 de daño desde donde estás.',
    'lanza_piedra': 'Es la que más pega de grado I. Cae: apunta por encima si está lejos.', 'puas_tierra': 'El radio es de bloque y medio: apunta al enemigo, no al suelo.', 'temblor': 'Sale de ti, no hace falta apuntar.',
    'muro_tierra': 'Solo ocupa aire y plantas. Se rompe como la tierra y no suelta bloques.', 'cupula_roca': 'Quien esté a menos de 3 bloques se queda encerrado contigo.', 'piel_piedra': 'Con Lentitud I te moverás un 15 % más despacio.',
    'abrazo_tierra': 'Sobre tierra o piedra natural cura 8 y la Regeneración dura 12 segundos. Los adoquines y las tablas no cuentan.', 'reposo_mineral': 'La cura instantánea más grande de grado I. Los 2 segundos quieto son lo que pagas.', 'santuario_piedra': 'La Resistencia desaparece 3 segundos después de salir.',
    'roca_flotante': 'La más barata de mantener. Sirve para construir más que para huir.', 'coraza_monte': 'Dura 12 segundos y tarda 35 en volver.', 'estalagmitas': 'Se para si el terreno cambia más de 6 bloques de altura.', 'lluvia_rocas': 'Levanta un poco a quien le da.', 'despertar_titan': 'Quien esté a menos de 8 bloques recibe las tres ondas, si no lo han empujado fuera.',
    'cuchilla_viento': 'La más rápida de grado I. Ponlos en fila.', 'rafaga': 'Empuja mucho más de lo que daña. Buena al borde de un barranco.', 'torbellino': 'Junta a los enemigos en un punto. Lánzalo antes que otro hechizo de zona.', 'repulsion': 'El empujón más fuerte de grado I, en todas direcciones.',
    'barrera_viento': 'Devuelve flechas, bolas de fuego y proyectiles mágicos. No para golpes ni zonas. Si te metes en el agua, la aparta a tu alrededor.', 'velo_viento': 'La armadura y lo que llevas en la mano se siguen viendo, como con cualquier invisibilidad.', 'aliento_fresco': 'Los 30 de estamina dan para otro impulso.', 'soplo_restaurador': 'No te cura a ti. Hay que acertar a otro jugador o a tu mascota.',
    'brisa_reparadora': 'La Regeneración de Minecraft no crece con tus estadísticas.', 'vuelo_viento': 'Vuela como en creativo: doble espacio para despegar, agacharte para bajar. Al correr en el aire te tumbas como con los élitros.', 'danza_cuchillas': 'De cerca pueden darle varias al mismo, pero solo cuenta una.', 'ojo_calma': 'Te sigue mientras te mueves. También aparta el agua.', 'ciclon': 'Los 6 segundos cuentan enteros si no salen del centro.', 'cielo_cortado': 'Cinco abanicos en un segundo. Puedes girar entre uno y otro.',
    'velo_vapor': 'Te sigue y te oculta los 8 segundos enteros.', 'caldera': 'El golpe instantáneo más fuerte antes de las definitivas.', 'rio_lava': 'No deja lava en el suelo.', 'erupcion': 'Primero la columna y luego las bombas, que caen al azar.', 'tornado_fuego': 'Se queda donde lo pones.', 'aliento_dragon': 'Más del doble de largo que Aliento de llamas.',
    'raices_atadura': 'No pueden andar ni saltar, pero sí disparar.', 'savia_vieja': 'La cura más grande del mod.', 'esquirlas_hielo': 'Cada una congela a dos enemigos como mucho.', 'invierno_subito': 'Alcanza todo a tu alrededor. Lentitud V casi no deja moverse.'}
CIRCULO = {'mano': 'en la mano', 'pies': 'a tus pies', 'ambos': 'en la mano y a tus pies', 'objetivo': 'donde apuntas'}


def plano(h):
    """Visto desde arriba. La escala cambia para que quepa entero: un cuadro son 1, 2 o 4 bloques."""
    f = h['efecto']
    if f['tipo'] == 'multiple':
        f = max(f['efectos'], key=lambda q: q.get('radio', 0))
    t = f['tipo']
    propio = t in ('onda', 'propio', 'vuelo') or f.get('forma') == 'cupula' or f.get('en_lanzador')
    lejos = t in ('explosion', 'zona', 'meteoros', 'bloques') and not propio
    if t == 'propio' and not f.get('radio_aliados') or t in ('vuelo', 'impulso'):
        return ''
    r = f.get('radio_aliados') or f.get('radio') or 0
    r = f['ancho'] / 2 if f.get('forma') == 'muro' else r
    largo = {'cono': f.get('alcance', 0), 'fila': f.get('largo', 0), 'rayo': h['alcance']}.get(t, 0)
    B = 11
    esc = next(k for k in (1, 2, 4) if (r * 2 + 1) / k <= B + .01 and (largo + 1) / k <= B)
    jx, jy = 5, 5 if propio else 10
    cx, cy = 5, 5 if propio else 4 if r / esc <= 4 else 5
    D = lambda x, y: math.hypot(x - cx, y - cy) * esc
    todo = [(x, y) for x in range(B) for y in range(B)]
    zona, via = set(), set()
    if t in ('proyectil', 'abanico'):
        n, ang = (f['cantidad'], f['angulo']) if t == 'abanico' else (1, 0)
        lin = ''.join(f'M{jx + .5} {jy}L{jx + .5 + 9.6 * math.sin(g):.2f} {jy + .0 - 9.6 * math.cos(g):.2f}' for g in (math.radians((i - (n - 1) / 2) * ang / max(1, n - 1)) for i in range(n)))
    else:
        lin = ''
    if t == 'rayo':
        via = {(5, y) for y in range(10 - largo, 10)}
    elif t == 'cono':
        zona = {(x, y) for x, y in todo if y < jy and math.hypot(x - jx, y - jy) * esc <= largo + .3 and abs(math.degrees(math.atan2(x - jx, jy - y))) <= f['angulo'] / 2 + 4}
    elif t == 'fila':
        zona = {(x, y) for x in range(B) for y in range(10) if abs(x - 5) * esc <= f['radio'] and (10 - y) * esc <= largo + esc}
    elif f.get('forma') == 'muro':
        a = int(f['ancho']); zona = {(x, 4) for x in range(5 - a // 2, 6 + a // 2)}
    elif f.get('forma') == 'cupula':
        zona = {(x, y) for x, y in todo if r - .5 <= D(x, y) < r + .5}
    elif r:
        zona = {(x, y) for x, y in todo if D(x, y) <= r + .15}
    zona.discard((jx, jy))
    malla = ''.join(f'M{x} 0V{B}M0 {x}H{B}' for x in range(B + 1))
    bl = lambda cs, k: f'<path class="{k}" d="' + ''.join(f'M{x} {y}h1v1h-1z' for x, y in sorted(cs)) + '"/>' if cs else ''
    pie = f'Un cuadro, {esc} bloque{"s" if esc > 1 else ""}.' if zona or via else 'Sigue recto.'
    if lejos:
        pie += f' Se coloca a {h["alcance"]} bloques como mucho.'
    return (f'<figure><svg class="plano" viewBox="-.05 -.05 {B + .1} {B + .1}" role="img" aria-label="Zona del hechizo vista desde arriba. {pie}"><path class="c" d="{malla}"/>{bl(via, "v")}{bl(zona, "z")}'
            + (f'<path class="l" d="{lin}"/>' if lin else '') + f'<path class="j" d="M{jx + .16} {jy + .16}h.68v.68h-.68z"/></svg><figcaption>{pie}</figcaption></figure>')


def conseguir(h):
    if h['id'] in NODO:
        a, n = NODO[h['id']]
        r = f' y el reino {n["reino"]}'
        return f'Nodo {e(n["nombre"])} del <a href="arboles.html#{a["id"]}">árbol {"de" if a["afinidad"] or a["fusion"] else ""} {e(a["nombre"])}</a>: {num(n["coste"])} de Poder, nivel {n["nivel"]}{r}'
    if h['clase'] == 'movilidad':
        return f'Siempre, al ganar la afinidad {AF[h["afinidad"]]}'
    return 'Al azar al ganar la afinidad: un 44 % si es la principal, un 22 % si es otra'


def ficha_h(h):
    f = h['efecto']
    datos = [('Maná', num(h['coste_mana'])), ('Enfriamiento', num(h['enfriamiento'], 1) + ' s')]
    if h.get('coste_esencia'):
        datos.append(('Esencia', num(h['coste_esencia'])))
    if f['tipo'] == 'multiple':
        partes, vistos = [], []
        for x in f['efectos']:
            if x in vistos:
                continue
            vistos.append(x)
            partes.append((f['efectos'].count(x), detalle(x, h)))
        if len({json.dumps([d for d in p], ensure_ascii=False) for _, p in partes}) == 1:
            k, d = partes[0]
            filas = [('Se repite', f'{k} veces, cada {num(f["cada_ticks"] / 20)} s')] + d
        elif h['id'] == 'despertar_titan':
            filas = [('Daño', '24 cada onda'), ('Ondas', 'tres, de 8, 14 y 20 bloques a tu alrededor, cada 0,6 s'), ('Empuja', 'cada una más que la anterior')] + partes[-1][1]
        else:
            filas = []
            for i, (_, d) in enumerate(partes, 1):
                filas += [(f'{n} ({"primero" if i == 1 else "después"})', v) for n, v in d]
    else:
        filas = detalle(f, h)
    filas += [('Círculo', CIRCULO[h['circulo']]), ('Cómo se consigue', conseguir(h))]
    pl = plano(h)
    return (f'<article class="hechizo{"" if pl else " sinplano"}" id="{h["id"]}"><header><h3>{e(h["nombre"])}</h3><p class="tipo">{CLASES[h["clase"]]}, grado {ROMANO[h["grado"]]}</p></header>'
            f'<div><p class="fuerte">{e(h["desc"])}</p>{ficha(datos)}{def_plana(filas)}<p class="uso">{NOTAS[h["id"]]}</p></div>{pl}</article>')


def_plana = lambda xs: '<dl class="defs corta">' + ''.join(f'<div><dt>{n}</dt><dd>{d}</dd></div>' for n, d in xs) + '</dl>'
LEER = '<p>El daño y la cura son la base, en puntos de vida (2 son un corazón); <a href="combate.html">Daño y defensa</a> explica cuánto crecen. En los planos, el cuadro hueco eres tú mirando hacia arriba.</p>'
INTRO = {
    'fuego': ('Casi todo lo que toca se queda ardiendo.', 'No tiene curas de grupo potentes ni forma de sujetar a nadie. Flojea contra Agua y contra lo que es inmune al fuego.'),
    'agua': ('Mueve a los enemigos: los atrae, los lanza al aire o los aparta. Es la que más cura de más formas.', 'Pega menos que Fuego y Tierra en grado I. Flojea contra Tierra.'),
    'tierra': ('Aguanta. Levanta muros y cúpulas que se deshacen solos y golpea lento y fuerte.', 'Casi todo es lento o de corto alcance. Flojea contra Viento.'),
    'viento': ('Aparta, desvía proyectiles y desaparece. Tiene el único vuelo libre de grado I.', 'Hace poco daño hasta el grado II. Flojea contra Fuego.')}
DON = {'fuego': 'inmune a las llamas', 'agua': 'nadas un 60 % más rápido', 'tierra': 'corres y saltas más sobre suelo natural', 'viento': 'corres y saltas más'}
for a in AF:
    suyos = sorted((h for h in HECHIZOS if h['afinidad'] == a and not h.get('fusion')), key=lambda h: (h['grado'], h['nombre']))
    porclase = [(cn, [h for h in suyos if h['clase'] == c]) for c, cn in CLASES.items()]
    resumen = cuadro(['Hechizo', 'Clase', 'Grado', 'Maná', 'Espera', 'Qué hace'], [(f'<a href="#{h["id"]}">{e(h["nombre"])}</a>', CLASES[h['clase']], ROMANO[h['grado']], num(h['coste_mana']), num(h['enfriamiento'], 1) + ' s', e(h['desc'])) for _, hs in porclase for h in hs], (3, 4))
    fus = [f'<a href="fusiones.html#{f}">{n}</a> (con {AF[y if x == a else x]})' for f, (n, x, y) in FUSIONES.items() if a in (x, y)]
    pagina(a, AF[a], f'Los 14 hechizos de {AF[a]}, con daño, zona, duración, coste, enfriamiento y cómo conseguir cada uno.',
           f'{ficha([("Vence a", af(VENCE[a])), ("Pierde contra", af(VENCIDA[a])), ("Siempre activo", DON[a]), ("Fusiones", ", ".join(fus)), ("Árbol", f"<a href={chr(34)}arboles.html#{a}{chr(34)}>11 nodos</a>")])}<p>{INTRO[a][1]}</p>'
           + sec('De un vistazo', resumen) + ''.join(sec(cn, (LEER if i == 0 else '') + ''.join(ficha_h(h) for h in hs), ancla(cn)) for i, (cn, hs) in enumerate(porclase)),
           entrada=INTRO[a][0], clase=a, subs=[('De un vistazo', 'de-un-vistazo')] + [(h['nombre'], h['id']) for _, hs in porclase for h in hs])
for h in HECHIZOS:
    EXTRA.append((h['nombre'], f'{pag_hechizo(h)}#{h["id"]}', f'Hechizo de {FUSIONES[h["fusion"]][0] if h.get("fusion") else AF[h["afinidad"]]}', h['desc']))

# --- Buscador ---
nec = {c: i for i, c in enumerate(CLASES)}
filas, atr = [], []
for h in sorted(HECHIZOS, key=lambda h: (bool(h.get('fusion')), list(AF).index(h['afinidad']), h['grado'], nec[h['clase']], h['nombre'])):
    quien = f'<a href="fusiones.html#{h["fusion"]}">{FUSIONES[h["fusion"]][0]}</a>' if h.get('fusion') else af(h['afinidad'])
    filas.append((f'<a href="{pag_hechizo(h)}#{h["id"]}">{e(h["nombre"])}</a>', quien, CLASES[h['clase']], ROMANO[h['grado']], num(h['coste_mana']), num(h['enfriamiento'], 1) + ' s', e(h['desc'])))
    atr.append((h['afinidad'] if not h.get('fusion') else 'fusion', h['clase'], h['grado'], h['coste_mana'], h['enfriamiento']))
tabla = cuadro(['Hechizo', 'De', 'Clase', 'Grado', '<button type="button" class="ord" data-ord="mana">Maná</button>', '<button type="button" class="ord" data-ord="espera">Espera</button>', 'Qué hace'], filas, (4, 5))
it = iter(atr)
cab_, cue_ = tabla.split('<tbody>')
cue_ = re.sub('<tr>', lambda m: (lambda x: f'<tr data-de="{x[0]}" data-clase="{x[1]}" data-grado="{x[2]}" data-mana="{x[3]}" data-espera="{x[4]}">')(next(it)), cue_)
bot = lambda g, v, n: f'<button type="button" data-grupo="{g}" data-valor="{v}" aria-pressed="false">{n}</button>'
pagina('hechizos', 'Los 66 hechizos', 'Tabla de los 66 hechizos con filtros por afinidad, clase y grado, y orden por maná o enfriamiento.', f'''
<div class="filtros solojs"><div><label for="buscar">Contiene</label><input id="buscar" type="search" placeholder="cura, muro, 8 s…" autocomplete="off"></div>
<fieldset><legend>De</legend>{''.join(bot('de', a, n) for a, n in AF.items())}{bot('de', 'fusion', 'Fusión')}</fieldset>
<fieldset><legend>Clase</legend>{''.join(bot('clase', c, n) for c, n in CLASES.items())}</fieldset>
<fieldset><legend>Grado</legend>{''.join(bot('grado', g, ROMANO[g]) for g in (1, 2, 3, 6))}</fieldset></div>
<p id="cuenta" role="status">66 hechizos</p>
<div class="hechizos">{cab_}<tbody>{cue_}</div>''', entrada='Diez de grado I y cuatro superiores por afinidad, más diez de fusión. Pulsa «Maná» o «Espera» para ordenar.')

# --- Fusiones ---
pagina('fusiones', 'Fusiones', 'Las cinco fusiones y sus diez hechizos: qué afinidades piden, cuánto cuestan y qué hacen.', f'''
{sec('Cómo se abren', P('Necesitas las dos afinidades, aunque una esté al 60 %. Entonces aparece su pestaña en el menú de cultivo, con tres nodos: un hechizo de grado II (80 de Poder, nivel 12), Armonía con un 12 % más de todo el daño mágico (120, nivel 16) y uno de grado III (260, nivel 24).', 'Desde el reino 3 gastan además <a href="recursos.html#esencia">esencia</a>: 10 los de grado II y 20 los de grado III. El daño de una fusión crece con las estadísticas y los nodos de una sola de sus afinidades: la que pone en su ficha.', 'La segunda afinidad se consigue al despertar, con un <a href="runas.html#grimorios">grimorio</a> o con una <a href="ascension.html">Ascensión</a>.') + LEER)}
{''.join(sec(n, f'<p>{af(a)} y {af(b)}.</p>' + ''.join(ficha_h(h).replace('<dl class="defs corta">', f'<dl class="defs corta"><div><dt>Crece con</dt><dd>{AF[h["afinidad"]]}</dd></div>', 1) for h in sorted(HECHIZOS, key=lambda h: h['grado']) if h.get('fusion') == f), f) for f, (n, a, b) in FUSIONES.items())}''',
    entrada='Dos afinidades abren un árbol nuevo con hechizos que no salen de ninguna de las dos por separado.')


# --- Árboles ---
def arbol(a):
    ns = a['nodos']; N = {n['id']: i for i, n in enumerate(ns, 1)}
    x0, x1, y1 = min(n['x'] for n in ns), max(n['x'] for n in ns), max(n['y'] for n in ns)
    px = lambda n: (n['x'] - x0) * 3 + 1; py = lambda n: n['y'] * 3 + 1
    lin = ''
    for n in ns:
        for q in n['requiere']:
            m = next(k for k in ns if k['id'] == q)
            lin += f'M{px(m) + 1} {py(m) + 2}V{(py(m) + 2 + py(n)) / 2}H{px(n) + 1}V{py(n)}'
    caj = ''.join(f'<rect class="{"h" if n.get("hechizo") else ""}" x="{px(n)}" y="{py(n)}" width="2" height="2"/><text class="{"h" if n.get("hechizo") else ""}" x="{px(n) + 1}" y="{py(n) + 1.55}">{N[n["id"]]}</text>' for n in ns)
    filas = []
    for n in ns:
        da = hech(n['hechizo']) if n.get('hechizo') else e(n['da'].replace('+1 cargas', '+1 carga').replace('+1 saltos', '+1 salto').replace('+1 hechizos', '+1 hechizo'))
        pide = (['nodo\u00a0' + ' y '.join(str(N[q]) for q in n['requiere'])] if n['requiere'] else []) + ([f'Ascensión {ROMANO[n["ascension"]]}'] if n.get('ascension') else [])
        filas.append((f'{N[n["id"]]}. {e(n["nombre"])}', da, num(n['coste']), n['nivel'], n['reino'], ', '.join(pide) or 'nada'))
    abre = {'ojos': 'Se abre al tener un ojo místico y llegar al reino 3.'}.get(a['id'], f'Se abre con {af(a["fusion"][0])} y {af(a["fusion"][1])}.' if a['fusion'] else f'Se abre con la afinidad {af(a["afinidad"])}.' if a['afinidad'] else 'Abierto desde el principio.')
    return sec(e(a['nombre']), f'<p>{abre} Entero cuesta {num(sum(n["coste"] for n in ns))} de Poder.</p><div class="ramas"><svg class="dibujo {a["afinidad"] or ""}" viewBox="0 0 {(x1 - x0) * 3 + 4} {y1 * 3 + 4}" role="img" aria-label="Forma del árbol: {len(ns)} nodos. La tabla dice de cuál depende cada uno."><path d="{lin}"/>{caj}</svg>'
               + cuadro(['Nodo', 'Qué da', 'Poder', 'Nivel', 'Reino', 'Antes'], filas, (2, 3, 4)) + '</div>', a['id'])


DUDAS = {'Más daño': 'Foco e Intensidad en tu afinidad, y Calma en Espíritu', 'Subir más deprisa': 'Respirar, Hondura y Vacío en Meditación', 'Aguantar más': 'Fibra, Piel dura y Hueso de hierro en Cuerpo', 'Lanzar más veces': 'Canal y Ahorro en Meridianos, Fluidez en tu afinidad y Memoria en Espíritu, que además da más hechizos por hueco', 'Moverte mejor': 'Segundo impulso y Salto en el aire en Cuerpo'}
nn = sum(len(a['nodos']) for a in ARBOLES)
pagina('arboles', 'Árboles de habilidades', f'Los {len(ARBOLES)} árboles con sus {nn} nodos: qué da cada uno, cuánto Poder cuesta y qué pide.', f'''
{sec('Qué comprar primero', cuadro(['Si quieres', 'Empieza por'], list(DUDAS.items())) + P('Se compran con el <a href="poder.html">Poder</a> de cada árbol, meditando o en el Mundo Interior. No se pueden devolver. En los dibujos, los cuadros claros dan un hechizo.'))}
{''.join(arbol(a) for a in ARBOLES)}''', entrada=f'{len(ARBOLES)} árboles y {nn} nodos. Los de afinidad tienen todos la misma forma; cambian los hechizos.')
for a in ARBOLES:
    if a['afinidad'] in (None, 'fuego') and not a['fusion']:
        for n in a['nodos']:
            if not n.get('hechizo'):
                EXTRA.append((n['nombre'], f'arboles.html#{a["id"]}', 'Nodo' + ('' if a['afinidad'] else f' de {a["nombre"]}'), n['da'].replace(' de Fuego', '')))
