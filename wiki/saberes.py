"""Artefactos, habilidades, conjuros propios, corrupción y encargos.  No se dice qué habilidades hay ni cómo salen."""
from .base import *

T = tecla
cj = lambda k: TXT[f'conjuro.{C}{k}']
cd = lambda k: TXT[f'conjuro.{C}{k}.desc']
RAR = [TXT[f'{C}artefacto.rareza.{i}'] for i in range(5)]
pieza = lambda t, a: icono(f'{t}_{a}')

pagina('artefactos', 'Artefactos', 'Anillo, amuleto y talismán de cada afinidad: rarezas, niveles, conjuntos, de dónde salen y qué se hace con ellos en el altar.', f'''
{ficha([('Se llevan', 'uno de cada: anillo, amuleto y talismán'), ('Dónde', 'tercera pestaña del inventario'), ('Al morir', 'no se caen')])}
<div class="chica">{foto('artefactos', 'Pestaña de artefactos con un anillo, un amuleto y un talismán de Fuego', 'La pestaña. Con tres piezas de Fuego, los dos efectos del conjunto se encienden.')}</div>
{sec('Qué dan', P('Todas suben el daño de su afinidad. Además llevan una o más estadísticas al azar: daño, coste, enfriamiento, vida, maná, armadura, velocidad, curas, estamina, meditación, estudio, esencia o viaje. No sabes cuáles hasta que coges la pieza.') + cuadro(['Rareza', 'Daño de su afinidad', 'Otras estadísticas', 'Nivel máximo'], [(n, f'{num(5 * f * .85)} a {num(5 * f * 1.15)} %', 1 + (i + 1) // 2 + (i == 4), 5 * (i + 1)) for i, (n, f) in enumerate(zip(RAR, (1, 1.35, 1.8, 2.3, 2.9)))], (1, 2, 3)) + P('Cada nivel sube todo lo que da la pieza un 4 %. Ganan experiencia con cada criatura que mates llevándolas puestas, y más cuanta más vida tuviera.'))}
{sec('Conjuntos', P('Dos piezas de la misma afinidad: un 10 % más de daño con ella. Tres, además, un efecto propio.') + cuadro(['Conjunto', 'Con las tres'], [(f'{pieza("anillo", a)}{pieza("amuleto", a)}{pieza("talisman", a)}{af(a)}', TXT[f'{C}artefacto.set.3.{a}'].split(': ', 1)[1][0].upper() + TXT[f'{C}artefacto.set.3.{a}'].split(': ', 1)[1][1:]) for a in AF]))}
{sec('En el altar', def_([('Dar un núcleo', 'El artefacto en la mano principal y un núcleo en la secundaria. Clic en un altar de runas y gana experiencia: 60 con uno E, y algo más del triple con cada rango.'), ('Fundir dos', 'Con otra pieza de la misma rareza en la mano secundaria. Sale una de la rareza siguiente, de la misma clase y afinidad que la de la mano principal, a nivel 0 y con estadísticas nuevas. Cuesta maná: 60 con dos comunes y 60 más por rareza.')]), 'altar')}
{sec('De dónde salen', lista(['De los <a href="estructuras.html#cofres">cofres</a>: cuanto más escondido el cofre, mejor suele ser la rareza.', 'De los <a href="jefes.html">jefes</a>: siempre una, de su afinidad, y no repiten pieza hasta que te han dado las tres. El Mítico tiene seguro: a la cuadragésima, sale.', 'De los <a href="encargos.html">encargos</a>: una cada siete días cumplidos seguidos.']))}''',
    entrada='Tres piezas que se llevan aparte de la armadura y que mejoran peleando.')
for a in AF:
    EXTRA.append((f'Conjunto de {AF[a]}', 'artefactos.html#conjuntos', 'Artefacto', TXT[f'{C}artefacto.set.3.{a}']))

