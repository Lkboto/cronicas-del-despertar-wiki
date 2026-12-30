"""Portada, primeros pasos, controles, camino por reinos y mensajes del juego."""
from .base import *

# acción: (qué hace, gasta, desde cuándo sale, página, detalle)
TECLAS = {
    '1-9': ('Eligen de qué hueco de la barra salen los hechizos.', 'Nada', 'Siempre', 'lanzar', ['Son las teclas de siempre de Minecraft, y también vale la rueda del ratón. Una raya de color encima del hueco avisa de que tiene hechizos.']),
    'conjuro_1': ('Lanza el hechizo que el hueco elegido tiene en su primera casilla.', 'El maná del hechizo', 'Al descifrar tu runa', 'lanzar', [
        'Es la única de conjuro que necesitas al principio: tus cinco primeros hechizos quedan en los huecos 1 a 5, todos en esta tecla. Eliges el hueco y la pulsas.',
        'No importa qué objeto lleves en ese hueco: el hechizo va con el hueco, no con el objeto.']),
    'conjuro_2': ('Segunda casilla de hechizo del mismo hueco.', 'El maná del hechizo', 'Con el nodo Memoria, o al aprender un hechizo de grado II', 'lanzar', [
        'Al principio cada hueco admite un solo hechizo. El nodo Memoria del árbol Espíritu añade el segundo; Memoria honda, el tercero, y Memoria perfecta, el cuarto.',
        'Así puedes juntar varios en el hueco de tu arma y lanzarlos sin cambiar de objeto.', 'Con Shift o Ctrl pulsado, cada tecla lanza otro hechizo distinto, de grado II en adelante.']),
    'conjuro_3': ('Tercera casilla del mismo hueco.', 'El maná del hechizo', 'Con Memoria honda, o al aprender un hechizo de grado II', 'lanzar', ['Funciona igual que la de Conjuro 2.']),
    'conjuro_4': ('Cuarta casilla del mismo hueco.', 'El maná del hechizo', 'Con Memoria perfecta, o al aprender un hechizo de grado II', 'lanzar', ['Con las cuatro teclas y los nueve huecos tienes sitio para 36 hechizos, y otros tantos con Shift y con Ctrl.']),
    'panel': ('Cambia qué hechizo va en cada hueco y tecla.', 'Nada', 'Al descifrar tu runa', 'lanzar', [
        'A la izquierda, tus hechizos; a la derecha, los 9 huecos por las 4 teclas. Clic en un hechizo y clic en una casilla para ponerlo.',
        'Clic derecho vacía la casilla. Sin nada elegido, un clic en una casilla ocupada coge ese hechizo para moverlo.', 'Un clic en el nombre de la tecla, al lado de su fila, la cambia por otra.', 'Con un hechizo de grado II sale el botón «Página», que cambia entre las teclas solas, con Shift y con Ctrl, y «Darle unos sellos», que le pone una serie de teclas al hechizo elegido.']),
    'sellos': ('Mantenla y pulsa dos, tres o cuatro teclas de conjuro: sale el hechizo que tenga esa serie.', 'El maná del hechizo', 'Al aprender un hechizo de grado II', 'lanzar', ['El hechizo sale sin importar qué hueco tengas elegido.']),
    'taller': ('Compone un hechizo tuyo con forma, efectos y modificadores.', 'Nada', 'Reino 3', 'taller', ['Para componer tienes que estar junto a un atril, una mesa de encantamientos o un altar de runas, o en tu Mundo Interior.']),
    'habilidad': ('Enciende, apaga o lanza la habilidad que tengas en esta tecla.', 'Depende de la habilidad', 'Al conseguir una', 'habilidades', [f'Se elige cuál en {tecla("saberes")}.']),
    'meditar': ('Te sientas a meditar; púlsala otra vez y te levantas.', 'Nada', 'Desde el despertar', 'meditar', [
        'Tienes que estar de pie en el suelo, fuera del agua y sin montar nada.',
        'Mientras meditas no puedes andar, saltar ni lanzar hechizos. Se corta si recibes daño o si algo te desplaza más de medio bloque.',
        'La cámara pasa sola a tercera persona si estabas en primera. Se quita en los ajustes.']),
    'cultivo': ('Nivel, estadísticas, árboles, multiplicador de meditación, Rueda del Destino y Velo Astral.', 'Nada', 'Al descifrar tu runa', 'reinos', [
        'En «Resumen» repartes puntos con los botones «+» en cualquier momento y ves qué pide el siguiente reino. Desde ahí se abre también la <a href="rueda-del-destino.html">Rueda del Destino</a>.',
        'Los nodos de los árboles solo se compran meditando o dentro de tu Mundo Interior. Fuera los puedes mirar.',
        'Desde el reino 4 aparece abajo el botón «Abrir el Velo Astral».']),
    'interior': ('Meditando, entra en tu isla. Dentro, te devuelve a tu cuerpo.', 'Nada', 'Al descifrar tu runa', 'mundo-interior', [
        'Tu cuerpo se queda fuera y lo pueden golpear.', 'Si la pulsas sin estar meditando sale «Primero siéntate a meditar».']),
    'saberes': ('Tus habilidades, los encargos del día, la corrupción y la calidad de los efectos.', 'Nada', 'Al descifrar tu runa', 'habilidades', ['Aquí se firma también el pacto del día.']),
    'impulso': ('Te lanza en la dirección en la que caminas, o hacia donde miras si estás quieto.', '22 de estamina', 'Al descifrar tu runa', 'moverse', [
        'Lo tiene todo el mundo. Empiezas con una carga y tarda 2 segundos en volver. El nodo Segundo impulso (nivel 6) te da otra, y Tercer impulso (nivel 40), otra más.', 'Cada impulso suma 1,5 de Poder al árbol Cuerpo.']),
    'movimiento': ('El movimiento propio de tu afinidad: un salto explosivo con Fuego, un paso de sombra con Oscuridad…', 'Maná, estamina o las dos cosas', 'Al descifrar tu runa', 'moverse', [
        'En la lista de teclas sale con el nombre del tuyo. Con Viento abre el mapa del <a href="moverse.html#viaje-del-viento">Viaje del Viento</a>.', 'Hay hasta tres: la de tu afinidad principal y una más por cada otra afinidad que tengas, hasta tres en total.']),
    'salto': ('Con Viento, púlsala otra vez en el aire para volver a saltar.', '14 de estamina', 'Solo con la afinidad Viento', 'moverse', [
        'Es la tecla de saltar de Minecraft. Los saltos se recuperan al tocar el suelo y anulan la caída que llevaras.',
        'Con un hechizo de vuelo activo, pulsarla dos veces seguidas despega y aterriza, como en creativo. Eso vale con cualquier afinidad.']),
    'ojo': ('Abre o cierra tu ojo místico.', 'De 3 a 6 de maná por segundo', 'Reino 3, si tienes un ojo', 'ojos', ['Si te quedas sin maná se cierra solo.', 'La Mirada Velada es la excepción: está siempre abierta y no gasta. La tecla no hace nada con ella hasta que completes el ritual del Velo Rasgado.']),
    'cambiar_ojo': ('Pasa al siguiente ojo si tienes más de uno.', 'Nada', 'Reino 3, con dos ojos', 'ojos', ['Si el ojo estaba abierto, el nuevo queda abierto también.']),
}
GRUPOS_TECLAS = [('Magia', ['1-9', 'conjuro_1', 'conjuro_2', 'conjuro_3', 'conjuro_4', 'panel', 'sellos', 'taller', 'habilidad']), ('Cultivo', ['meditar', 'cultivo', 'interior', 'saberes']), ('Movimiento', ['impulso', 'movimiento', 'salto']), ('Ojos', ['ojo', 'cambiar_ojo'])]
tid = lambda k: 'tecla-' + ancla(k)


