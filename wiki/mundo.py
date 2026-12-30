"""Criaturas, jefes, Brechas, estructuras, lugares, objetos, runas, arcanista, ajustes y hoja de ruta."""
from .base import *
from .mecanicas import DONDE
from .hechizos import def_plana

ent = lambda i: TXT[f'entity.{C}{i}']
VID = {'fuego': (22, 4), 'agua': (22, 4), 'tierra': (34, 6), 'viento': (16, 4), 'rayo': (18, 4), 'metal': (30, 6), 'naturaleza': (24, 4), 'luz': (18, 4), 'oscuridad': (22, 4), 'espacio': (18, 4)}
kv, kd = (lambda r: 1 + .55 * (r - 1)), (lambda r: 1 + .35 * (r - 1))
COMO = {
    'fuego': ('Dispara desde lejos (14 bloques) cada 2,25 s una bola que te prende 3 s.', 'El agua y la lluvia le quitan 1,5 por segundo. Es inmune al fuego.', 'polvo de blaze'),
    'agua': ('Dispara desde lejos cada 2,25 s una esfera que te empuja.', 'En el agua o bajo la lluvia se cura 1 por segundo: pelea en seco. No se ahoga.', 'cristales de prismarina'),
    'tierra': ('Lento, con armadura 8 y casi sin retroceso. Si te da, Lentitud II durante 2 s.', 'Va andando y no dispara: mantén la distancia.', 'bolas de arcilla'),
    'viento': ('El más rápido. Cada golpe te lanza hacia arriba y hacia atrás.', 'Tiene poca vida. No recibe daño por caída, así que levantarlo no sirve.', 'plumas'),
    'rayo': ('Dispara desde lejos (14 bloques) cada 2,25 s una chispa que va recta.', 'Los rayos no le hacen nada. Tiene poca vida: acércate y remátalo.', 'lingotes de cobre'),
    'metal': ('Golpea de cerca y tiene armadura 10.', 'Es lento. La armadura no para los hechizos: dale de lejos.', 'pepitas de hierro'),
    'naturaleza': ('Cada golpe te envenena 3 s.', 'Va andando y no dispara.', 'bloques de musgo'),
    'luz': ('Dispara desde lejos (14 bloques) cada 2,25 s una aguja de luz.', 'Tiene poca vida: acércate.', 'polvo de piedra luminosa'),
    'oscuridad': ('Rápido. Cada golpe que te da le cura 3.', 'No dejes que te alcance.', 'trozos de carbón'),
    'espacio': ('Uno de cada tres golpes lo lleva a otro sitio cerca de ti.', 'Tiene poca vida.', 'frutas de coro')}
rg = lambda f: [f(r) for r in range(1, 7)]
pagina('criaturas', 'Elementales', 'Los diez elementales: cómo atacan, vida y daño por rango, dónde salen, debilidades y botín.', f'''
{sec('Los diez', ''.join(f'<article class="bicho" id="{a}"><h3>{ent("elemental_" + a)}</h3><p>{af(a)}. {COMO[a][0]} {COMO[a][1]}</p>' + def_plana([('Usa contra él', f'{afs(VENCIDA[a])}, ×1,5'), ('Evita', ', '.join(f'{af(b)} (×0,7)' for b in VENCE[a] if b not in VENCIDA[a]) + (' y ' if any(b not in VENCIDA[a] for b in VENCE[a]) else '') + f'{af(a)} (×0,6)'), ('Dónde', DONDE[a]), ('Suelta', f'Núcleo de su rango (55 %), 1 o 2 {COMO[a][2]} (60 %) y 1 o 2 fragmentos de amatista (35 %)')]) + '</article>' for a in AF))}
{sec('Vida, daño y experiencia por rango', cuadro(['', *RANGOS], [(f'{ent("elemental_" + a)}, vida', *(num(VID[a][0] * k, 1) for k in rg(kv))) for a in AF] + [(f'{ent("elemental_" + a)}, daño', *(num(VID[a][1] * k, 1) for k in rg(kd))) for a in AF] + [(f'{ent("elemental_" + a)}, experiencia', *(num(VID[a][0] * kv(r) * 6 * r, 0) for r in range(1, 7))) for a in AF], tuple(range(1, 7))) + P('La experiencia es antes de tu talento.'), 'rangos')}
{sec('De qué rango salen', cuadro(['Rango', 'Desde el centro del mundo'], [(l, 'desde 0 bloques' if not i else f'desde {num(1500 * i)} bloques') for i, l in enumerate(RANGOS)]) + P('Cuenta la distancia al punto X 0, Z 0 de cada dimensión. Uno de cada ocho sale con un rango más. En el Velo Astral son de rango B como mínimo.', 'Salen en su terreno, en la oscuridad, como cualquier monstruo; en el Velo, a cualquier hora. También aparecen al entrar en las salas de las <a href="estructuras.html">estructuras</a>, con el rango de tu reino. En pacífico no hay.'), 'distancia')}
{sec('Que cuente', P('El núcleo solo cae si lo mata un jugador, y la experiencia es para quien da el último golpe.'))}''',
    entrada='Monstruos con afinidad. Sueltan núcleos, que es lo que se gasta para romper reinos.')