pagina('habilidades', 'Habilidades', 'Qué son las técnicas, las habilidades únicas y las definitivas, cuántas caben y cómo se usan.', f'''
{ficha([('Verlas', T('saberes')), ('Usarlas', T('habilidad')), ('Caben', '1, 2 desde el reino 5 y 3 en el 7')])}
{sec('Técnicas', P('Se aprenden en los tratados, unos pergaminos que aparecen en los cofres de torres, islas, santuarios y salas de jefe. Se ponen en un hueco de <a href="runas.html#grimorios">grimorio</a> y se estudian meditando, 240 segundos divididos por tu multiplicador.', 'Al acabar, la técnica es tuya para siempre y puedes quitar el tratado. No ocupan sitio: puedes tenerlas todas.'))}
{sec('Únicas', P('Nadie te las da. Aparecen solas según cómo juegues, y casi nadie tendrá las mismas. No vamos a decir cuántas hay ni cómo salen.', 'Una vez que has hecho lo que toca, cada vez que lo repitas hay una probabilidad pequeña que va subiendo: a la larga, siempre sale.', f'Solo funcionan las que tengas puestas. Se ponen y se quitan en {T("saberes")}.'))}
{sec('Definitivas', P('Una única que domines del todo puede convertirse en algo más. Pide el reino 7, un altar de runas y dos objetos difíciles de conseguir.'))}
{sec('Dominio', P('Cada habilidad tiene el suyo, de 0 a 100, y sube al usarla. A más dominio, más fuerte.'))}''',
    entrada='Lo que sabes hacer aparte de lanzar hechizos.')

ES6 = (1.5, 5, 9, 14, 30, 60)
pagina('taller', 'Conjuros propios', 'El taller de conjuros: formas, efectos, modificadores, límites por grado y cuánto cuesta cada cosa.', f'''
{ficha([('Tecla', T('taller')), ('Desde', 'reino 3'), ('Caben', '6 a la vez'), ('Cuesta', 'nada; y borrarlos, tampoco')])}
{foto('taller', 'Taller de conjuros con una lluvia de Rayo de grado IV a medio componer')}
{sec('Cómo se compone', orden(['Ponte a 4 bloques o menos de un atril, una mesa de encantamientos o un altar de runas. En tu Mundo Interior vale cualquier sitio.', f'Abre el taller con {T("taller")} y elige una forma, una de tus afinidades y el grado.', 'Añade efectos y modificadores. Los modificadores se pueden repetir; clic derecho los quita.', f'Pulsa «Componer». El hechizo aparece en tu panel ({T("panel")}) como cualquier otro.']))}
{sec('Formas', cuadro(['Forma', 'Qué hace', 'Fuerza'], [(cj(k), cd(k), f'×{num(f)}' if f else '') for k, f in (('proyectil', 1), ('rayo', .85), ('cono', .8), ('onda', .7), ('estallido', .75), ('abanico', .55), ('cadena', .75), ('surco', .8), ('lluvia', .35), ('amparo', 0))], (2,)) + P('La fuerza multiplica el daño de cada golpe. Las que dan a muchos, o muchas veces, tienen menos.'))}
{sec('Efectos', cuadro(['Efecto', 'Qué hace'], [(cj(k), cd(k)) for k in ('dano', 'curar', 'empujar', 'prender', 'helar', 'atar', 'drenar')]))}
{sec('Modificadores', cuadro(['Modificador', 'Qué hace'], [(cj(k), cd(k).replace(' Clic derecho para quitarla.', '')) for k in ('potencia', 'amplitud', 'presteza', 'ahorro', 'repetir')]))}
{sec('Por grado', cuadro(['Grado', 'Efectos', 'Modificadores', 'Daño base', 'Maná base', 'Espera'], [(ROMANO[g], 1 if g == 1 else 2 if g <= 3 else 3, min(5, g), (5, 9, 16, 27, 42, 62)[g - 1], (13, 24, 40, 64, 95, 135)[g - 1], f'{num(ES6[g - 1], 1)} s') for g in range(1, 7)], (1, 2, 3, 4, 5)) + P('El grado no puede pasar de tu reino. Cada efecto de más sube el maná un 30 % y cada modificador, un 15 %; Repetir, bastante más, y Ahorro lo baja. Desde el grado IV gastan también algo de <a href="recursos.html#esencia">esencia</a>.', 'Su daño crece igual que el de los demás hechizos de esa afinidad.'))}''',
    entrada='Un hechizo tuyo, montado por piezas. El círculo que sale al lanzarlo también se dibuja con lo que lleva.')