def mandos(destino):
    """Todas las acciones, por grupos. En la portada, al pulsar una se ve al lado; en Controles, lleva a su explicación."""
    s = ''.join(f'<div class="grupo"><b>{g}</b><div>' + ''.join(f'<a class="viva {GASTA.get(k, "")}" href="{destino}#{tid(k)}" data-k="{k}">{ACCION[k]}</a>' for k in ks) + '</div></div>' for g, ks in GRUPOS_TECLAS)
    return f'<div class="acciones">{s}</div><p class="leyenda"><span><i class="mana"></i>gasta maná</span><span><i class="est"></i>gasta estamina</span><span><i class="dos"></i>las dos</span><span><i></i>no gasta</span></p>'


def panel(k):
    q, g, d, p, _ = TECLAS[k]
    return (f'<article class="mando" data-de="{k}"{"" if k == "meditar" else " hidden"}><h2>{ACCION[k]}</h2><p>{q}</p>'
            + ficha([('Gasta', g), ('La tienes', d)]) + f'<p><a href="{p}.html">Cómo funciona: {PAGNOM[p]}</a></p></article>')


PAGNOM = {'meditar': 'Meditar', 'lanzar': 'Lanzar hechizos', 'reinos': 'Niveles y reinos', 'mundo-interior': 'Mundo Interior', 'moverse': 'Moverse', 'ojos': 'Ojos místicos', 'habilidades': 'Habilidades', 'taller': 'Conjuros propios'}
RESUMEN_REINO = {
    1: 'Descubres tu afinidad, reúnes maná y consigues un núcleo E.', 2: 'Grado II, mejoras de tu movimiento y PvP.', 3: 'Esencia, ojos, conjuros propios y los primeros jefes.',
    4: 'Velo Astral, Santuario del Alba y primera Ascensión.', 5: 'Segunda Ascensión. Hay que haber vencido al Coloso y a la Dama.', 6: 'La definitiva de tu afinidad.', 7: 'El último tramo, hasta el nivel 100.'}

# --- Portada ---
regla = ''.join(f'<li style="--n:{TOPES[r] - TOPES[r - 1]}"><a href="camino.html#reino-{r}"><b>{r}</b><strong>{REINO[r]}</strong><span>nivel {TOPES[r - 1] or 1} a {TOPES[r]}</span><span>{RESUMEN_REINO[r]}</span></a></li>' for r in range(1, 8))
QUE_AF = {'fuego': 'Daño que sigue quemando. Te propulsas.', 'agua': 'Atrae, empuja y cura. Nadas a chorro.', 'tierra': 'Muros, cúpulas y aguante. Vuelas sobre una roca.', 'viento': 'Aparta, desvía flechas y desaparece. Vuelas libre.', 'rayo': 'Salta entre enemigos y paraliza. Te deslizas a ras de suelo.', 'metal': 'Corta y se cubre. Patinas sobre chapas.', 'naturaleza': 'Ata, envenena y cura. Te columpias en una liana.', 'luz': 'Rayos rectos y curas. Apareces donde miras.', 'oscuridad': 'Roba vida y ciega. Te hundes en un charco y sales en otro.', 'espacio': 'Cambia las cosas de sitio, y a ti con ellas.'}
pagina('index', 'Inicio', 'Wiki de Crónicas del Despertar, un mod de magia para Minecraft Java: controles, mecánicas, ' + str(len(HECHIZOS)) + ' hechizos, reinos, criaturas y objetos con sus números.', f'''
<header class="portada"><h1>Crónicas del Despertar</h1><p>Mod de magia para Minecraft Java 26.1.2 con NeoForge. Despiertas con una afinidad al azar, meditas para descubrirla y subes por siete reinos.</p>
<p>¿Acabas de entrar? <a href="primeros-pasos.html">Primeros pasos</a> te lleva hasta tu primer hechizo.</p></header>
<section id="teclas" class="mandos"><div>{mandos('controles.html')}</div><div class="visor" aria-live="polite">{''.join(panel(k) for k in TECLAS)}</div></section>
<section id="reino"><h2>¿En qué reino estás?</h2><p>Lo pone arriba a la izquierda en tu pantalla, junto al nivel. Cada tramo lleva a lo que puedes hacer en él y a cómo pasar al siguiente.</p><ol class="regla">{regla}</ol></section>
<section id="afinidades"><h2>¿Qué runa te ha salido?</h2><ul class="runas">{''.join(f'<li><a class="{a}" href="{a}.html">{runa(a)}<strong>{AF[a]}</strong><span>{QUE_AF[a]}</span></a></li>' for a in AF)}</ul></section>
<section id="estado"><h2>Antes de jugar</h2><p>El mod está en desarrollo y todavía no hay descarga pública. Hay una versión jugable de principio a fin con diez afinidades, y sus números van a cambiar: la <a href="hoja-de-ruta.html">hoja de ruta</a> dice qué falta. Además de NeoForge necesita el mod Player Animation Library. JEI es opcional: si lo tienes, enseña las recetas del altar y las fusiones.</p></section>''', titulo='Crónicas del Despertar: wiki del mod')

