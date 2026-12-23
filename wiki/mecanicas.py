"""Mecánicas: meditar, lanzar, daño, recursos, reinos, poder, afinidades, ascensión, mundo interior, movimiento y ojos."""
from .base import *
from .inicio import tid

T = tecla
eje = lambda t: f'<p class="ejemplo"><b>Ejemplo.</b> {t}</p>'
DONDE = {'fuego': 'Desierto, sabanas, badlands y todo el Nether', 'agua': 'Océanos, ríos, playas, pantano y manglar', 'tierra': 'Montañas (picos, laderas nevadas, pradera y cerezal), las colinas azotadas por el viento, cuevas frondosas y de espeleotemas', 'viento': 'Llanuras (también de girasoles), pradera, cerezal, las colinas azotadas por el viento y todo el End'}
CERCA = {'fuego': 'Lava, fuego, magma o una hoguera a 6 bloques', 'agua': 'Que te esté lloviendo encima, o más de 12 bloques de agua a 5 bloques', 'tierra': 'Estar por debajo de Y 50 sin ver el cielo', 'viento': 'Estar en Y 150 o más viendo el cielo'}

# --- Meditar ---
MULT = [('Base', 1, 'Siempre'), ('Entorno favorable', .5, 'Estás en el terreno de tu afinidad, o tienes su elemento cerca'), ('Las dos cosas', .8, 'Terreno y elemento a la vez. Sustituye al 0,5'), ('Entorno opuesto', -.3, 'Terreno de la afinidad que vence a la tuya, y sin tu elemento cerca'),
    ('Velo Astral', 2, 'Tu cuerpo está en el Velo'), ('Incienso', .5, '5 minutos desde que lo usas. Otro no suma: vuelve a poner la cuenta en 5'), ('Altar cerca', .25, 'Un altar de runas a 4 bloques'), ('Cojín rúnico', .25, 'Lo llevas en el inventario. Varios no suman'), ('Soledad', .1, 'Ningún monstruo a 16 bloques'), ('Enemigos cerca', -.3, 'Algún monstruo a 16 bloques. Quita también la soledad')]
sig = lambda v: ('+' if v > 0 else '−') + num(abs(v))
opc = lambda i, t, v, extra='': f'<label><input type="checkbox" data-v="{v}" id="{i}"{extra}> {t} <b>{sig(v)}</b></label>'
CALC_MED = f'''<div class="calc solojs" data-calc="meditar"><div class="campos">
<label>Tu nivel <input type="number" name="nivel" min="1" max="99" value="10"></label>
<label>Entorno <select name="entorno"><option value="0">Neutro</option><option value="0.5">Terreno o elemento a favor (+0,5)</option><option value="0.8">Terreno y elemento a favor (+0,8)</option><option value="-0.3">Terreno opuesto (−0,3)</option></select></label>
<label>Espíritu <input type="number" name="espiritu" min="0" max="327" value="0"></label>
<label>Nodos de Meditación <select name="nodos"><option value="0">Ninguno</option><option value="0.15">Respirar (+15 %)</option><option value="0.4">y Hondura (+40 %)</option><option value="0.8">y Vacío (+80 %)</option></select></label></div>
<div class="marcas">{opc('c-velo', 'Velo Astral', 2)}{opc('c-inc', 'Incienso', .5)}{opc('c-alt', 'Altar cerca', .25)}{opc('c-coj', 'Cojín', .25)}{opc('c-ene', 'Enemigos cerca', -.3)}</div>
<output aria-live="polite"></output></div>'''
pagina('meditar', 'Meditar', 'Cómo se medita, qué se gana cada segundo, de qué depende el multiplicador y cuánto se tarda en subir de nivel.', f'''
{ficha([('Tecla', T('M')), ('Desde', 'el despertar'), ('Cuesta', 'nada'), ('Se corta', 'con daño o si te mueven')])}
{sec('Cómo se hace', orden([
    f'Ponte de pie en el suelo, fuera del agua, sin montar ni volar. Pulsa {T("M")}.', 'Quédate quieto. No puedes andar, saltar ni lanzar hechizos. Sí puedes abrir el menú de cultivo, el inventario y el panel de conjuros.',
    f'Para dejarlo, {T("M")} otra vez. Lo ganado hasta ese segundo ya es tuyo.']) + P(f'Si quieres moverte mientras meditas, pulsa {T("N")} y entra en tu <a href="mundo-interior.html">Mundo Interior</a>.'))}
{sec('Qué ganas cada segundo', cuadro(['Qué', 'Cuánto', 'Desde'], [
    ('Maná y estamina', 'Se llenan 4 veces más rápido: el maná de vacío a lleno en 15 s y la estamina en menos de 4', 'Siempre'),
    ('Runa', '1 de los 30 segundos que hacen falta', 'Hasta descifrarla'),
    ('Experiencia', '(3 + nivel ÷ 2) × multiplicador × bonus', 'Con la runa descifrada'),
    ('Poder de tus afinidades', '1 × multiplicador × bonus, en cada árbol', 'Con la runa descifrada'),
    ('Poder del resto de árboles', '0,6 × multiplicador × bonus, en cada árbol abierto', 'Con la runa descifrada'),
    ('Cristal de maná', '2 × multiplicador, en el primero sin llenar', 'Si llevas uno'),
    ('Esencia', '1,5 × multiplicador', 'Reino 3'),
    ('Grimorio', 'Estudio, a la velocidad del multiplicador', 'Si lo llevas en la mano secundaria')])
    + P('El <b>multiplicador</b> depende de dónde y cómo meditas, y no pasa de 3. El <b>bonus</b> es 1 más un 2 % por punto de Espíritu y lo que den los nodos Respirar (15 %), Hondura (25 %) y Vacío (40 %). La experiencia se multiplica además por tu talento.')
    + eje(f'Nivel 10, multiplicador 1,85 (hoguera al lado, cojín y nadie cerca) y Respirar: (3 + 5) × 1,85 × 1,15 = {num(8 * 1.85 * 1.15, 1)} de experiencia por segundo.'), 'ganancias')}
{sec('El multiplicador', cuadro(['Motivo', 'Suma', 'Cuándo'], [(n, sig(v) if n != 'Base' else '1', c) for n, v, c in MULT], (1,)) + P('Se suman todos y el resultado queda entre 0,5 y 3. El menú de cultivo te enseña el desglose mientras meditas.', 'En el Velo ya tienes 1 + 2 = 3, el máximo: ahí el incienso no aporta nada. El cojín solo sirve para compensar un enemigo cercano.'), 'multiplicador')}
{sec('Qué le va bien a cada afinidad', cuadro(['Afinidad', 'Terreno', 'Elemento cerca'], [(af(a), DONDE[a], CERCA[a]) for a in AF]) + P('La pradera, el cerezal y las colinas azotadas por el viento favorecen a la vez a Tierra y a Viento.', 'Cuenta el sitio donde está tu cuerpo, aunque tú estés en el Mundo Interior. Si tienes varias afinidades, el multiplicador se calcula con la principal; el Poder de las otras se corrige un poco según su propio terreno.'), 'entorno')}
{sec('Calcula lo tuyo', CALC_MED + cuadro(['Nivel', 'Experiencia que pide', 'A ×1', 'A ×2', 'A ×3'], [(n, num(xp(n), 0), *(dura(xp(n) / (xp_meditar(n) * m)) for m in (1, 2, 3))) for n in (1, 5, 10, 20, 35, 50, 65, 80, 99)], (1, 2, 3, 4)) + P('Tiempo para pasar de ese nivel al siguiente solo meditando, con talento 1 y sin bonus. Cazar es más rápido: un elemental de rango E da entre 96 y 204 de experiencia.'), 'calculadora')}
{sec('Que no te interrumpan', lista(['Enciérrate. Cualquier daño te levanta, también el de una flecha perdida.', 'Guardia quieta (árbol Meditación) quita un 30 % del daño que recibes sentado, y Centinela del cuerpo (árbol Cuerpo), otro 50 %. Juntos llegan al 80 %, que es el máximo.', 'Una cueva cerrada le va bien a Tierra; una torre alta sin techo, a Viento; una hoguera entre muros, a Fuego.']))}''',
    entrada='Es la forma de descubrir tu afinidad, recuperar maná, subir de nivel y comprar nodos. Casi todo pasa por sentarse.')


