"""Criaturas, jefes, Brechas, estructuras, lugares, objetos, runas, arcanista, ajustes y hoja de ruta."""
from .base import *
from .mecanicas import DONDE
from .hechizos import def_plana

ent = lambda i: TXT[f'entity.{C}{i}']
VID = {'fuego': (22, 4), 'agua': (22, 4), 'tierra': (34, 6), 'viento': (16, 4), 'rayo': (18, 4)}
kv, kd = (lambda r: 1 + .55 * (r - 1)), (lambda r: 1 + .35 * (r - 1))
COMO = {
    'fuego': ('Dispara desde lejos (14 bloques) cada 2,25 s una bola que te prende 3 s.', 'El agua y la lluvia le quitan 1,5 por segundo. Es inmune al fuego.', 'polvo de blaze'),
    'agua': ('Dispara desde lejos cada 2,25 s una esfera que te empuja.', 'En el agua o bajo la lluvia se cura 1 por segundo: pelea en seco. No se ahoga.', 'cristales de prismarina'),
    'tierra': ('Lento, con armadura 8 y casi sin retroceso. Si te da, Lentitud II durante 2 s.', 'Va andando y no dispara: mantén la distancia.', 'bolas de arcilla'),
    'viento': ('El más rápido. Cada golpe te lanza hacia arriba y hacia atrás.', 'Tiene poca vida. No recibe daño por caída, así que levantarlo no sirve.', 'plumas'),
    'rayo': ('Dispara desde lejos (14 bloques) cada 2,25 s una chispa que va recta.', 'Los rayos no le hacen nada. Tiene poca vida: acércate y remátalo.', 'lingotes de cobre')}
rg = lambda f: [f(r) for r in range(1, 7)]
pagina('criaturas', 'Elementales', 'Los cinco elementales: cómo atacan, vida y daño por rango, dónde salen, debilidades y botín.', f'''
{sec('Los cinco', ''.join(f'<article class="bicho" id="{a}"><h3>{ent("elemental_" + a)}</h3><p>{af(a)}. {COMO[a][0]} {COMO[a][1]}</p>' + def_plana([('Usa contra él', f'{af(VENCIDA[a])}, ×1,5'), ('Evita', f'{af(VENCE[a])} (×0,7) y {af(a)} (×0,6)'), ('Dónde', DONDE[a]), ('Suelta', f'Núcleo de su rango (55 %), 1 o 2 {COMO[a][2]} (60 %) y 1 o 2 fragmentos de amatista (35 %)')]) + '</article>' for a in AF))}
{sec('Vida, daño y experiencia por rango', cuadro(['', *RANGOS], [(f'{ent("elemental_" + a)}, vida', *(num(VID[a][0] * k, 1) for k in rg(kv))) for a in AF] + [(f'{ent("elemental_" + a)}, daño', *(num(VID[a][1] * k, 1) for k in rg(kd))) for a in AF] + [(f'{ent("elemental_" + a)}, experiencia', *(num(VID[a][0] * kv(r) * 6 * r, 0) for r in range(1, 7))) for a in AF], tuple(range(1, 7))) + P('La experiencia es antes de tu talento.'), 'rangos')}
{sec('De qué rango salen', cuadro(['Rango', 'Desde el centro del mundo'], [(l, 'desde 0 bloques' if not i else f'desde {num(1500 * i)} bloques') for i, l in enumerate(RANGOS)]) + P('Cuenta la distancia al punto X 0, Z 0 de cada dimensión. Uno de cada ocho sale con un rango más. En el Velo Astral son de rango B como mínimo.', 'Salen en su terreno, en la oscuridad, como cualquier monstruo; en el Velo, a cualquier hora. También aparecen al entrar en las salas de las <a href="estructuras.html">estructuras</a>, con el rango de tu reino. En pacífico no hay.'), 'distancia')}
{sec('Que cuente', P('El núcleo solo cae si lo mata un jugador, y la experiencia es para quien da el último golpe.'))}''',
    entrada='Monstruos con afinidad. Sueltan núcleos, que es lo que se gasta para romper reinos.')
for a in AF:
    EXTRA.append((ent('elemental_' + a), f'criaturas.html#{a}', 'Criatura', COMO[a][0]))