for k, v in TECLAS.items():
    EXTRA.append((ACCION[k], f'controles.html#{tid(k)}', 'Tecla', v[0]))

# --- Primeros pasos ---
pagina('primeros-pasos', 'Primeros pasos', 'De entrar al mundo a lanzar el primer hechizo, y qué hacer en la primera hora.', f'''
{sec('Tu primer hechizo', orden([
    f'<h3>Espera a despertar</h3>{P("Tres segundos después de entrar por primera vez, una espiral te rodea y aparece una runa grande en pantalla. Es la de tu afinidad, sin decirte cuál.", "Después se abre la pantalla para <a href='controles.html#elige-tus-teclas'>elegir teclas</a>. Ninguna viene puesta: de momento solo te pide la de meditar.")}',
    f'<h3>Siéntate</h3>{P(f"Busca un sitio sin monstruos, de pie en el suelo y fuera del agua, y pulsa {tecla('meditar')}. Arriba sale la runa con una barra: «Descifrando la runa…».", "Son 30 segundos. Si te interrumpen, los que lleves se guardan y sigues después desde ahí.")}',
    f'<h3>Lee tu afinidad</h3>{P("Sale en grande: es una de las diez. En el chat aparecen tus cinco hechizos: el de movilidad de esa afinidad y cuatro al azar entre los otros nueve de grado I.", "Recibes también un <a href='objetos.html#cuaderno-del-despertar'>cuaderno</a> con lo básico de tu afinidad, y vuelve a salir la pantalla de teclas con lo que has ganado. Pon por lo menos Conjuro 1, Impulso, tu movimiento y Menú de cultivo.")}',
    f'<h3>Levántate y lanza</h3>{P(f"Pulsa {tecla('meditar')} para levantarte. Elige un hueco del 1 al 5, apunta y pulsa {tecla('conjuro_1')}. El nombre del hechizo está abajo a la derecha de la barra.", "Tienes 100 de maná y un hechizo de grado I cuesta entre 8 y 22.")}']))}
{sec('La primera hora', orden([
    f'<h3>Compra los tres primeros nodos</h3>{P(f"Siéntate, abre {tecla('cultivo')} y mira el mapa. Con {num(20)} de Poder en cada árbol tienes Foco (+10 % de daño con tu afinidad), Canal (+25 de maná) y Fibra (+4 de vida). Respirar, en el árbol Meditación, cuesta 15 y hace que todo lo demás llegue antes.")}',
    f'<h3>Reparte los puntos</h3>{P("Cada nivel da 3. Se ponen en «Resumen» y no se pueden mover después. Inteligencia sube el daño mágico y el maná; Espíritu, la regeneración y lo que ganas meditando.")}',
    f'<h3>Medita donde te favorece</h3>{P(f"Tu terreno suma 0,5 al multiplicador y tener tu elemento cerca lo deja en 0,8. Una hoguera ya vale para Fuego. Está todo en <a href={chr(34)}meditar.html#multiplicador{chr(34)}>Meditar</a>.")}',
    f'<h3>Caza un núcleo E</h3>{P(f"Lo sueltan los <a href={chr(34)}criaturas.html{chr(34)}>elementales</a> cercanos al centro del mundo, poco más de la mitad de las veces. Te hará falta en el nivel 10 para pasar al reino 2. Que el último golpe sea tuyo.")}']))}
{sec('Lo que se tira al despertar', P('Todo se decide en ese momento y está escondido hasta que descifras la runa.') + def_([
    ('Afinidad principal', 'Fuego, Agua, Tierra o Viento, un 17,5 % cada una. Rayo, Metal y Naturaleza son raras: un 7,3 % cada una. Luz, Oscuridad y Espacio son épicas: un 2,5 % cada una.'),
    ('Segunda afinidad', f'La tiene 1 de cada 4 personas. Te da su hechizo de movilidad, otros dos al azar y hasta tres quintos de los nodos que podrías tener en su árbol. Puede ser cualquiera de las otras nueve. Más en <a href="afinidades.html">Afinidades</a>.'),
    ('Talento', 'Multiplica toda la experiencia que ganas, entre 0,8 y 1,5. La mitad de los jugadores queda por debajo de 1,05 y solo 3 de cada 10 pasan de 1,2. El tuyo sale en la Rueda del Destino.'),
    ('Ojo místico', 'Un 5 % de tener uno, dormido hasta el reino 3, y un 0,1 % de tener la <a href="ojos.html">Mirada Velada</a>.')]) + P('¿No te convence lo que te ha tocado? La <a href="rueda-del-destino.html">Rueda del Destino</a> vuelve a tirarlo. Empiezas con tres giros, y solo te quedas con lo nuevo si quieres.'))}''',
    entrada='De entrar al mundo a lanzar tu primer hechizo hay menos de un minuto, y la mitad la pasas sentado.')