# --- Lanzar ---
def rejilla():
    s = ''
    for h in range(9):
        s += f'<text x="{34 + h * 22}" y="14">{h + 1}</text>'
        for t in range(4):
            c = 'z' if t == 0 and h < 5 else 'c'
            s += f'<rect class="{c}" x="{24 + h * 22}" y="{20 + t * 22}" width="20" height="20"/>'
    s += ''.join(f'<text x="10" y="{35 + t * 22}">{k}</text>' for t, k in enumerate('ZXCV'))
    return f'<figure class="rejilla"><svg viewBox="0 0 224 110" role="img" aria-label="Nueve huecos por cuatro teclas. Los cinco primeros hechizos ocupan los huecos 1 a 5 de la tecla Z">{s}</svg><figcaption>Así empiezas: cinco hechizos en Z, y el resto se abre con los nodos Memoria.</figcaption></figure>'


pagina('lanzar', 'Lanzar hechizos', 'Huecos, teclas, puntería, coste, enfriamiento y qué comprueba el juego antes de lanzar un hechizo.', f'''
{ficha([('Teclas', T('Z', 'X', 'C', 'V')), ('Organizar', T('K')), ('Cuesta', 'maná'), ('Desde', 'que descifras tu runa')])}
{sec('Hueco y tecla', rejilla() + P(f'Cada hechizo vive en una casilla: un hueco de la barra rápida y una tecla de conjuro. Eliges el hueco como siempre, con los números o la rueda, y pulsas la tecla.', 'Empiezas con un hechizo por hueco, así que los cinco primeros se ponen solos en Z. Cada nodo Memoria del árbol <a href="arboles.html#espiritu">Espíritu</a> deja meter uno más: con los tres son cuatro por hueco, 36 en total.'))}
{sec('Cambiarlos de sitio', orden([f'Abre el panel con {T("K")}.', 'Clic en un hechizo de la lista. Si hay muchos, baja con la rueda.', 'Clic en la casilla donde lo quieres. Clic derecho la vacía.']) + P('Si la casilla ya tiene hechizo, el nuevo lo sustituye. Un hechizo puede estar en varios huecos a la vez. Los que aprendes después se colocan solos en el primer hueco libre.'))}
{sec('Apuntar', def_([
    ('Proyectiles', 'Salen de la mano y van al punto que marca la mira. Vuelan 3 segundos, o 2,5 los que salen en abanico. En los hechizos que lanzan varios seguidos, cada uno sale hacia donde miras en ese momento, así que puedes corregir.'),
    ('A un punto', 'Aparecen en el suelo que hay bajo la mira, o debajo de la criatura a la que apuntas. Si apuntas más lejos de su alcance, salen en el límite.'),
    ('Conos y filas', 'Salen de ti hacia donde miras.'),
    ('A tu alrededor', 'No hace falta apuntar.')]) + P('El círculo mágico enseña dónde nace: en la mano, a tus pies o en el sitio al que apuntas. Lleva un anillo por grado.'))}
{sec('Qué hace falta para que salga', P('El juego lo comprueba en este orden. Si algo falla, sale un <a href="mensajes.html">aviso</a> y no gastas nada.') + orden(['No estás meditando.', 'Tu reino es igual o mayor que el grado del hechizo.', 'No está en enfriamiento.', 'Tienes maná.', 'Tienes esencia, si la pide.', 'Hay sitio, o un objetivo válido.']) + P('Fallar el tiro sí cuesta: el maná y el enfriamiento se gastan aunque no des a nadie.'))}
{sec('Cuánto cuesta de verdad', P('Coste final = coste × (1 − ahorros). Se suman todos los ahorros, y nunca pagas menos del 35 %.') + cuadro(['Ahorro', 'Cuánto'], [('Fluidez, en el árbol de esa afinidad', '10 %'), ('Ahorro, en Meridianos', '6 %'), ('Memoria, Memoria honda y Memoria perfecta, en Espíritu', '5, 5 y 8 %'), ('Terreno favorable', '15 %. En terreno opuesto pagas un 15 % más'), ('Encantamiento Conducto de maná, en el casco', '5 % por nivel, hasta 15 %')])
    + eje(f'{hech("ocaso_carmesi")} cuesta 220. Con Fluidez, Ahorro y terreno favorable: 220 × (1 − 0,31) = {num(220 * .69, 1)}.'), 'coste')}
{sec('Qué le hacen al mundo', P('Los hechizos tocan los bloques que alcanzan. Solo cambian terreno natural, plantas, fuego y agua: no derriban paredes, pero el fuego que dejan se propaga como cualquier otro y puede quemar madera. Tampoco distinguen si la piedra, la arena o las plantas las pusiste tú.') + cuadro(['Magia', 'Qué hace'], [
    (af('fuego'), 'Prende la hierba y lo que arda, enciende hogueras, velas y TNT, derrite nieve y hielo y seca esponjas. Los de grado III o más convierten algo de arena en cristal'),
    ('Lava', 'Lo mismo, y deja bloques de magma en tierra y piedra'),
    (af('agua'), 'Apaga fuegos, hogueras y velas, enfría la lava (obsidiana o adoquín), moja la tierra de cultivo, llena calderos y convierte el cemento en hormigón'),
    ('Vapor', 'Apaga fuegos y derrite nieve y hielo'),
    ('Hielo', 'Congela la superficie del agua unos segundos, deja nieve y también apaga y enfría lava'),
    (af('tierra'), 'Resquebraja piedra y césped y arranca plantas. Sus curaciones hacen crecer los cultivos cercanos'),
    ('Madera', 'Hace crecer cultivos y árboles jóvenes, y devuelve el césped a la tierra'),
    (af('viento'), 'Apaga fuegos y velas, barre la nieve y las telarañas y arranca hojas y hierba. No toca las hojas que haya puesto un jugador')])
    + P('Las curaciones y los escudos nunca queman ni rompen. Los hechizos de las criaturas tampoco cambian el terreno. Se puede desactivar para todo el mundo en los <a href="ajustes.html">ajustes</a>.'), 'terreno')}
{sec('Bajo el agua', P(f'{hech("burbuja_protectora")} te deja respirar mientras dura.', f'{hech("barrera_viento")} y {hech("ojo_calma")} apartan el agua: se abre una burbuja seca de unos 3 bloques y medio que va contigo. Dentro respiras, caes despacio y subes si mantienes {T("Espacio")}. Cuando se acaba, el agua vuelve a su sitio.'))}
{sec('Enfriamiento', P('Empieza al lanzar. También se suman los recortes, y nunca baja del 40 % del original.', 'En el grado I, los hechizos que duran un tiempo vuelven a estar listos, como tarde, cuando se acaban: puedes encadenarlos mientras tengas maná.') + cuadro(['Recorte', 'Cuánto'], [('Presteza, en el árbol de esa afinidad', '10 %'), ('Ascensión II, en el árbol de tu afinidad', '20 %'), ('Mente ágil, en Espíritu', '8 %'), ('Percepción', '0,3 % por punto')]))}
{sec('Hechizos de vuelo', P(f'{hech("vuelo_viento")}, {hech("roca_flotante")} y {hech("alas_fenix")} se quedan encendidos y gastan maná cada segundo. Se apagan lanzándolos otra vez, y eso no cuesta nada.', f'Encendidos, puedes aterrizar y volver a despegar con doble {T("Espacio")}, pero el maná sigue bajando aunque estés en el suelo. Si se acaba en el aire, tienes 5 segundos de caída lenta.', f'Con {hech("vuelo_viento")} y {hech("alas_fenix")}, al ir deprisa el cuerpo se tumba como con los élitros. Es solo la postura: no cambia cómo se vuela.'))}
{sec('Grados', cuadro(['Grado', 'Reino', 'Cómo se consiguen'], [('I', '1', 'Al descifrar la runa, o al ganar una afinidad'), ('II', '2', 'Nodos «Segundo grado» de cada afinidad y «Unión» de las fusiones'), ('III', '3', 'Nodos «Tercer grado» y «Culmen»'), ('VI', '6', 'Nodo «Definitiva»: 1.200 de Poder y nivel 70')]) + P('Todavía no hay hechizos de grado IV ni V.'))}''',
    entrada='Un hechizo es un hueco de la barra más una tecla. Al principio basta con elegir hueco y pulsar Z.')