pagina('jefes', 'Jefes', 'El Coloso de la Fragua y la Dama de la Marea: dónde salen, sus ataques, cómo esquivarlos y qué sueltan.', f'''
{sec('Dónde encontrarlos', P('No salen sueltos por el mundo. Son la última oleada de una <a href="brechas.html">Brecha</a> de rango C o más: el Coloso, si la Brecha es de Fuego o Viento; la Dama, si es de Agua, Tierra o Rayo.', 'También esperan en la sala de jefe de las <a href="estructuras.html">estructuras</a> que la tienen: el Coloso, en las de estilo de Fuego o Tierra; la Dama, en las de Agua, Viento o Rayo. Sale la primera vez que alguien entra, y no vuelve.', 'Con una llave de Brecha los llamas tú desde el reino 3. La afinidad de la Brecha es al azar entre las cinco, así que la Dama sale tres veces de cada cinco. No cambian de fuerza con el rango.'))}
{sec(ent('coloso_brasa'), ficha([('Vida', '320'), ('Daño', '14'), ('Armadura', '10'), ('Afinidad', af('fuego'))]) + cuadro(['Ataque', 'Cuándo', 'Daño', 'Cómo evitarlo'], [
    ('Golpe al suelo', 'Estás a menos de 7 bloques', '11,2 y te lanza', 'Salta justo cuando baja el puño, medio segundo después del gesto. En el aire no te da'), ('Tres bolas de fuego', 'Estás a 7 bloques o más, uno de cada tres ataques', '8,4 cada una, y fuego 3 s', 'Muévete de lado: salen en abanico de 28°'), ('Lluvia de 8 brasas', 'Uno de cada tres ataques de cerca, dos de cada tres de lejos', '9,8 cada una', 'Un círculo marca cada una un segundo antes. No te pares')])
    + P(f'Usa {af("agua")}. Es inmune al fuego. Si te toca, pega 14 además de sus ataques.'), 'coloso')}
{sec(ent('dama_marea'), ficha([('Vida', '260'), ('Daño', '9'), ('Armadura', '4'), ('Afinidad', af('agua'))]) + cuadro(['Ataque', 'Cuándo', 'Daño', 'Cómo evitarlo'], [
    ('Cinco esferas', 'Estás a más de 6 bloques', '5,4 cada una, y empujan', 'Salen en abanico de 50°: de lejos hay hueco entre ellas'), ('Seis géiseres', 'Uno de cada tres ataques', '8,1 cada uno', 'Sal del círculo antes de un segundo'), ('Onda', 'Estás a menos de 6 bloques', '5,8 y te lanza', 'Salta')])
    + P(f'Usa {af("rayo")}. En el agua o bajo la lluvia se cura 2 por segundo: abre la llave en seco y con buen tiempo. Si te toca, pega 9 además de sus ataques.'), 'dama')}
{sec('A media vida', P('Los dos rugen, la barra se pone morada y cambian: van un 30 % más rápido, atacan cada 2,5 segundos en vez de cada 4 y lanzan más. El Coloso pasa a 5 bolas y 14 brasas; la Dama, a 7 esferas y 10 géiseres.'))}
{sec('Qué sueltan', cuadro(['Objeto', 'Cantidad', 'Cuándo'], [('<a href="objetos.html#nucleos">Núcleo A</a>', '1 o 2', 'siempre'), ('<a href="objetos.html#fragmento-de-ascension">Fragmento de Ascensión</a>', '1 o 2', 'siempre'), ('<a href="runas.html#grimorios">Grimorio</a>', '1', 'siempre. No se repite ninguno hasta que te han salido los cinco'), ('Diamantes', '2 a 5', 'siempre'), ('Fragmentos de amatista', '6 a 14', 'siempre'), ('<a href="objetos.html#piedra-del-renacer">Piedra del Renacer</a>', '1', '2 % por jefe. Desde el 21 sin que salga sube un 4 % cada vez, y el 40 la da seguro')])
    + P('El grimorio, la piedra y la experiencia dependen de quien da el último golpe, y a él se le cuenta el jefe para la <a href="camino.html#reino-5">barrera del reino 6</a>.'))}''',
    entrada='Hay dos, y salen al final de las Brechas grandes y en el fondo de algunas estructuras.')
EXTRA += [(ent('coloso_brasa'), 'jefes.html#coloso', 'Jefe', 'Ataques, vida y botín'), (ent('dama_marea'), 'jefes.html#dama', 'Jefe', 'Ataques, vida y botín')]