# --- Pantalla (HUD), con las medidas de HudRecursos, HudCultivo y HudHechizos ---
def pantalla():
    t = lambda x, y, s, c='#fff', a='start', z=11: f'<text x="{x}" y="{y}" fill="{c}" text-anchor="{a}" font-size="{z}">{s}</text>'
    r = lambda x, y, w, h, c: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
    n = lambda x, y, k: f'<g>{r(x, y, 13, 13, "#fff")}<text x="{x + 6.5}" y="{y + 10.5}" text-anchor="middle" font-size="13" fill="#16191a">{k}</text></g>'
    s = r(0, 0, 427, 240, '#6d8b8f') + r(0, 150, 427, 90, '#55674a')
    s += t(6, 14, 'Maná') + r(49, 5, 92, 9, '#000') + r(50, 6, 63, 7, '#5aa9ff') + t(146, 14, '70 / 100', '#d0d0d0')
    s += t(6, 26, 'Estamina') + r(49, 17, 92, 9, '#000') + r(50, 18, 90, 7, '#c8f25a') + t(146, 26, '100 / 100', '#d0d0d0')
    s += t(6, 39, 'Nv 23 · Cimiento') + r(5, 41, 92, 4, '#000') + r(6, 42, 50, 2, '#b98af0') + r(5, 47, 92, 4, '#000') + r(6, 48, 72, 2, '#ffd36b')
    s += t(6, 62, '▲ Terreno de Fuego', '#9be08a') + t(6, 73, 'Ojo de Ámbar', '#ffc040')
    s += r(122, 218, 182, 22, '#1b1d20')
    for i in range(9):
        s += r(125 + i * 20, 221, 16, 16, '#4a4f54')
    s += r(122, 217, 22, 1.5, '#fff') + r(122, 218, 1.5, 22, '#fff') + r(142.5, 218, 1.5, 22, '#fff')
    for i in range(5):
        s += r(127 + i * 20, 215, 12, 2, '#ff7a1f')
    s += r(310, 219, 74, 11, '#101018') + r(310, 219, 11, 11, '#2a2a36') + t(315.5, 228, 'Z', '#fff', 'middle') + t(324, 228, 'Saeta ígnea', '#ffd27a')
    s += r(310, 207, 100, 11, '#101018') + r(310, 207, 11, 11, '#2a2a36') + t(315.5, 216, 'X', '#fff', 'middle') + t(324, 216, 'Muro de llamas 6.4s', '#9a9aa6')
    s += n(193, 5, 1) + n(209, 17, 2) + n(103, 31, 3) + n(119, 41, 4) + n(103, 57, 5) + n(230, 199, 6) + n(292, 199, 7)
    return f'<div class="rueda" tabindex="0" role="region" aria-label="Esquema de la pantalla"><svg class="hud" viewBox="0 0 427 240" role="img" aria-label="Esquema de la pantalla del juego con siete zonas numeradas, explicadas debajo">{s}</svg></div>'