# --- Combate ---
CALC_DANO = f'''<div class="calc solojs" data-calc="dano"><div class="campos">
<label>Daño del hechizo <input type="number" name="base" min="0" max="100" value="5" step="0.5"></label>
<label>Inteligencia <input type="number" name="int" min="0" max="327" value="0"></label>
<label>Nodos de daño, en % <input type="number" name="nodos" min="0" max="200" value="10"></label>
<label>Dominio <input type="number" name="dominio" min="0" max="100" value="0"></label>
<label>Reino <input type="number" name="reino" min="1" max="7" value="1"></label>
<label>Terreno <select name="terreno"><option value="0">Neutro</option><option value="0.25">Favorable</option><option value="-0.25">Opuesto</option></select></label>
<label>Rival <select name="rival"><option value="1">Sin afinidad</option><option value="1.5">Al que vences</option><option value="0.7">El que te vence</option><option value="0.6">Tu misma afinidad</option></select></label>
<label>Ojo abierto <select name="ojo"><option value="1">Ninguno u otro</option><option value="1.15">Abisal</option><option value="1.25">Eclipse</option></select></label></div>
<div class="marcas"><label><input type="checkbox" name="grimorio"> Grimorio estudiado <b>+10 %</b></label></div>
<output aria-live="polite"></output></div>'''
flecha = lambda: '<p class="ciclo">' + ' <span aria-hidden="true">→</span> '.join(af(a) for a in ('agua', 'fuego', 'viento', 'tierra', 'agua')) + '</p>'
pagina('combate', 'Daño y defensa', 'Cómo se calcula el daño de un hechizo, qué afinidad vence a cuál, terreno, críticos, PvP y curación.', f'''
{sec('La cuenta', P('<b>Daño = daño del hechizo × (1 + bonus) × ojo × ventaja × crítico × PvP</b>', 'Los bonus se suman entre sí antes de multiplicar. Todo va en puntos de vida: 2 puntos son un corazón.') + cuadro(['Bonus', 'Cuánto suma'], [
    ('Inteligencia', '1,5 % por punto'), ('Nodos de tu afinidad', 'Foco 10 %, Intensidad 15 %, Dominio 25 % y Ascensión I 30 %: 80 % en total'), ('Nodos generales', 'Calma 6 % (Espíritu), Pupila 10 % (Ojos), Armonía 12 % (cada fusión)'),
    ('Dominio de la afinidad', '0,3 % por punto, hasta 30 %'), ('Reino', '5 % por cada reino después del primero, hasta 30 %'), ('Terreno', '25 % si es favorable, −25 % si es opuesto'), ('Grimorio de esa afinidad estudiado', '10 %')])
    + eje(f'{hech("saeta_ignea")} (5), reino 2, 10 de Inteligencia, Foco y en el desierto contra un Silbo: 5 × (1 + 0,15 + 0,10 + 0,05 + 0,25) × 1,5 = {num(5 * 1.55 * 1.5, 1)}.') + CALC_DANO, 'la-cuenta')}
{sec('Quién vence a quién', flecha() + cuadro(['Tu hechizo contra', 'Daño'], [('La afinidad a la que vence', '×1,5'), ('La afinidad que le vence', '×0,7'), ('Su misma afinidad', '×0,6'), ('Todo lo demás', '×1')], (1,)) + P('Solo cuenta contra elementales y jefes. Los monstruos de Minecraft y los jugadores no tienen ventaja ni desventaja.'), 'ventajas')}
{sec('Armadura', P('El daño de los hechizos cuenta como magia de Minecraft: la armadura no lo reduce, ni la tuya ni la del rival. Sí lo reducen la Resistencia, el encantamiento Protección y la runa Algiz.', 'Las bolas y esferas de los elementales y los jefes también son magia. Sus golpes cuerpo a cuerpo, no.'))}
{sec('Críticos', P('Cada punto de Percepción da un 0,8 % de probabilidad de que un golpe mágico haga un 60 % más de daño. Los hechizos que pegan varias veces tiran en cada golpe.'))}
{sec('Varios golpes seguidos', P('Minecraft deja medio segundo de protección después de cada golpe: en ese tiempo, otro golpe igual o más flojo no quita nada, y uno más fuerte solo quita la diferencia. El mod no se salta esa regla.', f'Por eso los hechizos que lanzan varios proyectiles casi juntos, como {hech("lanza_solar")} o {hech("colmillo_marea")}, rinden más repartidos entre varios enemigos que contra uno solo. Las zonas que pegan cada medio segundo sí cuentan enteras.'))}
{sec('Fuego', P('Arder quita 1 de vida por segundo, aparte del daño del hechizo. No afecta al Ascua errante ni al Coloso de la Fragua, y el agua lo apaga.'))}
{sec('Curación', P('Cura final = cura × (1 + bonus). El bonus es un 1 % por punto de Espíritu, un 5 % por reino después del primero y un 15 % con Voz que cura.', 'La Regeneración y la Absorción que dan algunos hechizos son las de Minecraft y no crecen.'))}
{sec('Contra otros jugadores (PvP)', lista(['El PvP mágico está activado de serie. Se quita en los ajustes del mundo.', 'Los dos tenéis que ser del reino 2 o más. Por debajo, ni das ni recibes.', 'El daño se multiplica por 0,6.', 'Las curas y mejoras de grupo alcanzan a cualquier jugador que esté cerca, también a tus rivales, y a tus mascotas domadas.', 'Tus hechizos nunca dañan a tus mascotas.']) + P('El PvP todavía no se ha probado con varios jugadores.'), 'pvp')}
{sec('Defenderte', lista([f'Escudos: {hech("burbuja_protectora")} absorbe 8 y {hech("coraza_monte")}, 12.', f'Contra flechas y proyectiles mágicos: {hech("barrera_viento")} y {hech("ojo_calma")} los devuelven.', 'Runa Algiz en las cuatro piezas de armadura: 28 % menos de daño.', 'Fibra (+4 de vida) y Hueso de hierro (+10), en el árbol Cuerpo. Piel dura da 4 de armadura, que solo vale contra golpes y flechas.', 'Absorción vital en el peto: te cura el 5 % del daño mágico que haces, por nivel.']))}''',
    entrada='El número de la ficha de un hechizo es la base. Lo que quita de verdad depende de ti, del sitio y del rival.')