def oleadas(r):
    n = 2 + r // 2
    return ', '.join('jefe' if r >= 3 and o == n else str(2 + o + r // 2) for o in range(1, n + 1))


pagina('brechas', 'Brechas', 'Cómo se abren las Brechas, cuántas oleadas tiene cada rango, cuánto tiempo hay y qué dan al cerrarlas.', f'''
{ficha([('Tiempo', '5 minutos'), ('No te alejes', 'más de 40 bloques'), ('Con jefe', 'desde el rango C')])}
{sec('Cómo se abren', def_([('Solas', 'Cada 25 minutos de media por jugador, a 28 bloques de ti. El chat avisa del rango y la distancia. Son del rango de tu reino, uno más o uno menos.'), ('Con una llave', 'Clic derecho en un bloque con una <a href="objetos.html#llave-de-brecha">llave de Brecha</a>. Siempre del rango de tu reino, con afinidad al azar.')]) + P('No se abren solas en pacífico, ni en el Mundo Interior, ni antes de que descifres tu runa.'))}
{sec('Cada rango', cuadro(['Rango', 'Enemigos por oleada', 'Experiencia', 'Núcleos'], [(l, oleadas(r), num(150 * r * r), f'2 de rango {l}') for r, l in enumerate(RANGOS, 1)], (2,)) + P('Tres de cada cuatro son de la afinidad de la Brecha. El cuarto es de la afinidad a la que esa vence.', 'Todos salen con el rango de la Brecha, estés donde estés.'))}
{sec('Cómo se cierra', orden(['Mata la oleada entera. Tres segundos después sale la siguiente.', 'Si no hay ningún jugador a 40 bloques, no avanza, pero el tiempo sigue corriendo: es la barra morada de arriba.', 'Al acabar la última se cierra y suelta el botín donde estaba.']) + P('Si pasan los 5 minutos, se rompe: no da nada y los monstruos que queden se quedan sueltos.'))}
{sec('Qué da', lista(['2 núcleos de su rango y de 1 a 3 amatistas talladas, en el suelo.', 'La experiencia entera a cada jugador que esté a 48 bloques, haya peleado o no.', 'Un 4 % de abrirte un <a href="ojos.html">ojo místico</a>, si es de rango D o más. Se tira para cada jugador.', 'Lo que suelten los elementales y el jefe.']))}''',
    entrada='Un desgarro que suelta elementales por oleadas. Es la mejor fuente de núcleos, y la única de jefes que puedes repetir en casa.')

# --- Lugares ---
ES = [('mazmorra', 'Mazmorra', '26'), ('campamento', 'Campamento', '20'), ('torre_mago', 'Torre del mago', '18'), ('arena_elemental', 'Arena elemental', '14'), ('isla_flotante', 'Isla flotante', '12'), ('santuario', 'Santuario', '10')]
pagina('estructuras', 'Estructuras', 'Mazmorras, torres del mago, arenas, islas flotantes, santuarios y campamentos: dónde salen, qué hay en sus salas, qué jefes y qué cofres.', f'''
{sec('Qué pasa al entrar', P('Las salas están vacías hasta que entra un jugador por primera vez. Entonces aparecen los elementales que las guardan; en la sala de jefe, el jefe y dos elementales. Ocurre una sola vez por sala.', 'Su rango es el de tu reino, uno más o uno menos. En las mazmorras, menos las del Nether, sube otro por cada dos pisos que bajes.', 'Dentro no sale ningún monstruo de Minecraft. En pacífico no aparece nadie, pero los cofres están igual.'))}
{sec('Mazmorra', '<div class="fotos">' + foto('mazmorra', 'Entrada de una mazmorra en la costa', 'La entrada, en la costa.') + foto('planta', 'Un piso de mazmorra visto desde arriba, sin techo', 'Un piso sin techo: salas y pasillos.') + foto('sala_runas', 'Sala de una mazmorra del desierto', 'Una sala, en el desierto.') + foto('sala_jefe', 'Sala de jefe hundida, en las tierras baldías', 'Sala de jefe, en las tierras baldías.') + '</div>' + P('Arriba solo se ve una caseta. Debajo hay de 3 a 5 pisos, de 36 a 54 bloques de profundidad y hasta 91 de lado a lado. Cada piso tiene su escalera de subida y su escalera de bajada, y no hay salas aisladas.', 'Hay bibliotecas, forjas, criptas, prisiones, laboratorios, capillas y otras, además de salones grandes. No hay dos iguales.', 'Seis de cada diez tienen sala de jefe, siempre en el último piso. En el Nether también hay: de 2 a 4 pisos, y siete de cada diez con jefe.'))}
{sec('Torre del mago', foto('torre_mago', 'Torre del mago en la jungla') + P('De 4 a 7 plantas y entre 64 y 91 bloques de alto. En la de abajo hay un <a href="runas.html#el-altar">altar de runas</a>, que te puedes llevar con un pico. Se sube por la escalera de caracol de la torre de al lado.', 'La mitad tienen un jefe en la última planta.'))}
{sec('Arena elemental', foto('arena', 'Arena elemental en la costa') + P('Un cuenco hundido con gradas y un altar en el centro. Puede ser un nido, un coliseo o un círculo de monolitos.', 'Tres de cada cuatro tienen jefe. Es donde más hay.'))}
{sec('Isla flotante', foto('isla', 'Isla flotante con cerezos en la cumbre de una montaña') + P('A unos 55 bloques del suelo, con uno a tres islotes unidos por puentes. Tiene un templete arriba y una gruta dentro de la roca, donde está el cofre bueno.', 'Para llegar, un hechizo de vuelo, el <a href="moverse.html#viaje-del-viento">Viaje del Viento</a> o bloques. La mitad tienen jefe.'))}
{sec('Santuario', foto('santuario', 'Santuario escalonado en la jungla') + P('Una pirámide de 3 a 5 gradas con un templo y un altar de runas arriba. Hay una cámara dentro: la entrada está bajo la escalinata sur.', 'Cuatro de cada diez tienen jefe.'))}
{sec('Campamento', foto('campamento', 'Campamento con atalaya en la nieve') + P('De 3 a 5 tiendas dentro de una empalizada y una atalaya. Es el más fácil y el que más comida y hierro da. Solo un 15 % tiene jefe.'))}
{sec('Cofres', cuadro(['Cofre', 'Qué trae', 'Runa', 'Grimorio'], [
    ('Tienda de campamento', 'Comida, antorchas, flechas, hierro, carbón', '', ''), ('Atalaya de campamento', 'Lo mismo, con amatista, incienso o núcleos E', '12 %', ''), ('Pasillo de mazmorra', 'Comida y materiales, algo de amatista', '', ''), ('Sala de mazmorra', 'Amatista, incienso, núcleos E y D, cojín, cristal de maná', '25 %', '6 %'), ('Planta de torre', 'Lo mismo', '30 %', '10 %'), ('Arena', 'Lo mismo, con comida', '', ''),
    ('Templete de isla', 'Lo mismo que una sala', '40 %', ''), ('Gruta de isla', 'Además, núcleos C y B', '', '12 %'), ('Templo de santuario', 'Lo mismo que una sala', '40 %', ''), ('Cámara de santuario', 'Además, núcleos C y B', '', '15 %'), ('Sala de jefe', 'Núcleos C y B, llave de Brecha, diamantes, manzanas doradas, esmeraldas', '70 %', '40 %')], (2, 3)) + P('El jefe del campamento no guarda cofre propio: solo da lo que suelta él.'))}
{sec('Dónde buscarlas', P('Hay de media una cada 336 bloques, en cualquier bioma de tierra. Nunca salen dos encima, ni pegadas a una aldea. Cada una se hace con los materiales del sitio: hay diez estilos.') + cuadro(['Estructura', 'De cada 100 en la superficie', 'Comando para buscarla'], [(n, p, f'<code>/locate structure cronicas_despertar:{i}</code>') for i, n, p in ES] + [('Mazmorra del Nether', '', '<code>/locate structure cronicas_despertar:mazmorra_nether</code>')], (1,)) + P('En el Nether hay mazmorras y arenas. En el End y en el <a href="lugares.html#velo-astral">Velo Astral</a>, torres, arenas e islas; en el Velo, también santuarios.', 'Solo aparecen en terreno que se genere con el mod puesto. En un mundo que ya tengas, camina hasta zonas nuevas.'), 'donde-buscarlas')}''',
    entrada='Seis tipos, repartidos por todo el mundo. Es donde más grimorios y runas se encuentran.')
for i, n, p in ES:
    EXTRA.append((n, f'estructuras.html#{ancla(n)}', 'Estructura', 'Qué hay dentro y dónde sale'))
pagina('lugares', 'Lugares', 'Qué terreno favorece a cada afinidad y cómo se entra en el Velo Astral.', f'''
{sec('Terreno', P('El bioma en el que estás cambia tus hechizos. Lo ves debajo de la barra de nivel.') + cuadro(['', 'Daño', 'Coste de maná', 'Meditación'], [('▲ Favorable', '+25 %', '−15 %', '+0,5'), ('▼ Opuesto', '−25 %', '+15 %', '−0,3')]) + cuadro(['Afinidad', 'Favorable', 'Opuesto'], [(af(a), DONDE[a], f'El de {AF[VENCIDA[a]]}') for a in AF]) + P('Se mira la afinidad de cada hechizo, no la tuya: con dos afinidades, una puede ir a favor y la otra en contra en el mismo sitio.'))}
{sec('Velo Astral', ficha([('Entrar', f'botón en {tecla("J")}, Resumen'), ('Desde', 'reino 4'), ('Cuesta', '150 de maná'), ('Volver', 'gratis, con el mismo botón')]) + P('Islas flotantes bajo un cielo morado. Entras por un portal que tarda casi 2 segundos en abrirse y apareces en una isla cercana a tu posición. Al volver sales justo donde estabas.') + lista(['Meditar allí suma 2 al multiplicador: con eso llegas al máximo de ×3.', 'Los elementales salen a cualquier hora y son de rango B, A o S.', 'Es el único sitio donde se rompe la barrera del reino 5.', 'Debajo de las islas no hay nada. Lleva un hechizo de vuelo o saltos en el aire.']))}''',
    entrada='Qué bioma te conviene y una dimensión a la que se llega desde el menú.')

# --- Objetos ---
VAN = {'echo_shard': 'esquirla de eco', 'nether_star': 'estrella del Nether', 'amethyst_shard': 'fragmento de amatista', 'book': 'libro', 'deepslate_tiles': 'losas de pizarra profunda', 'lapis_block': 'bloque de lapislázuli', 'honeycomb': 'panal', 'charcoal': 'carbón vegetal', '#minecraft:small_flowers': 'cualquier flor pequeña', 'leather': 'cuero', '#minecraft:wool': 'lana de cualquier color', 'emerald': 'esmeralda', 'lapis_lazuli': 'lapislázuli',
    'gold_ingot': 'lingote de oro', 'blaze_powder': 'polvo de blaze', 'feather': 'pluma', 'snowball': 'bola de nieve', 'turtle_scute': 'escama de tortuga', 'glowstone_dust': 'polvo de piedra luminosa', 'iron_ingot': 'lingote de hierro'}
CORTO = {'echo_shard': 'eco', 'nether_star': 'estr.', 'amethyst_shard': 'amat.', 'book': 'libro', 'deepslate_tiles': 'losas', 'lapis_block': 'lapis', 'honeycomb': 'panal', 'charcoal': 'carbón', '#minecraft:small_flowers': 'flor', 'leather': 'cuero', '#minecraft:wool': 'lana'}


def nombre(i):
    p = i.split(':')[1]
    if i.startswith('cronicas'):
        return OBJ['nombres'].get(p) or OBJ['bloques'][p]
    return VAN.get(i) or VAN[p]


def receta(i):
    r, cuenta = OBJ['recetas'][i], {}
    for f in r['pattern']:
        for c in f:
            if c != ' ':
                cuenta[c] = cuenta.get(c, 0) + 1
    q = ''
    for y in range(3):
        for x in range(3):
            c = r['pattern'][y][x] if y < len(r['pattern']) and x < len(r['pattern'][y]) else ' '
            k = r['key'].get(c, '')
            q += '<i>' + ('' if not k else icono(k.split(':')[1]) if k.startswith('cronicas') else f'<b>{CORTO.get(k) or CORTO[k.split(":")[1]]}</b>') + '</i>'
    t = ', '.join((f'{n} × ' if n > 1 else '') + nombre(r['key'][c]).lower().replace(' e', ' E' if 'rango' in nombre(r['key'][c]) else ' e') for c, n in cuenta.items())
    n = r['result']['count']
    return f'<figure class="receta"><div class="mesa" role="img" aria-label="Receta en la mesa de trabajo">{q}</div><figcaption>{t}.{f" Salen {n}." if n > 1 else ""}</figcaption></figure>'


def cosa(i, *ps, con=True, ico=None):
    n = nombre(C[:-1] + ':' + i)
    im = icono(ico or i) if (RAIZ / f'recursos/objetos/{ico or i}.png').exists() else ''
    EXTRA.append((n, f'objetos.html#{ancla(n)}', 'Objeto', texto(ps[0])))
    return f'<article class="cosa{"" if con else " sinplano"}" id="{ancla(n)}"><div><h3>{im}{n}</h3>{P(*ps)}</div>{receta(i) if con else ""}</article>'


NUC = {'e': ('Elementales E, Brechas E, cofres de estructuras', 'Reino 2. 4 hacen una llave de Brecha'), 'd': ('Elementales D, Brechas D, cofres de estructuras', 'Reino 3'), 'c': ('Elementales C, Brechas C, cofres escondidos y de jefe', 'Reino 4'), 'b': ('Elementales B, Brechas B, Velo Astral, cofres escondidos y de jefe', 'Reino 5'), 'a': ('Elementales A, Brechas A, jefes', 'Fabricar núcleos S'), 's': ('Elementales S, Brechas S', 'Reino 7 y la Lágrima del Velo')}
pagina('objetos', 'Objetos', 'Recetas y uso de los objetos del mod: amatista tallada, altar, cristal de maná, incienso, cojín, llave, Lágrima del Velo, núcleos, fragmentos y Piedra del Renacer.', f'''
{sec('Se fabrican', cosa('amatista_tallada', 'La base de casi todo: altar, runas, cristales, cojines, llaves y núcleos. También la vende el arcanista por 6 esmeraldas.')
    + cosa('altar_runas', 'Sirve para tres cosas: crear <a href="runas.html">runas</a>, grabarlas en tu equipo y hacer la <a href="ascension.html">Ascensión</a>. Además, meditar a 4 bloques de él suma 0,25.', 'Da luz y se recoge con un pico.')
    + cosa('cristal_mana', 'Guarda hasta 200 de maná. Se carga solo mientras meditas con él en el inventario, a 2 por segundo y por tu multiplicador: a ×2, 50 segundos.', 'Clic derecho y te pasa el maná que te falte. Lo que sobre se queda dentro. Con varios, se cargan de uno en uno.')
    + cosa('incienso', 'Clic derecho: +0,5 al <a href="meditar.html#multiplicador">multiplicador</a> durante 5 minutos, medites o no. Usar otro vuelve a poner los 5 minutos, no los suma. Se pierde si te sales del mundo.')
    + cosa('cojin_runico', 'No se coloca ni se gasta: basta con llevarlo en el inventario para sumar 0,25 al meditar.')
    + cosa('llave_brecha', 'Clic derecho en un bloque: abre ahí una <a href="brechas.html">Brecha</a> del rango de tu reino. Se gasta.')
    + cosa('lagrima_velo', 'Solo sirve a quien tiene la <a href="ojos.html#velada">Mirada Velada</a>: empieza el <a href="ojos.html#velo-rasgado">ritual del Velo Rasgado</a>. Se usa en un altar de runas del Velo Astral y se gasta aunque falles.'))}
{sec('Núcleos', P('Se gastan al romper la barrera de un reino. Sirve el que se pide o uno mejor.') + cuadro(['Núcleo', 'De dónde sale', 'Para qué'], [(icono('nucleo_' + r) + f'Rango {r.upper()}', *v) for r, v in NUC.items()]) + '<article class="cosa"><div><h3>Subir de rango</h3>' + P('Ocho de un rango alrededor de una amatista tallada dan uno del siguiente. Vale para todos, hasta el S.') + f'</div>{receta("nucleo_d")}</article>')}
{sec('No se fabrican', cosa('fragmento_ascension', 'Lo sueltan los <a href="jefes.html">jefes</a>, 1 o 2 cada vez. Hacen falta 2 para la primera Ascensión, 4 para la segunda y 1 para pasar al reino 6: siete en total. La Lágrima del Velo lleva otros 4.', con=False)
    + cosa('piedra_renacer', 'Clic derecho y vuelves a despertar: otra afinidad, otro talento, otra tirada de segunda afinidad y de ojos. Se usa al momento, sin preguntar.', 'Conservas nivel, reino, estadísticas, Ascensiones y los nodos de Cuerpo, Espíritu, Meridianos, Meditación y Ojos. Pierdes tus hechizos, los ojos, el ritual del Velo Rasgado, las otras afinidades, lo estudiado en los grimorios y todos los nodos de afinidad y de fusión.', 'La sueltan los jefes: un 2 % cada vez, y segura al cuadragésimo.', con=False))}''',
    entrada='En las recetas, las casillas con texto son objetos de Minecraft y las que tienen dibujo, del mod.')

for r, v in NUC.items():
    EXTRA.append((f'Núcleo {r.upper()}', 'objetos.html#nucleos', 'Objeto', v[0]))

# --- Runas ---
RUNA = {'fehu': ('Arma o herramienta en la mano', 'Al matar algo, un 35 % de que caiga una unidad más de uno de sus objetos. Vale también si lo matas con un hechizo.'), 'uruz': ('Arma', '+20 % de daño y más retroceso.'), 'kenaz': ('Arma', 'Prende 4 segundos.'), 'raidho': ('Armadura', '+10 % de velocidad por pieza.'),
    'isa': ('Arma', 'Lentitud III durante 3 segundos.'), 'algiz': ('Armadura', '8 % menos de daño por pieza. Con las cuatro, un 28 %.'), 'sowilo': ('Arma', '+40 % de daño a no muertos.'), 'tiwaz': ('Arma', '+15 % de daño a jefes del mod y jugadores.')}
VENDE = {t['gives']['id'].split(':')[1]: (n, t['wants']['count']) for n, ts in OBJ['tratos'].items() for t in ts if t['wants']['id'] == 'minecraft:emerald'}
pagina('runas', 'Runas, encantamientos y grimorios', 'El altar de runas paso a paso, las ocho runas con su catalizador, los tres encantamientos y cómo se equipan y se estudian los grimorios.', f'''
{sec('El altar', '<h3>Crear una runa</h3>' + orden(['Amatista tallada en la mano principal.', 'El catalizador en la mano secundaria (tecla F de Minecraft para pasarlo).', 'Clic en el altar. Gasta uno de cada y 40 de maná, y la runa cae encima.']) + '<h3>Grabarla</h3>' + orden(['La runa en la mano principal.', 'El arma, la herramienta o la pieza de armadura en la secundaria.', 'Clic en el altar. No cuesta maná.']) + P('Cada pieza lleva una sola runa y no se puede quitar ni cambiar.'))}
{sec('Las ocho', cuadro(['Runa', 'Catalizador', 'Va en', 'Efecto', 'Arcanista'], [(icono('runa_' + r) + OBJ['runas'][r], nombre(OBJ['inscripciones'][r]['catalizador']).capitalize(), *RUNA[r], f'nivel {VENDE["runa_" + r][0]}, {VENDE["runa_" + r][1]} esmeraldas' if 'runa_' + r in VENDE else 'no la vende') for r in sorted(RUNA)], ids=['runa-' + r for r in sorted(RUNA)]) + P('Las de arma actúan con golpes cuerpo a cuerpo. No cambian el daño de flechas ni de hechizos.'))}
{sec('Encantamientos', P('Salen en la mesa de encantamientos normal, y combinando libros en el yunque.') + cuadro(['Encantamiento', 'Va en', 'Máximo', 'Efecto por nivel'], [(OBJ['encantamientos']['conducto_mana'], 'Casco', 'III', '5 % menos de coste de maná'), (OBJ['encantamientos']['absorcion_vital'], 'Peto', 'II', 'Te cura el 5 % del daño mágico que haces'), (OBJ['encantamientos']['eco_hechizo'], 'Lo que lleves en la mano principal, si tiene durabilidad', 'II', '12 % de que un hechizo de ataque se repita gratis 0,4 s después')]))}
{sec('Grimorios', P('Uno por afinidad, cinco en total. Los dan los <a href="jefes.html">jefes</a>, siempre, y algunos cofres de las <a href="estructuras.html#cofres">estructuras</a>.') + '<h3>Equiparlos</h3>' + '<div class="chica">' + foto('grimorios', 'Pestaña de grimorios con tres huecos llenos: uno de la afinidad del jugador, uno ya aprendido y otro a medio estudiar', 'La pestaña, junto a la del inventario. Aquí: uno propio ya estudiado, uno ajeno aprendido y otro a medias.') + '</div>' + P('Abre el inventario y pulsa la segunda pestaña, la del grimorio. Hay tres huecos: puedes llevar de cero a tres, uno de cada afinidad. No se caen al morir y no se gastan.')
    + '<h3>Qué hace cada uno</h3>' + cuadro(['El grimorio es de', 'Solo con llevarlo', 'Cuando lo has estudiado', 'Segundos de estudio'], [('Una afinidad tuya', '+15 % de daño y −7,5 % de coste con ella', '+25 % y −12,5 %', '120'), ('Una que no tienes', 'Nada todavía', 'La afinidad al 100 %, con su árbol y tres hechizos de grado I, mientras lo lleves puesto', '300 el primero, 600 el segundo, 1.200 el tercero, 2.400 el cuarto')])
    + P('Son tuyas la del despertar, la segunda si te tocó y las que ganas con la <a href="ascension.html">Ascensión</a>. Esas funcionan siempre, con grimorio o sin él.', 'Si te quitas el grimorio de una afinidad aprendida, sus hechizos y sus nodos se apagan, también los de sus fusiones. No pierdes nada: al ponértelo vuelven.')
    + '<h3>Estudiar</h3>' + orden(['Equípalo.', 'Medita, o entra en tu Mundo Interior.', 'Bajo el hueco sale el porcentaje. Si paras, se guarda. Con varios sin acabar, va de izquierda a derecha.']) + P('Los segundos se dividen por tu multiplicador de meditación, redondeado: a ×3, el primero son 100 segundos. Los nodos de estudio suman: Sabio (50 %) y Erudito (75 %) en Espíritu, y Lectura quieta (30 %) y Libro abierto (50 %) en Meditación.'))}''',
    entrada='Tres formas de mejorar que no dependen de tu nivel.')
for r in RUNA:
    EXTRA.append((OBJ['runas'][r], f'runas.html#runa-{r}', 'Runa', RUNA[r][1]))
for k, n in OBJ['encantamientos'].items():
    EXTRA.append((n, f'runas.html#encantamientos', 'Encantamiento', ''))

# --- Arcanista ---
NIV = {1: 'Novato', 2: 'Aprendiz', 3: 'Oficial', 4: 'Experto', 5: 'Maestro'}


def cant(q):
    i = q['id'].split(':')[1]
    return (icono(i) if q['id'].startswith('cronicas') else '') + f'{q["count"]} × {nombre(q["id"])}'


pagina('arcanista', 'Arcanista', 'El aldeano mago: dónde está, cómo conseguir uno y todos sus tratos por nivel.', f'''
{sec('Conseguir uno', P('Pon una mesa de encantamientos cerca de un aldeano sin oficio: es su puesto de trabajo. Sube de nivel comerciando, como todos.', 'En las torres del mago no vive ninguno.'))}
{sec('Tratos', P('En cada nivel ofrece dos de los que salen aquí, al azar.') + ''.join(f'<h3>Nivel {n}, {NIV[int(n)].lower()}</h3>' + cuadro(['Te pide', 'Te da', 'Veces por reposición'], [(cant(t['wants']), cant(t['gives']), t['max_uses']) for t in OBJ['tratos'][n]], (2,)) for n in '12345'))}
{sec('Qué te interesa', lista(['Al principio, el incienso: 2 por 3 esmeraldas.', 'Los núcleos sobrantes son esmeraldas: 2 E dan 3, un D da 5 y un C da 14.', 'La llave de Brecha del nivel 5 te evita fabricar una, pero con 4 núcleos E y una amatista tallada sale mucho más barata.']))}''',
    entrada='Un aldeano que compra amatista y núcleos y vende lo que hace falta para meditar.')

# --- Ajustes ---
aj = lambda xs: cuadro(['Ajuste', 'De serie', 'Valores', 'Qué cambia'], xs)
pagina('ajustes', 'Ajustes', 'Todos los ajustes del mod, los de cada jugador y los del mundo, con su valor de serie y sus límites.', f'''
{sec('Dónde están', P('Mods, Crónicas del Despertar, Configuración. Los del mundo solo se pueden tocar con el mundo abierto; en un servidor los decide quien lo administra.'))}
{sec('Los tuyos', P('«Ajustes de cliente». Solo cambian lo que ves tú.') + aj([
    ('Disposición de las barras', 'Esquina superior izquierda', 'También verticales a los lados, o bajo corazones y hambre', 'Dónde salen el maná y la estamina'), ('Mostrar números', 'Sí', 'Sí o no', 'El valor junto a cada barra'), ('Tercera persona al meditar', 'Sí', 'Sí o no', 'La cámara cambia al sentarte y vuelve al levantarte'),
    ('Efectos mágicos', 'Siempre', 'Siempre o según partículas', 'Con «Siempre», la magia se ve aunque tengas las partículas al mínimo. Los círculos se ven en los dos casos')]))}
{sec('Los del mundo', P('«Ajustes del mundo». Valen para todos los jugadores.') + aj([
    ('Maná máximo inicial', '100', '1 a 1.000.000', 'La base sobre la que suman nivel y estadísticas'), ('Estamina máxima inicial', '100', '1 a 1.000.000', 'Lo mismo para la estamina'), ('Segundos para llenar el maná', '60', '1 a 3.600', 'De vacío a lleno sin meditar'), ('Segundos para llenar la estamina', '15', '1 a 3.600', 'De vacía a llena sin meditar'),
    ('Regeneración al meditar (×)', '4', '1 a 100', 'Cuántas veces más rápido se llenan sentado'), ('Segundos para descifrar la runa', '30', '1 a 3.600', 'Meditación para descubrir la afinidad'), ('Hechizos por hueco al empezar', '1', '1 a 4', 'Cuántos caben en cada hueco al principio. Los nodos Memoria suman hasta cuatro'), ('Hechizos que alteran el terreno', 'Sí', 'Sí o no', 'Si prenden, apagan, congelan, resquebrajan o arrancan hojas'),
    ('Multiplicador de experiencia', '1', '0 a 1.000', 'Toda la experiencia del mod'), ('Multiplicador de Poder', '1', '0 a 1.000', 'Todo el Poder'), ('Daño mágico entre jugadores', 'Sí', 'Sí o no', 'El PvP con hechizos'), ('Multiplicador de daño entre jugadores', '0,6', '0 a 10', 'Por cuánto se multiplica ese daño'), ('Reino mínimo para el PvP', '2', '1 a 7', 'Lo tienen que cumplir los dos'),
    ('Brechas al azar', 'Sí', 'Sí o no', 'Si se abren solas. Las llaves funcionan igual'), ('Minutos entre Brechas', '25', '1 a 1.440', 'La media por jugador')])
    + P('Si jugáis pocas horas, sube el multiplicador de experiencia: solo meditando a ×1, llegar al nivel 100 son más de cien horas.'))}''',
    entrada='Cuatro para ti y quince para el mundo.')

# --- Hoja de ruta ---
FASES = [('Se puede jugar', ['Despertar, meditación y 230 hechizos de Fuego, Agua, Tierra, Viento y Rayo, con las diez fusiones entre ellas.', 'Cien niveles, siete reinos, estadísticas, 30 árboles, Mundo Interior y Ascensión.', 'Elementales, dos jefes, Brechas, diez ojos con su árbol, Viaje del Viento y Velo Astral.', 'Mazmorras, torres, arenas, islas, santuarios y campamentos.', 'Runas, grimorios, encantamientos y arcanista.']),
    ('Ahora mismo', ['Jugarlo y ajustar daños, costes y ritmo de subida. Todo lo que hay en esta wiki puede cambiar.']),
    ('Sin probar a fondo', ['Las estructuras, los grimorios equipados y la Mirada Velada en una partida larga.', 'PvP y Brechas con varios jugadores.', 'Las rupturas a los reinos 5, 6 y 7 completas.', 'El equilibrio de los números tras muchas horas.']),
    ('Pendiente', ['Una torre del mago dentro de las aldeas.', 'Ver las recetas en JEI.', 'Primera descarga pública.']),
    ('Más adelante', ['Más afinidades, de una en una: Naturaleza, Metal, Luz, Oscuridad y otras. Cada una con sus hechizos, su árbol y sus fusiones.'])]
pagina('hoja-de-ruta', 'Hoja de ruta', 'Qué se puede jugar ya en Crónicas del Despertar, qué falta por probar y qué viene después.', ''.join(sec(n, lista(xs)) for n, xs in FASES), entrada='La primera versión jugable es del 23 de diciembre de 2026, y lo último grande, del 24. Lo que sigue no tiene fechas.')