for a in AF:
    EXTRA.append((ent('elemental_' + a), f'criaturas.html#{a}', 'Criatura', COMO[a][0]))

pagina('jefes', 'Jefes', 'Los siete jefes: quiénes son, dónde esperan y cómo se les llama.', f'''
{sec('Quiénes son', cuadro(['Jefe', 'Afinidad', 'Dónde espera'], [
    (ent('coloso_brasa'), af('fuego'), 'Brechas de Fuego y Viento desde el rango C, torres, arenas, islas y santuarios'), (ent('dama_marea'), af('agua'), 'Las demás Brechas desde el rango C, torres, arenas, islas y santuarios'),
    (ent('la_injertada'), af('naturaleza'), 'Mazmorras de pradera y de jungla'), (ent('el_fiel'), af('metal'), 'Mazmorras del desierto y de las tierras baldías'), (ent('la_vidriera'), af('luz'), 'Mazmorras de cumbre y de nieve'),
    (ent('el_brocal'), af('oscuridad'), 'Mazmorras del bosque oscuro y del Nether'), (ent('el_cartografo'), af('espacio'), 'Mazmorras del Fin y de la costa')], ids=['coloso', 'dama', 'la_injertada', 'el_fiel', 'la_vidriera', 'el_brocal', 'el_cartografo'])
    + P('En las <a href="estructuras.html">estructuras</a> salen la primera vez que alguien entra en su sala, y no vuelven. No todas tienen.', 'Cómo pelea cada uno se aprende peleando: aquí no lo vamos a contar. Una pista para todos: miran, avisan y luego atacan.'))}
{sec('Llamarlos', P('Con un <a href="objetos.html#foco-de-invocacion">Foco de invocación</a> eliges tú cuándo y dónde.') + orden(['Pon 8 bloques de amatista a 3 bloques o menos de un altar de runas, a su altura o uno por debajo.', 'El Foco en la mano principal y 4 de una ofrenda en la secundaria: algo que dejen los suyos.', 'Clic en el altar, con 80 de maná o más.', 'Quédate a menos de 10 bloques durante 8 segundos. Si te alejas, se pierde la ofrenda, pero no el Foco.'])
    + P('Sirven las varas de blaze, los cristales de prismarina y lo que sueltan los <a href="moradores.html">moradores</a> de sus mazmorras. A quién llama cada cosa lo descubres tú.', 'El que llamas viene más fuerte cuanto mayor sea tu reino. No se puede en pacífico ni si ya hay otro cerca.'))}
{sec('Qué te llevas', P('Lo que hace falta para seguir subiendo: núcleos A y <a href="objetos.html#fragmento-de-ascension">Fragmentos de Ascensión</a>. También un <a href="runas.html#grimorios">grimorio</a>, que no se repite hasta que te han salido los diez, y un <a href="artefactos.html">artefacto</a> de su afinidad, sin repetir hasta completar el conjunto.', 'Muy de vez en cuando, una <a href="objetos.html#piedra-del-renacer">Piedra del Renacer</a>: un 2 % por jefe. Desde el 21 sin que salga sube un 4 % cada vez, y el 40 la da seguro.', 'Los cinco de las mazmorras guardan además algo propio. Hay armas que solo se hacen con eso.', 'El botín y la experiencia dependen de quien da el último golpe, y a él se le cuenta el jefe para la <a href="camino.html#reino-5">barrera del reino 6</a>.'))}''',
    entrada='Hay siete. Dos salen al final de las Brechas grandes; los otros cinco, solo en el fondo de las mazmorras.')
EXTRA += [(ent(k), f'jefes.html#{i}', 'Jefe', 'Dónde encontrarlo') for k, i in (('coloso_brasa', 'coloso'), ('dama_marea', 'dama'), ('la_injertada', 'la_injertada'), ('el_fiel', 'el_fiel'), ('la_vidriera', 'la_vidriera'), ('el_brocal', 'el_brocal'), ('el_cartografo', 'el_cartografo'))]