# --- Recursos ---
pagina('recursos', 'Maná, estamina y esencia', 'Cuánto maná, estamina y esencia tienes, de dónde sale el máximo, cómo se recuperan y qué los gasta.', f'''
{sec('Los tres', cuadro(['', 'Maná', 'Estamina', 'Esencia'], [('Al empezar', '100', '100', 'no hay hasta el reino 3'), ('Se llena sola en', '60 s', '15 s', 'nunca'), ('Meditando', '15 s', 'menos de 4 s', '1,5 por segundo × multiplicador'), ('La gastan', 'hechizos, ojos, paso de sombra, viaje, altar y Velo', 'impulso, saltos en el aire y viaje', 'hechizos de fusión, desde el reino 3'), ('Al morir', 'a cero', 'a cero', 'se queda como estaba')]) + P('El tiempo de llenado no cambia al crecer el máximo: con más maná recuperas más por segundo.'))}
{sec('Subir el máximo', cuadro(['Por', 'Maná', 'Estamina'], [('Cada nivel', '+3', '+1'), ('Cada reino', '+40', '0'), ('Punto de Inteligencia', '+4', '0'), ('Punto de Agilidad', '0', '+2'), ('Punto de Vitalidad', '0', '+1'), ('Nodos', 'Canal +25, Canal ancho +60 y Canal maestro +150 (Meridianos)', 'Pulmón +50 (Cuerpo)')]) + eje(f'Nivel 35, reino 4, 40 puntos en Inteligencia y los tres canales: 100 + 102 + 120 + 160 + 235 = {100 + 102 + 120 + 160 + 235} de maná.'))}
{sec('Recuperarlos antes', lista(['Meditar los llena 4 veces más rápido.', 'Cada punto de Espíritu acelera la regeneración un 2 %; Pulso (Meridianos) y Silencio (Meditación), un 15 % cada uno.', 'Subir de nivel y romper un reino los llenan del todo.', 'Un <a href="objetos.html#cristal-de-mana">cristal de maná</a> cargado da hasta 200 de golpe.', f'{hech("aliento_fresco")} devuelve 30 de estamina.']))}
{sec('Esencia', P('Aparece en el reino 3 como una barra dorada. El máximo es 50, más 25 por cada reino siguiente y otros 50 con Pozo de esencia (Meridianos).', 'Solo se recupera meditando o en el Mundo Interior. Romper un reino la llena.', 'La gastan los hechizos de fusión: 10 los de grado II y 20 los de grado III. En el reino 2, sin esencia todavía, los de grado II solo cuestan maná.') + cuadro(['Hechizo', 'Esencia', 'Maná'], [(hech(h['id']), num(h['coste_esencia']), num(h['coste_mana'])) for h in HECHIZOS if h.get('coste_esencia')], (1, 2)))}''',
    entrada='Tres barras. Dos se llenan solas y la tercera, solo meditando.')