grupo = lambda ks: ''.join(f'<article class="tecla" id="{tid(k)}"><h3>{tecla(k)}</h3><p class="fuerte">{TECLAS[k][0]}</p>{ficha([("Gasta", TECLAS[k][1]), ("La tienes", TECLAS[k][2])])}{P(*TECLAS[k][4])}<p><a href="{TECLAS[k][3]}.html">{PAGNOM[TECLAS[k][3]]}</a></p></article>' for k in ks)
pagina('controles', 'Controles', 'Cómo elegir tus teclas y todas las acciones del mod, una a una: qué hacen, qué gastan y desde cuándo las tienes. También qué significa cada cosa que sale en pantalla.', f'''
{sec('Elige tus teclas', P('<b>Ninguna viene puesta.</b> El mod no te impone ninguna: pones cada acción donde quieras, en una tecla o en un botón del ratón.') + orden([
    '<h3>La pantalla se abre sola</h3><p>Sale dos veces: poco después de despertar, para que elijas la de meditar, y al descubrir tu afinidad, con el resto. Haz clic en una acción y pulsa la tecla que quieras. Escape la deja sin tecla.</p>',
    '<h3>Fíjate en los colores</h3><p>En rojo, la tecla la usa ya otra cosa. Pon el ratón encima y te dice cuál. En amarillo, las acciones que te quedan por poner.</p>',
    '<h3>Cámbialas cuando quieras</h3><p>Desde la hoja de teclas de tu <a href="objetos.html#cuaderno-del-despertar">cuaderno</a>, en Opciones, Controles, o las de conjuro en el propio panel de conjuros.</p>'])
    + foto('teclas', 'Pantalla «Elegir teclas» con Meditar en la G, Conjuro 1 en la R y varias acciones sin asignar', 'Solo salen las de lo que ya tienes.')
    + P('Las acciones van saliendo a medida que consigues lo que hacen. Cuando aparece una nueva, un mensaje en el chat te avisa.', 'Si vienes de una versión anterior, las teclas que traía el mod se quitan una vez. Las que hubieras cambiado tú se quedan.'))}
{sec('Todas las acciones', mandos('controles.html'))}
{sec('Magia', grupo(dict(GRUPOS_TECLAS)['Magia']))}
{sec('Cultivo', grupo(dict(GRUPOS_TECLAS)['Cultivo']))}
{sec('Movimiento', grupo(dict(GRUPOS_TECLAS)['Movimiento']))}
{sec('Ojos', grupo(dict(GRUPOS_TECLAS)['Ojos']))}
{sec('Con el ratón', cuadro(['Dónde', 'Qué haces', 'Qué pasa'], [
    ('Altar de runas', 'Clic con una amatista tallada, y el catalizador en la mano secundaria', 'Creas una <a href="runas.html">runa</a>'),
    ('Altar de runas', 'Clic con una runa, y el arma o armadura en la mano secundaria', 'La grabas'),
    ('Altar de runas', 'Clic con la mano principal vacía', 'Empieza la <a href="ascension.html">Ascensión</a>, si cumples lo que pide'),
    ('Altar de runas, en el Velo Astral', 'Clic con una Lágrima del Velo', 'Empieza el <a href="ojos.html#velo-rasgado">ritual del Velo Rasgado</a>'),
    ('Altar de runas', 'Clic con un artefacto, y un núcleo u otro artefacto en la mano secundaria', 'Sube de nivel o se funden en uno: está en <a href="artefactos.html#altar">Artefactos</a>'),
    ('Altar de runas, con 8 bloques de amatista alrededor', 'Clic con un Foco de invocación, y 4 de una ofrenda en la mano secundaria', '<a href="jefes.html#llamarlos">Llamas a un jefe</a>'),
    ('Inventario', 'Clic en la tercera pestaña', 'Los tres huecos de <a href="artefactos.html">artefactos</a>'),
    ('Inventario', 'Clic en la segunda pestaña', 'Los tres huecos de <a href="runas.html#grimorios">grimorios</a>'),
    ('Cristal de maná', 'Clic derecho con él en la mano', 'Recuperas el maná que guarda'),
    ('Incienso', 'Clic derecho con él en la mano', '5 minutos de meditación mejorada'),
    ('Llave de Brecha', 'Clic derecho sobre un bloque', 'Abre una <a href="brechas.html">Brecha</a> ahí'),
    ('Llave del alba', 'Clic derecho con ella en la mano', 'Vas al <a href="lugares.html#santuario-del-alba">Santuario del Alba</a>. Otra vez, y vuelves'),
    ('Piedra del Renacer', 'Clic derecho con ella en la mano', 'Te da un giro más en la <a href="rueda-del-destino.html">Rueda del Destino</a>'),
    ('Cuaderno del Despertar', 'Clic derecho con él en la mano', 'Lo abres para leerlo')]))}
{sec('Qué sale en pantalla', pantalla() + '<ol class="numeros">' + ''.join(f'<li>{x}</li>' for x in [
    '<b>Maná.</b> Lo que gastan los hechizos, los ojos y casi todos los movimientos.',
    '<b>Estamina.</b> La gastan el impulso y los movimientos de afinidad.',
    '<b>Nivel y reino</b>, con la barra lila de experiencia. El texto se pone dorado cuando estás en el tope del reino y toca romperlo.',
    '<b>Esencia</b>, la barra dorada. Solo desde el reino 3.',
    '<b>Terreno y ojo.</b> ▲ verde si el bioma te favorece, ▼ rojo si te perjudica, nada si es neutro. Debajo, el nombre del ojo que tengas abierto.',
    '<b>Huecos con hechizos.</b> Una raya del color de la afinidad.',
    '<b>Hechizos del hueco elegido</b>, con la tecla que les hayas puesto, o una raya si aún no tienen. En gris y con los segundos que faltan si están en enfriamiento.']) + '</ol>' + P('Las barras de maná y estamina se pueden poner en vertical a los lados o debajo de los corazones y el hambre. Se cambia en <a href="ajustes.html">Ajustes</a>.'))}''',
    entrada='Las teclas las pones tú. En toda la wiki, un recuadro como ' + tecla('meditar') + ' es la tecla que le hayas puesto a esa acción.')


# --- Camino ---
def nodos_de(r):
    """Nodos que piden ese reino, agrupados. Los árboles de afinidad son iguales entre sí."""
    s = []
    for a in ARBOLES:
        if a['afinidad'] and a['id'] != 'fuego' or a['fusion'] and a['id'] != 'vapor' or a['ojo'] and a['ojo'] != 'ambar':
            continue
        ns = [n for n in a['nodos'] if n['reino'] == r]
        if ns:
            nom = 'Tu afinidad' if a['id'] == 'fuego' else 'Fusión' if a['fusion'] else 'Tu ojo' if a['ojo'] else a['nombre']
            s.append((f'<a href="{"fusiones.html" if a["fusion"] else "arboles.html#" + a["id"]}">{nom}</a>', ', '.join(f'{e(n["nombre"])} (nivel {n["nivel"]})' for n in ns)))
    return cuadro(['Árbol', 'Nodos que se abren'], s) if s else ''


def paso(r, estrena, haz, romper):
    m1, m3 = (sum(xp(k) / (xp_meditar(k) * m) for k in range(max(1, TOPES[r - 1]), TOPES[r])) for m in (1, 3))
    c = ficha([('Niveles', f'{TOPES[r - 1] or 1} a {TOPES[r]}'), ('Rango', RANGOS[r - 1] if r < 7 else 'S'), ('Experiencia', num(xp_reino(r), 0)), ('Solo meditando', f'{dura(m1)} a ×1, {dura(m3)} a ×3')])
    c += '<h3>Qué estrenas</h3>' + lista(estrena) + '<h3>Qué te conviene hacer</h3>' + lista(haz) + '<h3>Nodos nuevos</h3>' + (nodos_de(r) or P('Ninguno: ya tienes abiertos todos los que dependen del reino.'))
    if romper:
        c += f'<h3>Pasar al reino {r + 1}</h3>' + orden(romper)
    return sec(f'Reino {r}: {REINO[r]}', c, f'reino-{r}')