MOR = [('rastrojo', 'naturaleza', 'Pradera', 26, 5, 'espiga_terca', 'Un espantapájaros que no se queda en el suelo a la primera.'), ('trepadera', 'naturaleza', 'Jungla', 36, 6, 'fruto_trepadera', 'Casi no se mueve, pero envenena.'), ('apagavelas', 'oscuridad', 'Bosque oscuro', 24, 4, 'pabilo_negro', 'Te deja a oscuras.'),
    ('tinaja', 'tierra', 'Desierto', 34, 6, 'barro_antiguo', 'Se mete en el suelo y sale donde estabas.'), ('perro_chapa', 'metal', 'Tierras baldías', 28, 5, 'remache_suelto', 'Rápido y con mucha armadura. Si te muerde, no te suelta.'), ('mudanieve', 'agua', 'Nieve', 22, 4, 'copo_mudo', 'Sus copos te callan: durante unos segundos no puedes conjurar.'),
    ('vigia_cal', 'luz', 'Cumbre', 24, 7, 'espejo_cal', 'Cura a los que tiene cerca. Empieza por él.'), ('lapa', 'agua', 'Costa', 32, 7, 'lapa_cruda', 'Se cierra cada vez que la golpeas.'), ('fuelle', 'fuego', 'Nether', 26, 6, 'cuero_fuelle', 'Coge aire y sopla.'), ('descosido', 'espacio', 'Fin', 26, 6, 'hilo_vacio', 'Aparece a tu espalda.')]
nom = lambda i: OBJ['nombres'][i]
pagina('moradores', 'Moradores de mazmorra', 'Los diez monstruos que solo viven en las mazmorras: uno por clase de mazmorra, qué sueltan y para qué sirve.', f'''
{sec('Los diez', cuadro(['Morador', 'Mazmorra', 'Afinidad', 'Vida', 'Daño', 'Qué hace', 'Suelta'], [(ent(i), t, af(a), v, d, q, f'<a href="objetos.html#botin">{icono(s)}{nom(s)}</a>') for i, a, t, v, d, s, q in MOR], (3, 4), ids=[m[0] for m in MOR]) + P('La vida y el daño son los de rango E. Suben con el rango igual que los de los <a href="criaturas.html#rangos">elementales</a>.'))}
{sec('Dónde salen', P('Dentro de las <a href="estructuras.html#mazmorra">mazmorras</a> y en ningún otro sitio. En una sala, tres de cada cuatro enemigos son los de ese tipo de mazmorra; el cuarto es un elemental.'))}''',
    entrada='Cada clase de mazmorra tiene el suyo, y cada uno estorba de una forma distinta.')