# --- Reinos ---
STATS = [(TXT[f'{C}stat.{i}'], TXT[f'{C}stat.{i}.desc'], q) for i, q in enumerate(['Si peleas con espada además de con magia.', 'Para moverte más y encadenar impulsos.', 'Medio corazón cada 2 puntos.', 'La que más sube el daño de los hechizos.', 'Rinde más cuanto más daño haces ya.', 'Para subir antes meditando. También mejora un 1 % tus curas.'])]
pagina('reinos', 'Niveles y reinos', 'Los 100 niveles, los siete reinos con sus topes, de dónde sale la experiencia, las estadísticas y qué se pierde al morir.', f'''
{ficha([('Menú', T('J')), ('Niveles', '100'), ('Reinos', '7'), ('Por nivel', '3 puntos, 3 de maná, 1 de estamina')])}
{sec('Los siete reinos', cuadro(['Reino', 'Rango', 'Tope', 'Experiencia', 'Maná', 'Vida', 'Daño mágico', 'Esencia'], [(f'<a href="camino.html#reino-{n}">{n}. {REINO[n]}</a>', RANGOS[n - 1] if n < 7 else 'S', TOPES[n], num(xp_reino(n), 0), f'+{40 * (n - 1)}' if n > 1 else '0', f'+{2 * (n - 1)}' if n > 1 else '0', f'+{5 * (n - 1)} %' if n > 1 else '0', 50 + 25 * (n - 3) if n > 2 else 'no') for n in range(1, 8)], (2, 3, 4, 5, 6, 7)) + P('«Experiencia» es la que hace falta para recorrer el reino entero. Maná, vida y daño son lo que suma tu reino respecto al primero.', 'Cada reino tiene cuatro etapas: inicial, media, tardía y cumbre. Solo indican por dónde vas.'))}
{sec('Romper la barrera', P('Al llegar al tope de tu reino la experiencia se para. Medita con lo que pide el siguiente y empieza la ruptura; se comprueba cada 3 segundos. El objeto se gasta al empezar, salga bien o mal. Vale un núcleo de rango mayor: se usa siempre el más bajo que sirva.') + cuadro(['Para llegar a', 'Llevas', 'Qué pasa', 'Dónde'], [
    ('2. ' + REINO[2], 'Núcleo E', '8 segundos sin levantarte', 'Donde quieras, también en el Mundo Interior'), ('3. ' + REINO[3], 'Núcleo D', 'Cinco elementales D, 3 minutos', 'Fuera del Mundo Interior'), ('4. ' + REINO[4], 'Núcleo C', 'Diez rayos que hay que esquivar', 'Fuera del Mundo Interior'),
    ('5. ' + REINO[5], 'Núcleo B', '8 segundos sin levantarte', 'En el Velo Astral'), ('6. ' + REINO[6], 'Fragmento de Ascensión, y haber vencido a los dos jefes', '8 segundos sin levantarte', 'Donde quieras'), ('7. ' + REINO[7], 'Núcleo S, y una Ascensión hecha', '8 segundos sin levantarte', 'Donde quieras')])
    + P('Al superarla ganas 5 puntos de estadística y se te llenan la vida, el maná, la estamina y la esencia. El detalle de cada una está en <a href="camino.html">Qué hacer en cada reino</a>.'), 'rupturas')}
{sec('De dónde sale la experiencia', cuadro(['Qué haces', 'Cuánto da'], [('Matar un monstruo', '4 por punto de vida máxima. Un zombi (20) da 80'), ('Matar un animal', '0,8 por punto. Una vaca (10) da 8'), ('Matar un <a href="criaturas.html">elemental</a>', 'Lo mismo, por 1,5 y por su rango (E = 1, S = 6)'), ('Matar un <a href="jefes.html">jefe</a>', '3.840 el Coloso, 3.120 la Dama'), ('Cerrar una <a href="brechas.html">Brecha</a>', '150 × rango²: de 150 en una E a 5.400 en una S'), ('<a href="meditar.html">Meditar</a>', '3 + nivel ÷ 2 cada segundo, por el multiplicador')])
    + P('Todo se multiplica por tu talento (de 0,8 a 1,5) y por el ajuste del mundo. La experiencia de una muerte es solo para quien da el último golpe; la de una Brecha, para todos los que estén a 48 bloques.', 'Desde el reino 4, lo que no tiene afinidad da el 10 %.', f'Un nivel n pide 100 × n<sup>1,8</sup>: {num(xp(1), 0)} en el 1, {num(xp(10), 0)} en el 10, {num(xp(50), 0)} en el 50 y {num(xp(99), 0)} en el 99.'), 'experiencia')}
{sec('Estadísticas', cuadro(['Estadística', 'Cada punto da', 'Para qué'], STATS) + P(f'Al llegar al nivel 100 habrás repartido {99 * 3 + 6 * 5} puntos: 3 por nivel y 5 por reino. No hay tope por estadística y no se pueden devolver.'))}
{sec('Si mueres', def_([('Pierdes', 'La experiencia del nivel en curso, el Poder que no hayas gastado en ningún árbol, y el maná y la estamina, que vuelven a cero.'), ('Conservas', 'Nivel, reino, estadísticas, nodos, hechizos, dominio, ojos y Ascensiones.'), ('Fallas', 'La ruptura que tuvieras a medias.')]) + P('Gasta el Poder antes de ir a por un jefe.'), 'morir')}''',
    entrada='Subes niveles hasta el tope de tu reino, rompes la barrera y sigues.')