pagina('camino', 'Qué hacer en cada reino', 'Guía por reinos: qué estrenas en cada uno, qué conviene hacer, qué nodos se abren y cómo romper la barrera.', f'''
{paso(1, [f'Tus cinco hechizos de grado I en {tecla("conjuro_1")}, el impulso ({tecla("impulso")}), el <a href="moverse.html#movimientos">movimiento de tu afinidad</a> ({tecla("movimiento")}) y tu Mundo Interior ({tecla("interior")}).', 'Tres giros en la <a href="rueda-del-destino.html">Rueda del Destino</a>, por si quieres otra afinidad. Cuanto antes la cambies, menos pierdes.'], [
    'Compra Respirar en el árbol Meditación (15 de Poder): +15 % de Poder y experiencia al meditar.', 'Compra Fluidez en tu afinidad (nivel 4): tus hechizos cuestan un 10 % menos.',
    'Talla amatistas y fabrica un <a href="objetos.html#cojin-runico">cojín rúnico</a>: +0,25 al multiplicador solo por llevarlo encima.',
    'Busca una <a href="estructuras.html">estructura</a>. Un campamento es lo más llevadero para empezar, y en la entrada de una torre del mago hay un altar de runas ya puesto.'], [
    '<h3>Consigue un núcleo E</h3><p>Elementales a menos de 1.500 bloques del centro del mundo (55 %), los cofres de las estructuras o 2 por cerrar una Brecha E.</p>',
    '<h3>Medita en el nivel 10 con él encima</h3><p>El núcleo se gasta y empieza la ruptura. Aguanta 8 segundos sentado. Si te levantas o te pegan, falla y el núcleo se pierde.</p>'])}
{paso(2, [f'Hechizos de grado II, que se compran en los árboles.', 'La primera mejora de tu movimiento, en el árbol Cuerpo. Con Viento, además, el <a href="moverse.html#viaje-del-viento">Viaje del Viento</a>, hasta 900 bloques.', 'Un giro más en la <a href="rueda-del-destino.html">Rueda del Destino</a> y tres puntos de destino, aquí y en cada reino siguiente.', 'El PvP: desde aquí los hechizos de otros jugadores del reino 2 o más te dañan, y los tuyos a ellos.'], [
    'Compra Pies ligeros (nivel 10) en Cuerpo y Memoria (nivel 10) en Espíritu: un segundo hechizo en cada hueco y todos un 5 % más baratos.', 'Fabrica una <a href="objetos.html#llave-de-brecha">llave de Brecha</a> con 4 núcleos E. A tu reino abre una de rango D: 3 oleadas sin jefe.', 'Cambia los núcleos E que te sobren al arcanista: 3 esmeraldas por cada 2.'], [
    '<h3>Consigue un núcleo D</h3><p>Elementales a partir de 1.500 bloques, una Brecha D, los cofres de las estructuras u ocho núcleos E con una amatista tallada.</p>',
    '<h3>Prepárate para pelear</h3><p>Al empezar te levantas solo y aparecen cinco elementales de rango D a 7 bloques: de Fuego, Agua, Tierra, Viento y Rayo. Hazlo con el maná lleno, en terreno abierto y fuera del Mundo Interior.</p>',
    '<h3>Medita en el nivel 20</h3><p>Tienes 3 minutos para acabar con los cinco.</p>'])}
{paso(3, ['Hechizos de grado III.', 'La <a href="recursos.html#esencia">esencia</a>: desde aquí las fusiones la gastan, también las de grado II.', f'Tu <a href="ojos.html">ojo místico</a> ({tecla("ojo")}), si tienes uno.', 'Brechas de rango C con tu llave: son las primeras con <a href="jefes.html">jefe</a>.'], [
    'Empieza a cazar jefes. Cada uno da un grimorio, que <a href="runas.html#grimorios">equipado</a> potencia tu afinidad o te abre otra entera, y Fragmentos de Ascensión.', 'Compra Dominio (nivel 28): +25 % de daño con tu afinidad.', 'Compra Centinela del cuerpo (nivel 30) si meditas en sitios peligrosos.', 'Compón tu primer <a href="taller.html">conjuro propio</a>.', 'Fabrica un <a href="jefes.html#llamarlos">Foco de invocación</a> para llamar a los jefes cuando quieras.'], [
    '<h3>Consigue un núcleo C</h3><p>Brechas C, elementales a partir de 3.000 bloques, los cofres escondidos y de jefe de las estructuras u ocho núcleos D.</p>',
    f'<h3>Medita en el nivel 35, fuera del Mundo Interior</h3><p>En cuanto salga «Empieza la ruptura», pulsa {tecla("meditar")} para levantarte.</p>',
    '<h3>Esquiva diez rayos</h3><p>Cae uno cada 2 segundos donde estabas. Un círculo lo marca 0,9 segundos antes: aléjate más de 2 bloques. Cada rayo que te da quita el 20 % de tu vida máxima. Solo fallas si mueres.</p>'])}
{paso(4, ['El <a href="lugares.html#velo-astral">Velo Astral</a>, desde el menú de cultivo.', 'El <a href="lugares.html#santuario-del-alba">Santuario del Alba</a>, con su llave.', 'La primera <a href="ascension.html">Ascensión</a>, en el nivel 40.', 'Hechizos de grado IV, desde el nivel 38.'], [
    'Medita en el Velo: suma 2 al multiplicador y te pone en ×3 sin incienso ni cojín.', 'Deja de cazar monstruos normales. Desde aquí dan solo el 10 % de su experiencia; los elementales y los jefes, toda.', 'Junta 2 Fragmentos y haz la primera Ascensión.', 'Compra Raíz del loto (nivel 40) en Meditación: +40 % de Poder y experiencia al meditar.'], [
    '<h3>Consigue dos núcleos B</h3><p>Cualquier elemental del Velo es de rango B o más. Uno es para la <a href="objetos.html#llave-del-alba">llave del alba</a> y otro para la ruptura.</p>', '<h3>Medita en el nivel 50 en el Santuario del Alba</h3><p>Te levantas solo y empieza la prueba: tres oleadas y alguien al final. Tienes 8 minutos. Lleva comida, el maná lleno y un hechizo que alcance de lejos.</p>'])}
{paso(5, ['La segunda Ascensión, en el nivel 60.', 'Hechizos de grado V: los de cada fusión en los niveles 55 y 61, y los de tu afinidad en el 56 y el 60.'], ['Acaba de vencer al Coloso y a la Dama si te falta alguno: los dos se pueden <a href="jefes.html#llamarlos">llamar</a>.', 'Guarda 5 Fragmentos: 4 para la segunda Ascensión y 1 para la barrera.', 'Si tienes la Mirada Velada, ya puedes intentar el <a href="ojos.html#velo-rasgado">ritual del Velo Rasgado</a>. Es lo más difícil del mod.'], [
    '<h3>Vence al Coloso de la Fragua y a la Dama de la Marea</h3><p>Los otros cinco jefes no cuentan aquí. Vale para quien da el último golpe: si jugáis en grupo, repartidlos.</p>', '<h3>Medita en el nivel 65 con un Fragmento de Ascensión</h3><p>8 segundos sentado.</p>'])}
{paso(6, [f'La definitiva de tu afinidad, en el nivel 70: ' + ', '.join(hech(next(h["id"] for h in HECHIZOS if h["afinidad"] == a and h["grado"] == 6 and not h.get("fusion"))) for a in AF) + '.', 'La definitiva de cada fusión, en el nivel 70.', 'El último nodo de Cuerpo, Espíritu, Meridianos, Meditación y Ojos, entre los niveles 66 y 68.'], ['Ahorra 1.200 de Poder de tu afinidad para la definitiva.', 'Sube el maná máximo. Una definitiva cuesta 220.'], [
    '<h3>Ten hecha al menos una Ascensión</h3><p>Sin ella no empieza.</p>', '<h3>Consigue un núcleo S</h3><p>Brechas S, elementales a partir de 7.500 bloques u ocho núcleos A. Los jefes dan 1 o 2 núcleos A cada vez.</p>', '<h3>Medita en el nivel 80</h3><p>8 segundos sentado.</p>'])}
{paso(7, ['Plenitud, en el nivel 82: el último nodo de tu afinidad, con un 25 % más de daño y un 10 % menos de espera.', 'Solo por estar en él tienes un 30 % más de daño mágico, 240 de maná y 12 de vida que en el primero.'], ['Subir hasta el nivel 100. No hay otra barrera después.'], None)}''',
    entrada='Busca tu reino. Los tiempos son con talento 1 y sin nodos de meditación.')