for i, a, t, v, d, s, q in MOR:
    EXTRA.append((ent(i), f'moradores.html#{i}', 'Morador', q))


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
CA = {'Atalaya de campamento': '10 %', 'Sala de mazmorra': '14 %', 'Planta de torre': '20 %', 'Arena': '20 %', 'Templete de isla': '25 %', 'Gruta de isla': '25 %', 'Templo de santuario': '20 %', 'Cámara de santuario': '35 %', 'Sala de jefe': '80 %'}
ES = [('mazmorra', 'Mazmorra', '26'), ('campamento', 'Campamento', '20'), ('torre_mago', 'Torre del mago', '18'), ('arena_elemental', 'Arena elemental', '14'), ('isla_flotante', 'Isla flotante', '12'), ('santuario', 'Santuario', '10')]
pagina('estructuras', 'Estructuras', 'Mazmorras, torres del mago, arenas, islas flotantes, santuarios y campamentos: dónde salen, qué hay en sus salas, qué jefes y qué cofres.', f'''
{sec('Qué pasa al entrar', P('Las salas están vacías hasta que entra un jugador por primera vez. Entonces aparecen los elementales que las guardan; en la sala de jefe, el jefe y dos elementales. Ocurre una sola vez por sala.', 'Su rango es el de tu reino, uno más o uno menos. En las mazmorras, menos las del Nether, sube otro por cada dos pisos que bajes.', 'En las mazmorras, tres de cada cuatro son sus <a href="moradores.html">moradores</a>. Dentro no sale ningún monstruo de Minecraft. En pacífico no aparece nadie, pero los cofres están igual.'))}
{sec('Mazmorra', '<div class="fotos">' + foto('mazmorra', 'Entrada de una mazmorra en la costa', 'La entrada, en la costa.') + foto('planta', 'Un piso de mazmorra visto desde arriba, sin techo', 'Un piso sin techo: salas y pasillos.') + foto('sala_runas', 'Sala de una mazmorra del desierto', 'Una sala, en el desierto.') + foto('sala_jefe', 'Sala de jefe hundida, en las tierras baldías', 'Sala de jefe, en las tierras baldías.') + '</div>' + P('Arriba solo se ve una caseta. Debajo hay de 3 a 5 pisos, de 36 a 54 bloques de profundidad y hasta 91 de lado a lado. Cada piso tiene su escalera de subida y su escalera de bajada, y no hay salas aisladas.', 'Hay bibliotecas, forjas, criptas, prisiones, laboratorios, capillas y otras, además de salones grandes. No hay dos iguales.', 'Seis de cada diez tienen sala de jefe, siempre en el último piso, y es uno de los cinco que solo viven aquí. En el Nether también hay: de 2 a 4 pisos, y siete de cada diez con jefe.'))}
{sec('Torre del mago', foto('torre_mago', 'Torre del mago en la jungla') + P('De 4 a 7 plantas y entre 64 y 91 bloques de alto. En la de abajo hay un <a href="runas.html#el-altar">altar de runas</a>, que te puedes llevar con un pico. Se sube por la escalera de caracol de la torre de al lado.', 'La mitad tienen un jefe en la última planta.'))}
{sec('Arena elemental', foto('arena', 'Arena elemental en la costa') + P('Un cuenco hundido con gradas y un altar en el centro. Puede ser un nido, un coliseo o un círculo de monolitos.', 'Tres de cada cuatro tienen jefe. Es donde más hay.'))}
{sec('Isla flotante', foto('isla', 'Isla flotante con cerezos en la cumbre de una montaña') + P('A unos 55 bloques del suelo, con uno a tres islotes unidos por puentes. Tiene un templete arriba y una gruta dentro de la roca, donde está el cofre bueno.', 'Para llegar, un hechizo de vuelo, el <a href="moverse.html#viaje-del-viento">Viaje del Viento</a> si tienes esa afinidad, o bloques. La mitad tienen jefe.'))}
{sec('Santuario', foto('santuario', 'Santuario escalonado en la jungla') + P('Una pirámide de 3 a 5 gradas con un templo y un altar de runas arriba. Hay una cámara dentro: la entrada está bajo la escalinata sur.', 'Cuatro de cada diez tienen jefe.'))}
{sec('Campamento', foto('campamento', 'Campamento con atalaya en la nieve') + P('De 3 a 5 tiendas dentro de una empalizada y una atalaya. Es el más fácil y el que más comida y hierro da. Solo un 15 % tiene jefe.'))}
{sec('Cofres', cuadro(['Cofre', 'Qué trae', 'Runa', 'Grimorio', 'Artefacto'], [(*f, CA.get(f[0], '')) for f in [
    ('Tienda de campamento', 'Comida, antorchas, flechas, hierro, carbón', '', ''), ('Atalaya de campamento', 'Lo mismo, con amatista, incienso o núcleos E', '12 %', ''), ('Pasillo de mazmorra', 'Comida y materiales, algo de amatista', '', ''), ('Sala de mazmorra', 'Amatista, incienso, núcleos E y D, cojín, cristal de maná', '25 %', '6 %'), ('Planta de torre', 'Lo mismo', '30 %', '10 %'), ('Arena', 'Lo mismo, con comida', '', ''),
    ('Templete de isla', 'Lo mismo que una sala', '40 %', ''), ('Gruta de isla', 'Además, núcleos C y B', '', '12 %'), ('Templo de santuario', 'Lo mismo que una sala', '40 %', ''), ('Cámara de santuario', 'Además, núcleos C y B', '', '15 %'), ('Sala de jefe', 'Núcleos C y B, llave de Brecha, diamantes, manzanas doradas, esmeraldas', '70 %', '40 %')]], (2, 3, 4)) + P('El jefe del campamento no guarda cofre propio: solo da lo que suelta él.', 'En las torres, en el templete de las islas, en la cámara de los santuarios y en las salas de jefe puede haber además un <a href="habilidades.html#tecnicas">tratado</a>.'))}
{sec('Dónde buscarlas', P('Hay de media una cada 336 bloques, en cualquier bioma de tierra. Nunca salen dos encima, ni pegadas a una aldea. Cada una se hace con los materiales del sitio: hay diez estilos.') + cuadro(['Estructura', 'De cada 100 en la superficie', 'Comando para buscarla'], [(n, p, f'<code>/locate structure cronicas_despertar:{i}</code>') for i, n, p in ES] + [('Mazmorra del Nether', '', '<code>/locate structure cronicas_despertar:mazmorra_nether</code>')], (1,)) + P('En el Nether hay mazmorras y arenas. En el End y en el <a href="lugares.html#velo-astral">Velo Astral</a>, torres, arenas e islas; en el Velo, también santuarios.', 'Solo aparecen en terreno que se genere con el mod puesto. En un mundo que ya tengas, camina hasta zonas nuevas.'), 'donde-buscarlas')}''',
    entrada='Seis tipos, repartidos por todo el mundo. Es donde más grimorios y runas se encuentran.')