# --- Poder ---
tot = {a['id']: sum(n['coste'] for n in a['nodos']) for a in ARBOLES}
pagina('poder', 'Poder y dominio', 'Qué es el Poder, cómo se gana en cada árbol, cuánto cuesta completarlos y qué hace el dominio.', f'''
{ficha([('Se gasta en', '<a href="arboles.html">nodos</a>'), ('Dónde se compra', 'meditando o en el Mundo Interior'), ('Si mueres', 'pierdes el que no hayas gastado')])}
{sec('Cada árbol tiene el suyo', P('El Poder de Fuego solo compra nodos de Fuego, y el de Cuerpo solo de Cuerpo. Está arriba a la derecha al abrir cada pestaña del menú de cultivo. Solo salen las pestañas de los árboles a los que tienes acceso.', 'Un nodo pide además un nivel, un reino y los nodos anteriores. En el menú, lo que cumples sale en verde y lo que no, en rojo. El borde dorado marca los que ya puedes comprar.'))}
{sec('Cómo se gana', cuadro(['Árbol', 'Meditando, por segundo', 'Peleando'], [('Cada una de tus afinidades', '1', '35 % del daño que hagas con ella, contando 40 como mucho por golpe'), ('Espíritu y Meridianos', '0,6', 'Una cuarta parte de eso, cada uno'), ('Fusiones que tengas abiertas', '0,6', 'Un 30 % de eso, con cualquiera de sus dos afinidades'), ('Cuerpo', '0,6', '40 % del daño cuerpo a cuerpo a monstruos (20 como mucho), y 1,5 por impulso'), ('Meditación', '0,6', 'nada'), ('Ojos', '0,6 si tienes un ojo', 'nada')])
    + P('Lo de meditar se multiplica por el <a href="meditar.html#multiplicador">multiplicador</a> y el bonus.', 'Peleando solo cuentan monstruos y jugadores. Pegar muchas veces al mismo rinde menos: el segundo golpe da un 71 %, el cuarto la mitad y el noveno un tercio. Se reinicia cada 10 segundos.')
    + eje('Un hechizo de 10 de daño a un zombi da 3,5 de Poder de su afinidad la primera vez, y 0,9 de Espíritu y de Meridianos.'))}
{sec('Cuánto cuesta completarlos', cuadro(['Árbol', 'Nodos', 'Poder', 'Solo meditando a ×2'], [(('Cada afinidad' if a['id'] == 'fuego' else 'Cada fusión' if a['id'] == 'vapor' else a['nombre']), len(a['nodos']), num(tot[a['id']]), dura(tot[a['id']] / (2 if a['id'] == 'fuego' else 1.2))) for a in ARBOLES if a['id'] in ('fuego', 'vapor', 'cuerpo', 'espiritu', 'meridianos', 'meditacion', 'ojos')], (1, 2, 3)))}
{sec('Dominio', P('Es otra cosa: mide cuánto has usado una afinidad, de 0 a 100. Sube 0,12 con cada golpe a un monstruo o jugador, así que el máximo son unos 830 golpes. Cada punto suma un 0,3 % de daño a esa afinidad.', 'No se gasta ni se pierde al morir. Lo ves en «Resumen», al lado de cada afinidad.'))}''',
    entrada='El nivel te deja comprar; el Poder es con lo que pagas.')

# --- Afinidades ---
pagina('afinidades', 'Afinidades', 'Cómo se consiguen la segunda y la tercera afinidad, qué parte del árbol abre cada una y qué fusiones dan.', f'''
{sec('Lo que te da cada una', P('Es tuyo desde que descifras la runa, siempre y sin gastar maná. Una afinidad al 60 % da el 60 %.') + cuadro(['Afinidad', 'Siempre activo'], [
    (af('fuego'), 'Las llamas no te hacen daño y la lava, la mitad'), (af('agua'), 'Nadas un 60 % más rápido'),
    (af('tierra'), 'Corres un 20 % más y saltas más alto mientras pisas tierra, césped, arena, grava o piedra natural'), (af('viento'), 'Corres un 20 % más y saltas más alto en cualquier suelo')])
    + P('Viento y Tierra se suman si tienes las dos.'), 'dones')}
{sec('Las cuatro', cuadro(['Afinidad', 'Se mueve con', 'Vence a', 'Pierde contra', 'Su estilo'], [(af(a), hech(m), af(VENCE[a]), af(VENCIDA[a]), t) for a, m, t in [
    ('fuego', 'propulsion_ignea', 'Quema. Casi todos sus ataques dejan ardiendo.'), ('agua', 'chorro_presion', 'Mueve al rival y cura de más formas.'), ('tierra', 'roca_flotante', 'Aguanta. Muros, cúpula y la cura instantánea más grande de grado I.'), ('viento', 'vuelo_viento', 'Controla. Aparta, desvía proyectiles y vuela libre.')]]))}
{sec('Conseguir otra', def_([
    ('Al despertar', 'Un 25 % de tener segunda afinidad. La aprendes a la vez que la principal, al 60 %. Fuego y Agua pueden salir con las otras tres; Tierra, con Agua o Fuego; Viento, con Agua o Fuego.'),
    ('Con un grimorio', 'Cualquiera, al 100 %. Se estudia meditando con él en la mano secundaria: 300 segundos el primero, 600 el segundo y 1.200 el tercero, divididos por tu multiplicador. Si ya la tenías al 60 %, la sube al 100 %.'),
    ('Con una Ascensión', 'La primera deja la segunda afinidad al 60 %, o al 100 % si ya la tenías. La segunda Ascensión sube la tercera al 60 %. Está en <a href="ascension.html">Ascensión</a>.')]) + P('Al ganar una afinidad nueva aprendes tres hechizos de grado I: el de movilidad y dos al azar.'))}
{sec('Qué significa el tanto por ciento', P('Es la parte del árbol que puedes comprar. Con el 60 %, 7 de sus 11 nodos, los que tú elijas. Los hechizos que ya tienes funcionan igual con un 60 que con un 100.', 'Una afinidad «revelada» al 0 % no abre nada todavía.'))}
{sec('Fusiones', cuadro(['Fusión', 'Necesita', 'Hechizos'], [(f'<a href="fusiones.html#{f}">{n}</a>', f'{af(a)} y {af(b)}', ' y '.join(hech(h['id']) for h in sorted(HECHIZOS, key=lambda h: h['grado']) if h.get('fusion') == f)) for f, (n, a, b) in FUSIONES.items()]) + P('El árbol de una fusión se abre en cuanto tienes las dos afinidades, aunque una esté al 60 %. Tierra y Viento no tienen fusión.'))}''',
    entrada='Empiezas con una. Se puede llegar a tener las cuatro.')