# --- Mensajes ---
MENSAJES = [
    ('Al lanzar', [
        ('… aún no está listo (3.2 s).', 'Está en enfriamiento.', 'Espera esos segundos o usa otro hueco. La rama de Ataque de tu afinidad y Mente ágil lo acortan.'),
        ('No tienes maná suficiente para …', 'El hechizo cuesta más de lo que te queda.', 'Medita: el maná se llena cuatro veces más rápido. Un cristal de maná da hasta 200 al momento.'),
        ('El silencio no te deja conjurar.', 'Te ha dado algo que calla la magia.', 'Se pasa en unos segundos. El polo mudo lo quita al momento.'),
        ('… no se puede lanzar aquí.', 'No hay sitio para sus bloques, o no apuntas a nadie válido.', 'Los muros y cúpulas solo ocupan aire y plantas.'),
        ('No puedes lanzar hechizos mientras meditas.', 'Sigues sentado.', f'Pulsa {tecla("meditar")} para levantarte.'),
        ('Los hechizos de grado 2 piden el reino 2.', 'Lo has copiado con el Ojo Espejo y tu reino es menor que su grado.', 'Rompe la barrera de tu reino.'),
        ('Necesitas equipar el grimorio de … para usar este hechizo.', 'Aprendiste esa afinidad con un grimorio y no lo llevas puesto.', 'Ponlo en la <a href="runas.html#grimorios">pestaña de grimorios</a> del inventario.'),
        ('No tienes esencia. Se recupera meditando.', 'Es un hechizo de fusión. Desde el reino 3 piden entre 10 y 50 de esencia, según su grado.', 'Medita: 1,5 por segundo y por tu multiplicador.'),
        ('¡Sin maná! El vuelo se acaba.', 'Tu hechizo de vuelo gasta maná cada segundo.', 'Tienes 5 segundos de caída lenta para aterrizar.')]),
    ('Al meditar', [
        ('Para meditar necesitas estar quieto en el suelo, fuera del agua.', 'Estás en el aire, en el agua, montado o volando.', 'Pisa un bloque seco.'),
        ('¡El dolor rompe tu meditación!', 'Has recibido daño, de lo que sea.', 'Mata lo que tengas cerca o tápate. El hambre y el veneno también cuentan.'),
        ('Te has movido: la meditación se rompe.', 'Algo te ha empujado más de medio bloque.', 'Aléjate de animales, agua corriente y pistones.'),
        ('Primero siéntate a meditar.', f'Has pulsado {tecla("interior")} de pie, o aún no has descifrado tu runa.', f'Pulsa {tecla("meditar")} y después {tecla("interior")}.'),
        ('Algo ha golpeado tu cuerpo.', 'Estabas en el Mundo Interior y han pegado a tu cuerpo.', 'Vuelves de golpe con ese daño. Encierra tu cuerpo antes de entrar.')]),
    ('Al subir', [
        ('Has llegado al tope de tu reino. Toca romperlo: …', 'La experiencia se para hasta que pases al siguiente reino.', 'El propio mensaje dice qué hace falta. Está explicado en <a href="camino.html">Qué hacer en cada reino</a>.'),
        ('La ruptura ha fallado.', 'Te has levantado, te han pegado o se han acabado los 3 minutos.', 'El objeto se ha gastado. Consigue otro y repite.'),
        ('Tu afinidad solo permite el 60 % de este árbol', 'Es tu segunda o tercera afinidad.', 'Haz una <a href="ascension.html">Ascensión</a>, o llévala a dominio 100.'),
        ('Los nodos se compran meditando o en tu Mundo Interior.', f'Has abierto {tecla("cultivo")} de pie.', f'Pulsa {tecla("meditar")} antes.'),
        ('Para ascender: nivel 40, 2 Fragmentos de Ascensión, 8 bloques de amatista alrededor del altar y todo el maná.', 'Falta al menos una de las cuatro cosas.', 'Los bloques van a 3 bloques del altar como mucho, a su altura o uno por debajo.'),
        ('El ritual se rompe. Pierdes el maná y la mitad de los fragmentos.', 'Te han dañado o te has alejado más de 4,5 bloques del altar.', 'Rodea el altar con un muro antes de repetir.')]),
    ('Al moverte', [
        ('No tienes estamina.', 'El impulso cuesta 22, y los movimientos, entre 12 y 24.', 'Se llena sola en 15 segundos.'),
        ('Novedad: … Ponle una tecla desde tu cuaderno o en Opciones → Controles.', 'Has conseguido algo que se usa con una tecla y aún no la tiene.', 'Elígela: ninguna viene puesta. Está en <a href="controles.html#elige-tus-teclas">Controles</a>.'),
        ('…: faltan 2.5 s', 'Tu movimiento está en espera.', 'Los nodos Pies ligeros, Pies de liebre y Paso de nube la acortan.'),
        ('Tienes que estar en el suelo.', 'El salto sísmico no sale en el aire.', 'Písalo y repite.'),
        ('No hay nada a tu alcance donde agarrarte.', 'El anclaje necesita un bloque a 20 bloques o menos, donde miras.', 'Apunta a una pared, un techo o el suelo.'),
        ('Apunta a un sitio iluminado a la vista (luz 10 o más).', 'El destino del destello está a oscuras, a más de 20 bloques, o no cabes.', 'Apunta a la cara de un bloque con luz y dos huecos libres.'),
        ('Apunta a una zona oscura a la vista (luz 7 o menos).', 'El destino del paso de sombra tiene luz, está a más de 20 bloques o no cabes.', 'Apunta a la cara de un bloque en sombra con dos huecos libres.'),
        ('No puedes viajar en los 10 s siguientes a un combate.', 'Has pegado o te han pegado hace poco.', 'Espera 10 segundos sin pelear.')]),
    ('Con los ojos', [
        ('Hay un velo sobre tus ojos. No puedes cerrarlos ni mirar con otros.', 'Tienes la Mirada Velada, que siempre está abierta.', 'Se quita con el <a href="ojos.html#velo-rasgado">ritual del Velo Rasgado</a>, desde el reino 5.'),
        ('El velo se cierra de nuevo. La lágrima se ha perdido.', 'Has muerto, te has alejado del altar o han pasado los 300 segundos.', 'Fabrica otra Lágrima del Velo.'),
        ('Ya rasgaste tu velo.', 'El ritual solo hace falta una vez.', f'Abre y cierra tu ojo con {tecla("ojo")}.')]),
    ('Con artefactos, conjuros y encargos', [
        ('Las dos piezas tienen que ser de la misma rareza.', 'Has intentado fundir dos distintas.', 'Junta dos comunes, dos raras… El resultado sale de la rareza siguiente.'),
        ('Esa composición no se sostiene.', 'Lleva más efectos o modificadores de los que caben en su grado.', 'Sube el grado o quita piezas.'),
        ('Hazlo junto a un atril, una mesa de encantamientos o un altar de runas, o en tu Mundo Interior.', 'Para componer hace falta un sitio tranquilo.', 'Un atril a 4 bloques basta.'),
        ('Esos sellos no dicen nada.', 'Ningún hechizo tiene esa serie.', f'Se ponen en el panel, con {tecla("panel")}.'),
        ('Firmaste el pacto y el día ha pasado.', 'No acabaste los encargos que firmaste.', 'Aguanta dos minutos en la <a href="lugares.html#fosa-del-olvido">Fosa del Olvido</a>.')]),
    ('En la Rueda del Destino', [
        ('Vuelve a tu cuerpo antes de aceptar un destino nuevo.', 'Has aceptado dentro del Mundo Interior.', 'Sal y acepta fuera. La oferta te espera.'),
        ('Necesitas un núcleo de rango C o mejor.', 'Has querido cambiar un núcleo por un giro y no llevas ninguno que valga.', 'Los E y D no sirven.'),
        ('Sigues tu camino. El giro queda gastado.', 'Has preferido quedarte como estabas.', 'No has perdido nada más.')]),
    ('En el altar', [
        ('El altar pide 40 de maná.', 'Crear una runa cuesta maná.', 'Espera a tenerlo.'),
        ('Ese objeto ya lleva una runa.', 'Cada pieza admite una y no se puede quitar.', 'Graba otra pieza.'),
        ('Abrir el Velo cuesta 150 de maná.', 'No te llega.', 'Con 100 de maná máximo no se puede. A nivel 35 ya tienes más de 300.')]),
]
pagina('mensajes', 'Mensajes del juego', 'Qué significan los avisos que salen al jugar a Crónicas del Despertar y cómo resolver cada uno.', ''.join(sec(g, cuadro(['Lo que sale', 'Por qué', 'Qué hacer'], [(f'«{m}»', p, q) for m, p, q in ms], ids=['m-' + ancla(m)[:40] for m, _, _ in ms])) for g, ms in MENSAJES) + sec('No sale nada', def_([
    ('Pulso Conjuro 1 y no pasa nada', f'Mira si le has puesto tecla: ninguna viene puesta. Si la tiene, el hueco elegido está vacío. Mira si hay una raya de color encima del hueco, o abre {tecla("panel")}.'),
    ('Mi hechizo no hace daño a otro jugador', 'Los dos tenéis que ser del reino 2 o más, y el PvP mágico tiene que estar activado en el mundo. Tampoco hace nada a quien está en creativo ni a tus mascotas.'),
    ('No gano experiencia al meditar', 'Hasta que descifras la runa, o si estás en el tope de tu reino.'),
    ('No salen elementales ni Brechas', 'En dificultad pacífica no aparecen. Las Brechas tampoco se abren hasta que descifras tu runa.')])),
    entrada='Busca el aviso que te ha salido. Los puntos suspensivos son el nombre del hechizo.')
for g, ms in MENSAJES:
    for m, p, q in ms:
        EXTRA.append((f'«{m}»', 'mensajes.html#m-' + ancla(m)[:40], 'Mensaje', texto(p)))