for i, n, p in ES:
    EXTRA.append((n, f'estructuras.html#{ancla(n)}', 'Estructura', 'Qué hay dentro y dónde sale'))
pagina('lugares', 'Lugares', 'Qué terreno favorece a cada afinidad, el Velo Astral, el Santuario del Alba y la Fosa del Olvido.', f'''
{sec('Terreno', P('El bioma en el que estás cambia tus hechizos. Lo ves debajo de la barra de nivel.') + cuadro(['', 'Daño', 'Coste de maná', 'Meditación'], [('▲ Favorable', '+25 %', '−15 %', '+0,5'), ('▼ Opuesto', '−25 %', '+15 %', '−0,3')]) + cuadro(['Afinidad', 'Favorable', 'Opuesto'], [(af(a), DONDE[a], 'El de ' + ' y el de '.join(AF[b] for b in VENCIDA[a])) for a in AF]) + P('Se mira la afinidad de cada hechizo, no la tuya: con dos afinidades, una puede ir a favor y la otra en contra en el mismo sitio.'))}
{sec('Velo Astral', ficha([('Entrar', f'botón en {tecla("cultivo")}, Resumen'), ('Desde', 'reino 4'), ('Cuesta', '150 de maná'), ('Volver', 'gratis, con el mismo botón')]) + P('Islas flotantes bajo un cielo morado. Entras por un portal que tarda casi 2 segundos en abrirse y apareces en una isla cercana a tu posición. Al volver sales justo donde estabas.') + lista(['Meditar allí suma 2 al multiplicador: con eso llegas al máximo de ×3.', 'Los elementales salen a cualquier hora y son de rango B, A o S.', 'Debajo de las islas no hay nada. Lleva un hechizo de vuelo o saltos en el aire.']))}
{sec('Santuario del Alba', ficha([('Entrar', 'clic derecho con la <a href="objetos.html#llave-del-alba">llave del alba</a>'), ('Desde', 'reino 4'), ('Volver', 'con la misma llave, no se gasta')]) + foto('alba', 'Templo circular de cuarzo bajo un cielo de amanecer, con un rosetón dorado al fondo') + P('Un templo donde siempre está amaneciendo. Lo compartís todos los jugadores. Es donde se rompe la barrera del reino 5, y donde más deprisa baja la <a href="corrupcion.html">corrupción</a>: 4 por segundo.'))}
{sec('Fosa del Olvido', foto('fosa', 'Caverna oscura con costillas gigantes y fuegos de alma') + P('No se entra: te llevan. Es lo que pasa si firmas el <a href="encargos.html#pacto">pacto del día</a> y no lo cumples. Hay que aguantar 120 segundos mientras llegan enemigos cada 15.', 'Si aguantas, vuelves donde estabas. Si caes, no mueres ni pierdes nada: vuelves con 2 corazones y 10 minutos de Debilidad.', 'Es solo tuya: nadie puede ir a ayudarte.'))}''',
    entrada='Qué bioma te conviene y las tres dimensiones a las que se va aparte del Mundo Interior.')

# --- Objetos ---
VAN = {'echo_shard': 'esquirla de eco', 'nether_star': 'estrella del Nether', 'amethyst_shard': 'fragmento de amatista', 'book': 'libro', 'deepslate_tiles': 'losas de pizarra profunda', 'lapis_block': 'bloque de lapislázuli', 'honeycomb': 'panal', 'charcoal': 'carbón vegetal', '#minecraft:small_flowers': 'cualquier flor pequeña', 'leather': 'cuero', '#minecraft:wool': 'lana de cualquier color', 'emerald': 'esmeralda', 'lapis_lazuli': 'lapislázuli',
    'gold_ingot': 'lingote de oro', 'glowstone': 'piedra luminosa', 'compass': 'brújula', 'stick': 'palo', 'iron_block': 'bloque de hierro', '#minecraft:planks': 'tablones de madera', 'honey_bottle': 'botella de miel', 'sweet_berries': 'bayas dulces', 'bowl': 'cuenco', 'potato': 'patata', 'carrot': 'zanahoria', 'blaze_powder': 'polvo de blaze', 'feather': 'pluma', 'snowball': 'bola de nieve', 'turtle_scute': 'escama de tortuga', 'glowstone_dust': 'polvo de piedra luminosa', 'iron_ingot': 'lingote de hierro'}