# --- Ascensión ---
pagina('ascension', 'Ascensión', 'Requisitos, preparación del altar, ritual y recompensas de las dos Ascensiones.', f'''
{sec('Qué pide', cuadro(['', 'Primera', 'Segunda'], [('Nivel', '40', '60'), ('Fragmentos de Ascensión', '2', '4'), ('Bloques de amatista', '8', '8'), ('Maná', '95 % o más', '95 % o más'), ('Reino', '4, por el nivel', '5, por el nivel')]) + P('Los Fragmentos los sueltan los <a href="jefes.html">jefes</a>, 1 o 2 cada vez.'))}
{sec('El ritual', orden(['<h3>Monta el sitio</h3><p>Un altar de runas con 8 bloques de amatista (los de Minecraft: 4 fragmentos cada uno, 32 en total) a 3 bloques como mucho, a la altura del altar o uno por debajo. Puedes ponerlos en el suelo.</p>', '<h3>Ciérralo</h3><p>Un solo golpe lo estropea. Rodéalo con un muro y techo, y limpia los alrededores.</p>', '<h3>Llena el maná</h3><p>Medita al lado del altar.</p>', '<h3>Clic en el altar con la mano principal vacía</h3><p>Se dibujan cuatro círculos y empieza la cuenta.</p>', '<h3>Espera 20 segundos</h3><p>Puedes moverte, pero sin alejarte más de 4,5 bloques del altar.</p>']) + P('Si te dañan o te alejas, pierdes todo el maná y la mitad de los Fragmentos: 1 en la primera y 2 en la segunda. Si sale bien, se gastan todos los que pide y el maná.'))}
{sec('Qué te da', cuadro(['', 'Primera', 'Segunda'], [('Segunda afinidad', 'Al 60 %. Si ya la tenías al 60 %, al 100 %', 'Al 100 %'), ('Tercera afinidad', 'Revelada, sin nodos', 'Al 60 %'), ('Nodo de tu afinidad', 'Ascensión I: +30 % de daño (400 de Poder)', 'Ascensión II: −20 % de enfriamiento (600 de Poder)'), ('Reino', 'Permite romper la barrera del 7', 'nada más')])
    + P('Si llegas a la primera sin segunda afinidad, no se tira al azar: te toca la primera que te falte en este orden: Fuego, Agua, Tierra, Viento.', 'No sube de nivel ni de reino. No hay una tercera.'))}''',
    entrada='Un ritual que abre más parte de tus árboles. Se puede hacer dos veces.')

# --- Mundo Interior ---
SUELO = {'fuego': 'piedra negra y magma', 'agua': 'arena y prismarina', 'tierra': 'hierba y musgo', 'viento': 'nieve y lana blanca'}
pagina('mundo-interior', 'Mundo Interior', 'Cómo entrar en tu isla, qué puedes hacer dentro, qué le pasa a tu cuerpo y cómo volver.', f'''
{ficha([('Entrar', f'{T("M")} y luego {T("N")}'), ('Volver', T('N')), ('Desde', 'que descifras tu runa'), ('Cuesta', 'nada')])}
{sec('Para qué sirve', P('Dentro sigues ganando experiencia, Poder, esencia, estudio de grimorio y carga de cristales igual que sentado, pero te puedes mover, volar, lanzar hechizos y comprar nodos sin estar quieto.', f'Hay una diferencia: el maná y la estamina se regeneran a ritmo normal. Si lo que quieres es llenarte, quédate sentado con {T("M")}.'))}
{sec('Tu cuerpo se queda fuera', P('Queda agachado en el sitio, con tu nombre, y cualquiera lo puede golpear. Al primer golpe vuelves de inmediato y recibes ese daño.', 'Guardia quieta y Centinela del cuerpo lo reducen un 80 % entre las dos. Lo mejor es encerrarlo antes de entrar.', 'El <a href="meditar.html#multiplicador">multiplicador</a> es el del sitio donde está tu cuerpo, no el de la isla.'))}
{sec('La isla', P('Es solo tuya, en mitad de un mar poco profundo. Mide 8 bloques de radio en el reino 1 y crece 2 por reino, hasta 20. Gana un pilar rúnico con cada reino y un trozo de suelo por cada afinidad que tengas.') + cuadro(['Afinidad', 'Suelo'], [(af(a), SUELO[a]) for a in AF]) + P('Cuando cambia tu reino, tus afinidades o tus Ascensiones, la isla se vuelve a dibujar al entrar. No construyas ni guardes nada en ella.'))}
{sec('Qué no se puede hacer dentro', lista(['Las rupturas a los reinos 3, 4 y 5. Las de los reinos 2, 6 y 7 sí.', 'El Viaje del Viento.', 'Descifrar la runa: para entrar ya tienes que saberla.']))}''',
    entrada='Una isla a la que entra tu conciencia mientras meditas. Tu cuerpo espera donde lo dejaste.')