for k in ('proyectil', 'rayo', 'cono', 'onda', 'estallido', 'abanico', 'cadena', 'surco', 'lluvia', 'amparo'):
    EXTRA.append((cj(k), 'taller.html#formas', 'Forma de conjuro', cd(k)))

pagina('corrupcion', 'Corrupción', 'Qué hace subir la corrupción, qué da y qué quita en cada tramo, qué pasa al llegar al máximo y cómo se baja.', f'''
{sec('Qué la sube', P(f'Cada hechizo de {af("oscuridad")}, o de una fusión que la lleve, suma 0,8 más un 3,5 % de su coste de maná. Uno de grado I sube cerca de un punto; una definitiva, más de ocho.', f'Sale como una barra morada abajo a la izquierda, y en {T("saberes")}. Sin Oscuridad no la vas a ver nunca.'))}
{sec('Qué hace', cuadro(['Corrupción', 'Daño de Oscuridad', 'A cambio'], [('25', '+10 %', 'Los monstruos te notan de más lejos'), ('50', '+20 %', 'Además, te curas un 25 % menos'), ('75', '+35 %', 'Además, te curas la mitad')], (1,)))}
{sec('A 100 se desborda', P('Pierdes un 40 % de tu vida máxima de golpe, sin llegar a morir, y salen de ti tres Hollines de tu rango. La barra se queda en 60.', 'Se puede vivir entre 75 y 100. Hay que saber contar.'))}
{sec('Cómo baja', cuadro(['Cómo', 'Por segundo'], [('Siempre', '0,05'), ('A pleno sol', '0,08 más'), ('Meditando', '0,7 más'), ('En el <a href="lugares.html#santuario-del-alba">Santuario del Alba</a>', '4 más')], (1,)) + P('El conjunto de tres <a href="artefactos.html#conjuntos">artefactos</a> de Oscuridad hace que suba la mitad.'))}''',
    entrada='El precio de la magia oscura: pega más cuanto más la usas, hasta que te pasas.')

pagina('encargos', 'Encargos diarios', 'Los tres encargos de cada día, qué dan, las rachas y el pacto.', f'''
{ficha([('Verlos', T('saberes')), ('Cambian', 'cada día de Minecraft'), ('Son', 'tres')])}
{sec('Qué piden', cuadro(['Encargo', 'En el reino 1', 'Por cada reino más'], [('Vencer monstruos', '8', '+3'), ('Vencer criaturas con afinidad', '4', '+1'), ('Lanzar hechizos', '30', '+10'), ('Meditar', '150 s', '+30 s'), ('Esquivar golpes con el impulso', '3', '+1'), ('Recorrer bloques', '500', '+100')], (1, 2)) + P('Te tocan tres distintos. Cuentan solos: no hay que aceptarlos ni entregarlos.'))}
{sec('Qué dan', lista(['Un 12 % de la experiencia que pide tu nivel.', 'Poder de tu afinidad principal: 30, y 15 más por reino.', 'Un núcleo del rango de tu reino.', 'Cada siete días cumplidos seguidos, un <a href="artefactos.html">artefacto</a>. Cuanto más larga la racha, mejor.']))}
{sec('Pacto', P('Es voluntario y se firma cada día antes de acabar los encargos. Si los cumples, cobras el doble de todo menos del artefacto.', 'Si amanece y no has acabado, pasas dos minutos en la <a href="lugares.html#fosa-del-olvido">Fosa del Olvido</a> y pierdes la racha. Una vez firmado no se rompe. Si ese día no juegas, no cuenta como faltar.'))}''',
    entrada='Un motivo para entrar cada día. Se pueden desactivar en los ajustes del mundo.')