CORTO = {'gold_ingot': 'oro', 'glowstone': 'luz', 'compass': 'brúj.', 'stick': 'palo', 'iron_block': 'hierro', '#minecraft:planks': 'tabl.', 'echo_shard': 'eco', 'nether_star': 'estr.', 'amethyst_shard': 'amat.', 'book': 'libro', 'deepslate_tiles': 'losas', 'lapis_block': 'lapis', 'honeycomb': 'panal', 'charcoal': 'carbón', '#minecraft:small_flowers': 'flor', 'leather': 'cuero', '#minecraft:wool': 'lana'}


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
pagina('objetos', 'Objetos', 'Recetas y uso de los objetos del mod: cuaderno, amatista tallada, altar, cristal de maná, incienso, cojín, llave, Lágrima del Velo, núcleos, fragmentos y Piedra del Renacer.', f'''
{sec('Se fabrican', cosa('cuaderno', 'Te lo dan al descubrir tu afinidad, y lleva su runa en la tapa. Tiene cinco hojas: lo básico de tu magia, tus movimientos con un dibujo de cada uno, tus teclas, quién vence a quién y cómo empezar con los hechizos.', 'Si lo pierdes, se hace otro en la mesa de trabajo con un libro y un fragmento de amatista, sin orden. Si cambias de afinidad, recibes el nuevo.', con=False) + foto('cuaderno', 'Una hoja abierta del Cuaderno del Despertar', 'Una de sus hojas.')
    + cosa('amatista_tallada', 'La base de casi todo: altar, runas, cristales, cojines, llaves y núcleos. También la vende el arcanista por 6 esmeraldas.')
    + cosa('altar_runas', 'Sirve para tres cosas: crear <a href="runas.html">runas</a>, grabarlas en tu equipo y hacer la <a href="ascension.html">Ascensión</a>. Además, meditar a 4 bloques de él suma 0,25.', 'Da luz y se recoge con un pico.')
    + cosa('cristal_mana', 'Guarda hasta 200 de maná. Se carga solo mientras meditas con él en el inventario, a 2 por segundo y por tu multiplicador: a ×2, 50 segundos.', 'Clic derecho y te pasa el maná que te falte. Lo que sobre se queda dentro. Con varios, se cargan de uno en uno.')
    + cosa('incienso', 'Clic derecho: +0,5 al <a href="meditar.html#multiplicador">multiplicador</a> durante 5 minutos, medites o no. Usar otro vuelve a poner los 5 minutos, no los suma. Se pierde si te sales del mundo.')
    + cosa('cojin_runico', 'No se coloca ni se gasta: basta con llevarlo en el inventario para sumar 0,25 al meditar.')
    + cosa('llave_brecha', 'Clic derecho en un bloque: abre ahí una <a href="brechas.html">Brecha</a> del rango de tu reino. Se gasta.')
    + cosa('foco_invocacion', 'Llama a un jefe en un altar de runas rodeado de amatista. Está explicado en <a href="jefes.html#llamarlos">Jefes</a>. Se gasta al salir bien.')
    + cosa('llave_alba', 'Clic derecho: te lleva al <a href="lugares.html#santuario-del-alba">Santuario del Alba</a>. Dentro, te devuelve. No se gasta. Pide el reino 4.')
    + cosa('lagrima_velo', 'Solo sirve a quien tiene la <a href="ojos.html#velada">Mirada Velada</a>: empieza el <a href="ojos.html#velo-rasgado">ritual del Velo Rasgado</a>. Se usa en un altar de runas del Velo Astral y se gasta aunque falles.'))}
{sec('Núcleos', P('Se gastan al romper la barrera de un reino. Sirve el que se pide o uno mejor.') + cuadro(['Núcleo', 'De dónde sale', 'Para qué'], [(icono('nucleo_' + r) + f'Rango {r.upper()}', *v) for r, v in NUC.items()]) + '<article class="cosa"><div><h3>Subir de rango</h3>' + P('Ocho de un rango alrededor de una amatista tallada dan uno del siguiente. Vale para todos, hasta el S.') + f'</div>{receta("nucleo_d")}</article>')}
{sec('Con lo que sueltan los moradores', cosa('botijo', 'Clic derecho: 80 de estamina, 25 de maná y te apaga. No se acaba; espera 25 segundos entre tragos.') + cosa('vela_ladrona', 'Clic derecho para encenderla: durante 30 segundos tus golpes roban maná. Se gasta.') + cosa('espejo_senales', 'Deslumbra a lo que tengas delante, hasta 12 bloques. A los no muertos y a las criaturas de Oscuridad les hace además 8 de daño.') + cosa('fuelle_mano', 'Te lanza hacia atrás y empuja lo que tengas delante. Apuntando al suelo, subes.') + cosa('aguja_regreso', 'Agachado, clic derecho: marca donde estás. De pie, vuelve allí. Solo en la misma dimensión y una vez por minuto.') + cosa('collar_iman', 'En el inventario, atrae los objetos del suelo a 7 bloques. Agachado, no.'), 'botin')}
{sec('Comida', cuadro(['Comida', 'Se hace con', 'Qué da'], [(icono(i) + nom(i), con, OBJ['nombres'][i + '.desc']) for i, con in [('hogaza_terca', '3 espigas tercas y una botella de miel'), ('polo_mudo', '2 copos mudos, bayas dulces y un palo'), ('fruto_asado', 'Un fruto de trepadera, al horno, al ahumador o a la hoguera'), ('lapa_plancha', 'Una lapa cruda, igual'), ('cocido_mazmorra', 'Espiga terca, fruto de trepadera, lapa cruda, patata, zanahoria y un cuenco')]]) + P('El fruto de trepadera crudo envenena.'))}
{sec('No se fabrican', cosa('fragmento_ascension', 'Lo sueltan los <a href="jefes.html">jefes</a>, 1 o 2 cada vez. Hacen falta 2 para la primera Ascensión, 4 para la segunda y 1 para pasar al reino 6: siete en total. La Lágrima del Velo lleva otros 4.', con=False)
    + cosa('piedra_renacer', 'Clic derecho: te da un giro más en la <a href="rueda-del-destino.html">Rueda del Destino</a>. La piedra se gasta, pero no cambia nada por sí sola: giras cuando quieras y eliges si te quedas con lo que salga.', 'La sueltan los jefes: un 2 % cada vez, y segura al cuadragésimo.', con=False))}''',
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
{sec('Grimorios', P('Uno por afinidad, diez en total. Los dan los <a href="jefes.html">jefes</a>, siempre, y algunos cofres de las <a href="estructuras.html#cofres">estructuras</a>.', 'En la misma pestaña se ponen los <a href="habilidades.html#tecnicas">tratados</a>.') + '<h3>Equiparlos</h3>' + '<div class="chica">' + foto('grimorios', 'Pestaña de grimorios con tres huecos llenos: uno de la afinidad del jugador, uno ya aprendido y otro a medio estudiar', 'La pestaña, junto a la del inventario. Aquí: uno propio ya estudiado, uno ajeno aprendido y otro a medias.') + '</div>' + P('Abre el inventario y pulsa la segunda pestaña, la del grimorio. Hay tres huecos: puedes llevar de cero a tres, uno de cada afinidad. No se caen al morir y no se gastan.')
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
{sec('Conseguir uno', P('Pon una mesa de encantamientos cerca de un aldeano sin oficio: es su puesto de trabajo. Sube de nivel comerciando, como todos.', 'También hay aldeas con una torre de arcanista entre sus casas, con uno ya dentro. Sale con la misma frecuencia que cualquier otra casa y en los cinco tipos de aldea.', 'En las torres del mago que hay sueltas por el mundo no vive ninguno.'))}
{sec('Tratos', P('En cada nivel ofrece dos de los que salen aquí, al azar.') + ''.join(f'<h3>Nivel {n}, {NIV[int(n)].lower()}</h3>' + cuadro(['Te pide', 'Te da', 'Veces por reposición'], [(cant(t['wants']), cant(t['gives']), t['max_uses']) for t in OBJ['tratos'][n]], (2,)) for n in '12345'))}
{sec('Qué te interesa', lista(['Al principio, el incienso: 2 por 3 esmeraldas.', 'Los núcleos sobrantes son esmeraldas: 2 E dan 3, un D da 5 y un C da 14.', 'La llave de Brecha del nivel 5 te evita fabricar una, pero con 4 núcleos E y una amatista tallada sale mucho más barata.']))}''',
    entrada='Un aldeano que compra amatista y núcleos y vende lo que hace falta para meditar.')

# --- Ajustes ---
aj = lambda xs: cuadro(['Ajuste', 'De serie', 'Valores', 'Qué cambia'], xs)
pagina('ajustes', 'Ajustes', 'Todos los ajustes del mod, los de cada jugador y los del mundo, con su valor de serie y sus límites.', f'''
{sec('Dónde están', P('Mods, Crónicas del Despertar, Configuración. Los del mundo solo se pueden tocar con el mundo abierto; en un servidor los decide quien lo administra.'))}
{sec('Los tuyos', P('«Ajustes de cliente». Solo cambian lo que ves tú.') + aj([
    ('Disposición de las barras', 'Esquina superior izquierda', 'También verticales a los lados, o bajo corazones y hambre', 'Dónde salen el maná y la estamina'), ('Mostrar números', 'Sí', 'Sí o no', 'El valor junto a cada barra'), ('Tercera persona al meditar', 'Sí', 'Sí o no', 'La cámara cambia al sentarte y vuelve al levantarte'),
    ('Efectos mágicos', 'Siempre', 'Siempre o según partículas', 'Con «Siempre», la magia se ve aunque tengas las partículas al mínimo. Los círculos se ven en los dos casos'), ('Calidad de los efectos', 'Alta', 'Baja, media, alta o cine', f'Seis apartados: hechizos, círculos, meditación, rituales y portales, chispas y túnel de viaje. Se cambia también desde {tecla("saberes")}. Si el juego va lento, empieza por las chispas')]))}
{sec('Los del mundo', P('«Ajustes del mundo». Valen para todos los jugadores.') + aj([
    ('Maná máximo inicial', '100', '1 a 1.000.000', 'La base sobre la que suman nivel y estadísticas'), ('Estamina máxima inicial', '100', '1 a 1.000.000', 'Lo mismo para la estamina'), ('Segundos para llenar el maná', '60', '1 a 3.600', 'De vacío a lleno sin meditar'), ('Segundos para llenar la estamina', '15', '1 a 3.600', 'De vacía a llena sin meditar'),
    ('Regeneración al meditar (×)', '4', '1 a 100', 'Cuántas veces más rápido se llenan sentado'), ('Segundos para descifrar la runa', '30', '1 a 3.600', 'Meditación para descubrir la afinidad'), ('Hechizos por hueco al empezar', '1', '1 a 4', 'Cuántos caben en cada hueco al principio. Los nodos Memoria suman hasta cuatro'), ('Hechizos que alteran el terreno', 'Sí', 'Sí o no', 'Si prenden, apagan, congelan, resquebrajan o arrancan hojas'),
    ('Multiplicador de experiencia', '1', '0 a 1.000', 'Toda la experiencia del mod'), ('Multiplicador de Poder', '1', '0 a 1.000', 'Todo el Poder'), ('Daño mágico entre jugadores', 'Sí', 'Sí o no', 'El PvP con hechizos'), ('Multiplicador de daño entre jugadores', '0,6', '0 a 10', 'Por cuánto se multiplica ese daño'), ('Reino mínimo para el PvP', '2', '1 a 7', 'Lo tienen que cumplir los dos'),
    ('Brechas al azar', 'Sí', 'Sí o no', 'Si se abren solas. Las llaves funcionan igual'), ('Minutos entre Brechas', '25', '1 a 1.440', 'La media por jugador'), ('Encargos diarios', 'Sí', 'Sí o no', 'Si cada día hay tres <a href="encargos.html">encargos</a>')])
    + P('Si jugáis pocas horas, sube el multiplicador de experiencia: solo meditando a ×1, llegar al nivel 100 son más de cien horas.'))}''',
    entrada='Diez para ti y dieciséis para el mundo.')

# --- Hoja de ruta ---
FASES = [('Se puede jugar', [f'Despertar, meditación y {len(HECHIZOS)} hechizos de diez afinidades y sus {len(FUSIONES)} fusiones.', f'Cien niveles, siete reinos, estadísticas, {len(ARBOLES)} árboles, Mundo Interior y Ascensión.', 'Elementales, moradores de mazmorra, siete jefes, Brechas, diez ojos con su árbol y un movimiento propio para cada afinidad.', 'Mazmorras, torres, arenas, islas, santuarios, campamentos y la torre del arcanista en las aldeas.', 'Velo Astral, Santuario del Alba y Fosa del Olvido.', 'Rueda del Destino para volver a tirar tu afinidad, cuaderno con lo básico y teclas a tu gusto.', 'Runas, grimorios, artefactos, habilidades, conjuros propios, sellos, corrupción y encargos.']),
    ('Ahora mismo', ['Jugarlo y ajustar daños, costes y ritmo de subida. Todo lo que hay en esta wiki puede cambiar.']),
    ('Sin probar a fondo', ['Las estructuras, los grimorios equipados y la Mirada Velada en una partida larga.', 'PvP y Brechas con varios jugadores.', 'La Rueda del Destino y los movimientos nuevos: si sus cifras son justas.', 'Los artefactos, las habilidades y los conjuros propios en una partida larga.', 'El equilibrio de los números tras muchas horas.']),
    ('Pendiente', ['Pulir con lo que digan los primeros que lo prueben.', 'Un servidor para jugar todos juntos, cuando esté completo.', 'Primera descarga pública.']),
    ('Más adelante', ['Más afinidades, de una en una. Cada una con sus hechizos, su árbol y sus fusiones.'])]
pagina('hoja-de-ruta', 'Hoja de ruta', 'Qué se puede jugar ya en Crónicas del Despertar, qué falta por probar y qué viene después.', ''.join(sec(n, lista(xs)) for n, xs in FASES), entrada='La primera versión jugable es del 23 de diciembre de 2026, y lo último grande, del 30. Lo que sigue no tiene fechas.')