# --- Moverse ---
viaje = [(n, 400 + 250 * n) for n in range(2, 8)]
pagina('moverse', 'Moverse', 'Impulso, saltos en el aire, paso de sombra, Viaje del Viento y los hechizos de movilidad, con su coste y su alcance.', f'''
{sec('Todo junto', cuadro(['', 'Tecla', 'Gasta', 'Desde'], [('<a href="#impulso">Impulso</a>', T('R'), '22 de estamina', 'el principio'), ('<a href="#salto-en-el-aire">Salto en el aire</a>', T('Espacio'), '14 de estamina', 'nodo de Cuerpo, nivel 10'), ('<a href="#paso-de-sombra">Paso de sombra</a>', T('B'), '25 de maná', 'reino 3'), ('<a href="#viaje-del-viento">Viaje del Viento</a>', T('U'), 'maná y estamina por bloque', 'reino 2'), ('<a href="#hechizos-de-movilidad">Hechizo de movilidad</a>', 'el de su hueco', 'maná', 'que descifras tu runa')]))}
{sec('Impulso', P('Te lanza hacia donde te estés moviendo: adelante, atrás, a un lado o en diagonal. Quieto, sales hacia donde miras. Funciona también en el aire.', 'Una carga, que vuelve en 2 segundos. Con Segundo impulso (árbol Cuerpo, 50 de Poder, nivel 6) tienes dos, y vuelven de una en una.', 'Con 100 de estamina son cuatro impulsos seguidos, y la barra se llena en 15 segundos.'))}
{sec('Salto en el aire', P(f'Pulsa {T("Espacio")} otra vez después de saltar. Cada salto borra la caída que llevaras, así que uno justo antes de tocar el suelo te salva.', 'Son dos nodos del árbol Cuerpo: Salto en el aire (nivel 10, 90 de Poder) y Otro salto en el aire (nivel 25, 200 de Poder). Con los dos, tres saltos contando el normal. No funciona en el agua ni en escaleras.'))}
{sec('Paso de sombra', P('Apunta a la cara de un bloque que esté en sombra y apareces pegado a ella. Tiene que estar a 28 bloques o menos, con luz 7 o menos y sitio para ti.', 'No tiene enfriamiento: solo te frena el maná. Al aparecer se anula la caída. De día y a cielo abierto casi nada vale; de noche, en cuevas y en interiores sin luz, casi todo.'))}
{sec('Viaje del Viento', ficha([('Maná', '0,12 por bloque'), ('Subir', '0,4 más por bloque de desnivel'), ('Estamina', '0,05 por bloque'), ('Con Viajero', '25 % menos')]) + orden([f'Pulsa {T("U")}. El mapa enseña solo los chunks que tienes cargados; la rueda cambia la escala.', 'Haz clic en el destino. La línea es blanca hasta donde te llega el maná y la estamina, y roja después. Abajo sale el coste sin contar subidas.', 'Pulsa «Viajar». Avanzas en saltos de 32 bloques, casi tres por segundo, a 11 bloques sobre el suelo.'])
    + cuadro(['Reino', 'Distancia máxima', 'Maná que cuesta', 'Estamina'], [(n, f'{num(d)} bloques', num(d * .12, 0), num(d * .05, 0)) for n, d in viaje], (1, 2, 3))
    + P('Si te quedas sin maná por el camino, o te golpean, el viaje se corta ahí y tienes 4 segundos de caída lenta. Al llegar, 2 segundos.', 'No funciona dentro del Mundo Interior ni en los 10 segundos siguientes a un golpe, dado o recibido.'))}
{sec('Hechizos de movilidad', cuadro(['Hechizo', 'Afinidad', 'Cuesta', 'Cómo es'], [
    (hech('propulsion_ignea'), af('fuego'), '8 cada vez', 'Un empujón hacia donde miras cada 0,6 s. 4 s sin daño por caída'), (hech('chorro_presion'), af('agua'), '9 cada vez', 'Más fuerte, cada 0,8 s. 3 s sin daño por caída. En el agua, 8 s de Gracia del delfín'),
    (hech('roca_flotante'), af('tierra'), '10 y 3 por segundo', 'Vuelo lento, a algo más de la mitad de la velocidad normal'), (hech('vuelo_viento'), af('viento'), '10 y 4 por segundo', 'Vuelo a la velocidad del modo creativo'), (hech('alas_fenix'), af('fuego'), '14 y 6 por segundo', 'Grado II. Un 20 % más rápido que el de Viento')])
    + eje('Con 100 de maná, Vuelo del viento dura 90 ÷ (4 − 1,67) = 39 segundos, porque mientras vuelas sigues regenerando.'))}''',
    entrada='Cinco formas de llegar antes, de la que gasta estamina a la que cruza medio mapa.')

# --- Ojos ---
oj = lambda k: TXT[f'{C}ojo.{k}']
pagina('ojos', 'Ojos místicos', 'Los seis ojos místicos: qué hacen, cuánto maná gastan, cómo se consiguen y cómo se abaratan.', f'''
{ficha([('Abrir y cerrar', T('H')), ('Cambiar', T('Y')), ('Desde', 'reino 3'), ('Gasta', '3 a 5 de maná por segundo')])}
{sec('Los seis', cuadro(['Ojo', 'Maná por segundo', 'Qué hace'], [
    (oj('ambar'), 3, 'Ves el brillo de los seres vivos a través de las paredes, hasta 40 bloques. Visión nocturna. Un 25 % de esquivar cualquier golpe de una criatura o jugador.'),
    (oj('espejo'), 4, 'Copias el hechizo que veas lanzar a menos de 24 bloques y lo tienes 60 segundos en tu primer hueco libre. Funciona con jugadores y con los elementales: el Ascua errante te da Saeta ígnea y la Ondina, Esfera de agua. Sigue pidiendo el reino de su grado.'),
    (oj('abisal'), 5, 'Cada segundo atrae y frena (Lentitud II) a los enemigos a 9 bloques. +15 % de daño mágico.'),
    (oj('niebla'), 5, 'Eres invisible. Cada segundo, un 30 % de que un monstruo que te persigue te pierda.'),
    (oj('eclipse'), 5, 'Debilidad I a los enemigos de tu radio y Wither I a los que estén a 8 bloques. +25 % de daño mágico.'),
    (oj('velada'), 0, 'La pantalla se oscurece y solo ves brillar lo que tiene maná, también tras las paredes: elementales, jefes, hechizos y jugadores. Visión nocturna.')], (1,), ids=['ambar', 'espejo', 'abisal', 'niebla', 'eclipse', 'velada']) + P('El radio de Niebla y Eclipse es de 12 bloques más 2 por reino: 18 en el reino 3 y 26 en el 7.'))}
{sec('Conseguir uno', def_([('Al descifrar la runa', 'Un 5 %. Te toca uno de los cinco al azar. La Mirada Velada es un 0,1 % aparte.'), ('Al cerrar una Brecha', 'Un 4 % si es de rango D o más. La tirada es para cada jugador que esté a 48 bloques. Si te sale uno que ya tienes, no pasa nada.')]) + P('Hasta el reino 3 están dormidos y el mensaje no te dice cuál es. La Mirada Velada funciona desde el principio.'))}
{sec('Gastar menos', P('Gasto = base × (1 − experiencia del ojo) × (1 − nodos).') + def_([('Usarlo', 'Baja hasta un 60 %, poco a poco, tras 100 minutos con un ojo abierto. La cuenta es la misma para todos tus ojos.'), ('Árbol Ojos', 'Párpado 15 %, Iris 20 % y Mirada 25 %: 60 % en total.')]) + eje('Ojo Eclipse con todo al máximo: 5 × 0,4 × 0,4 = 0,8 de maná por segundo, menos de lo que regeneras.') + P('De serie regeneras 1,67 de maná por segundo con 100 de máximo, así que un ojo de 5 te dura medio minuto si no lanzas nada.'))}''',
    entrada='Poca gente nace con uno. Los demás los ganan cerrando Brechas.')
for k, t in (('ambar', 'Ver tras las paredes y esquivar'), ('espejo', 'Copiar hechizos'), ('abisal', 'Atraer enemigos'), ('niebla', 'Invisibilidad'), ('eclipse', 'Debilitar y más daño'), ('velada', 'Ver el maná')):
    EXTRA.append((oj(k), f'ojos.html#{k}', 'Ojo', t))
