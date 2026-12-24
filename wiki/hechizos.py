"""Buscador, páginas de afinidad, fusiones y árboles."""
from .base import *

EFECTO = {'regeneration': 'Regeneración', 'resistance': 'Resistencia', 'slowness': 'Lentitud', 'absorption': 'Absorción', 'blindness': 'Ceguera', 'invisibility': 'Invisibilidad', 'speed': 'Velocidad', 'strength': 'Fuerza', 'fire_resistance': 'Resistencia al fuego', 'weakness': 'Debilidad',
    'inamovible': 'Sin retroceso', 'inmovil': 'Inmóvil', 'manto_igneo': 'Manto ígneo', 'water_breathing': 'Respiración acuática', 'barrera_viento': 'Barrera de viento', 'poison': 'Veneno', 'wither': 'Wither', 'haste': 'Prisa minera', 'darkness': 'Oscuridad (no ves más allá de unos bloques)', 'slow_falling': 'Caída lenta', 'night_vision': 'Visión nocturna', 'hunger': 'Hambre', 'dolphins_grace': 'Gracia del delfín', 'glowing': 'Brillo'}
SIN_NIVEL = ('water_breathing', 'inamovible', 'inmovil', 'manto_igneo', 'barrera_viento', 'invisibility', 'blindness', 'fire_resistance', 'darkness', 'slow_falling', 'night_vision', 'dolphins_grace', 'glowing')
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
    elif t == 'cadena':
        s += [('Daño', f'{num(f["dano"])} al primero'), ('Salta', f'a {f["saltos"]} enemigos más, cada uno a {num(f["radio"])} bloques o menos del anterior'), ('Cada salto', f'pierde un {num(100 - f.get("queda", .8) * 100)} % de fuerza'), ('Alcance', f'{h["alcance"]} bloques')]
        s += [('Paraliza', f'{num(f["segundos_paralisis"], 1)} s')] if f.get('segundos_paralisis') else []
        s += [('Cura', f'{num(f["cura"])} a los aliados por los que pasa')] if f.get('cura') else []
    elif t == 'parpadeo':
        s += [('Alcance', f'{num(f["distancia"])} bloques'), ('Cómo', 'cambias de sitio con quien apuntas' if f.get('intercambiar') else 'apareces donde miras')]
        s += [('Daño', f'{num(f["dano"])} al llegar, en un radio de {num(f["radio"], 1)} bloques')] if f.get('dano') else []
    elif t == 'invocar':
        s += [('Llama a', f'{f["cantidad"]} ' + ('elemental' if f['cantidad'] == 1 else 'elementales') + f' de rango {RANGOS[f["rango"] - 1]} de su afinidad' + (f' y de {AF[f["tambien"]]}' if f.get('tambien') and f['cantidad'] > 1 else '')), ('Pelean contigo', f'{num(f["segundos"])} s. Ocho a la vez como mucho')]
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
        s += [('Daño', f'{num(f["dano"])} cada impacto'), ('Impactos', 'uno, justo donde apuntas' if f['cantidad'] == 1 else f'{f["cantidad"]} en {num((f["cantidad"] - 1) * f["cada_ticks"] / 20 + .6, 1)} s, en sitios al azar'), ('Zona', f'radio de {num(f["radio_impacto"])} bloques' if f['cantidad'] == 1 else f'radio de {num(f["radio"])} bloques; cada impacto, {num(f["radio_impacto"])}'), ('Alcance', f'{h["alcance"]} bloques')] + sube()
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
        s += [('Mientras vuelas', f'{num(f["coste_por_segundo"])} de maná por segundo'), ('Velocidad', {.03: '60 % de la del modo creativo', .06: '120 % de la del modo creativo', .07: '140 % de la del modo creativo', .09: '180 % de la del modo creativo'}.get(f.get('velocidad'), 'la del modo creativo')), ('Sin maná', '5 s de caída lenta')]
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
    'lanza_solar': 'Las tres salen en menos de medio segundo, cada una hacia donde miras en ese momento. Contra un solo enemigo cuentan las tres.',
    'ocaso_carmesi': 'Los 40 tardan 6 segundos en caer y cubren un círculo de 24 bloques de lado a lado.',
    'esfera_agua': 'Contra Fuego hace la mitad más de daño, pero apaga lo que otro haya prendido.', 'geiser': 'El radio es de bloque y medio: apunta al enemigo, no al suelo de al lado.', 'latigo_agua': 'Si no hay nadie a 8 bloques, falla y pagas igual.',
    'ola_marea': 'No hace daño. Aparta y te apaga.', 'burbuja_protectora': 'Son 4 corazones dorados y 10 segundos respirando bajo el agua.', 'velo_niebla': 'La nube te sigue. Solo eres invisible los 3 primeros segundos.',
    'purificar': 'Vale también para tu mascota domada. Es el único hechizo de grado I que quita cualquier efecto negativo.', 'lluvia_curativa': 'Alcanza a todos los jugadores que estén dentro.', 'agua_sanadora': 'Solo te cura a ti. Para otros, Purificar o Lluvia curativa.',
    'chorro_presion': 'Fuera del agua empuja más que Propulsión ígnea. Dentro, los 8 segundos de nado se renuevan cada vez.', 'prision_agua': 'Los sujeta en el centro. Buena antes de un hechizo de zona.', 'marea_vital': 'Cura a cualquier jugador cercano, no solo a tu grupo.',
    'colmillo_marea': 'Cada esfera sale hacia donde miras en ese momento. Contra un solo enemigo cuentan las cuatro.', 'diluvio_primordial': 'Medio segundo después de empezar, suelta también una onda de 20 de daño desde donde estás.',
    'lanza_piedra': 'Es la que más pega de grado I. Cae: apunta por encima si está lejos.', 'puas_tierra': 'El radio es de bloque y medio: apunta al enemigo, no al suelo.', 'temblor': 'Sale de ti, no hace falta apuntar.',
    'muro_tierra': 'Solo ocupa aire y plantas. Se rompe como la tierra y no suelta bloques.', 'cupula_roca': 'Quien esté a menos de 3 bloques se queda encerrado contigo.', 'piel_piedra': 'Con Lentitud I te moverás un 15 % más despacio.',
    'abrazo_tierra': 'Sobre tierra o piedra natural cura 8 y la Regeneración dura 12 segundos. Los adoquines y las tablas no cuentan.', 'reposo_mineral': 'La cura instantánea más grande de grado I. Los 2 segundos quieto son lo que pagas.', 'santuario_piedra': 'La Resistencia desaparece 3 segundos después de salir.',
    'roca_flotante': 'La más barata de mantener. Sirve para construir más que para huir.', 'coraza_monte': 'Dura 12 segundos y tarda 35 en volver.', 'estalagmitas': 'Se para si el terreno cambia más de 6 bloques de altura.', 'lluvia_rocas': 'Levanta un poco a quien le da.', 'despertar_titan': 'Quien esté a menos de 8 bloques recibe las tres ondas, si no lo han empujado fuera.',
    'cuchilla_viento': 'La más rápida de grado I. Ponlos en fila.', 'rafaga': 'Empuja mucho más de lo que daña. Buena al borde de un barranco.', 'torbellino': 'Junta a los enemigos en un punto. Lánzalo antes que otro hechizo de zona.', 'repulsion': 'El empujón más fuerte de grado I, en todas direcciones.',
    'barrera_viento': 'Devuelve flechas, bolas de fuego y proyectiles mágicos. No para golpes ni zonas. Si te metes en el agua, la aparta a tu alrededor.', 'velo_viento': 'La armadura y lo que llevas en la mano se siguen viendo, como con cualquier invisibilidad.', 'aliento_fresco': 'Los 30 de estamina dan para otro impulso.', 'soplo_restaurador': 'No te cura a ti. Hay que acertar a otro jugador o a tu mascota.',
    'brisa_reparadora': 'La Regeneración de Minecraft no crece con tus estadísticas.', 'vuelo_viento': 'Vuela como en creativo: doble espacio para despegar, agacharte para bajar. Al correr en el aire te tumbas como con los élitros.', 'danza_cuchillas': 'De cerca pueden darle varias al mismo, pero solo cuenta una.', 'ojo_calma': 'Te sigue mientras te mueves. También aparta el agua.', 'ciclon': 'Los 6 segundos cuentan enteros si no salen del centro.', 'cielo_cortado': 'Cinco abanicos en un segundo, y puedes girar entre uno y otro. Cada abanico cuenta una vez por enemigo: 70 de daño si le das con los cinco.',
    'velo_vapor': 'Te sigue y te oculta los 8 segundos enteros.', 'caldera': 'El golpe instantáneo más fuerte de grado III.', 'rio_lava': 'No deja lava en el suelo.', 'erupcion': 'Primero la columna y luego las bombas, que caen al azar.', 'tornado_fuego': 'Se queda donde lo pones.', 'aliento_dragon': 'Más del doble de largo que Aliento de llamas.',
    'ceniza_viva': 'Solo te cura a ti. Lánzala antes de pisar lava o fuego ajeno.', 'anillo_igneo': 'Se queda donde lo lanzas: quédate dentro para que nadie se te acerque.', 'ola_incendiaria': 'Se para si el terreno cambia más de 6 bloques de altura.', 'embestida_cometa': 'El estallido sale de donde estés medio segundo después, no de donde lo lanzaste. Apunta para acabar entre los enemigos.', 'sol_menor': 'Seis segundos juntándolos en el centro y un golpe final. Quien salga a tiempo se libra del estallido.', 'escudo_corriente': 'Buena antes de una pelea en grupo. También sirve para bajar al fondo del mar.', 'remolino_abisal': 'Junta y remata. Lánzalo donde haya varios.', 'fuente_vida': 'Se queda donde apuntas. Hay que estar dentro para curarse.', 'tres_mareas': 'Cada ola sale hacia donde miras en ese momento, así que puedes girar.', 'luna_llena': 'La cura instantánea más grande del mod. La ola sale de ti medio segundo después.', 'latido_tierra': 'Sobre suelo natural cura 9 y la Regeneración dura 9 segundos.', 'bastion': 'Si no hay sitio para la cúpula, no se lanza y no gastas nada.', 'falla_abierta': 'Un golpe por enemigo, y llega al doble de lejos que Fila de estalagmitas.', 'tumba_roca': 'Primero los sujeta y a los 4 segundos llega el golpe grande. No pueden andar ni saltar, pero sí disparar.', 'caida_montana': 'Todo cae en el mismo punto: apunta bien. Los que estén en el centro reciben también parte de la réplica.', 'aliento_cumbre': 'La estamina es solo para ti; la cura y la Velocidad, para todos.', 'paso_tempestad': 'Sirve para huir: mientras eres invisible, los monstruos te ven desde mucho más cerca.', 'lanza_vendaval': 'Va casi al doble de velocidad que Danza de cuchillas. Ponlos en fila.', 'muralla_aire': 'No hace daño ni para golpes cuerpo a cuerpo de quien ya esté pegado a ti.', 'ojo_huracan': 'Mételos dentro y aléjate: al final salen lanzados en todas direcciones.', 'chorro_hirviente': 'Estrecho: hay que apuntar bien.', 'bano_termal': 'Se queda donde lo lanzas y no molesta a los enemigos: es solo para curar.', 'salto_presion': 'Mira hacia arriba para subir más. Con los 8 segundos sin caída da tiempo a aterrizar.', 'geiseres_encadenados': 'Los que estén en el centro reciben los cuatro.', 'bruma_sofocante': 'La mejor para frenar a un grupo grande. Con Debilidad pegan menos cuerpo a cuerpo.', 'camara_presion': 'Los atrae más fuerte que ningún otro hechizo. El estallido llega medio segundo después de que se deshaga la niebla.', 'cielo_hirviente': 'La niebla se queda donde apuntas; la invisibilidad y la Resistencia van contigo.', 'coraza_magma': 'Te deja andar por lava 14 segundos.', 'bomba_magma': 'Cae: apunta por encima si está lejos.', 'foso_ardiente': 'No deja lava. Lánzalo en un paso estrecho.', 'pisoton_volcanico': 'Quien esté a menos de 5 bloques recibe las tres ondas, si no lo han empujado fuera.', 'granizo_magma': 'Los impactos caen al azar: mejor contra grupos.', 'corazon_montana': 'Todo ocurre en el mismo sitio: el que se quede en el centro lo recibe casi todo.', 'nacimiento_volcan': 'La grieta sale de tus pies, la onda te rodea y las rocas caen donde apuntas.', 'dardos_pavesa': 'Cada dardo sale hacia donde miras en ese momento.', 'estela_ardiente': 'Encadénala para cruzar un incendio sin quemarte.', 'alas_incendio': 'El vuelo más rápido y el que más gasta. Lánzalo otra vez para apagarlo.', 'triple_rugido': 'Cada llamarada sale hacia donde miras en ese momento.', 'cerco_llamas': 'Se queda donde lo lanzas. Quédate dentro.', 'tormenta_fuego': 'El torbellino los mantiene dentro mientras caen las bolas de fuego.', 'firmamento_llamas': 'Nueve segundos de tornado y, medio después, el estallido.', 'espinas_voladoras': 'De cerca pueden darle varias al mismo, pero solo cuenta una.', 'corteza_viva': 'Dura 15 segundos y tarda 28 en volver.', 'zarzal': 'El Veneno no afecta a los no muertos ni a las arañas; el resto del daño, sí.', 'arbol_guardian': 'La Resistencia desaparece 2 segundos después de salir.', 'semillas_hierro': 'Caen al azar: mejor contra grupos.', 'raiz_madre': 'Las raíces salen donde apuntas y la cura, alrededor de ti.', 'bosque_eterno': 'La onda y el escudo salen de ti; el bosque, donde apuntas.', 'lanza_glacial': 'El hechizo de grado II que más daño hace a un solo enemigo de un golpe, junto con Bomba de magma.', 'escudo_escarcha': 'El aire helado te sigue mientras te mueves. No hace daño.', 'senda_helada': 'Casi no te levanta del suelo: es para correr, no para subir.', 'soplo_glaciar': 'Tres segundos sin moverse: aprovecha para rematar.', 'granizada': 'Los impactos caen al azar: mejor contra grupos.', 'cero_absoluto': 'Lánzalo rodeado. Después, el frío va contigo.', 'era_glacial': 'La onda sale de ti; los témpanos y la ventisca, donde apuntas.',
    'raices_atadura': 'No pueden andar ni saltar, pero sí disparar.', 'savia_vieja': 'La cura instantánea más grande de grado III, y la única de ese grado.', 'esquirlas_hielo': 'Cada una congela a dos enemigos como mucho.', 'invierno_subito': 'Alcanza todo a tu alrededor. Lentitud V casi no deja moverse.'}
NOTAS |= {
    'chispa': 'La más rápida de las de grado I. Va recta.',
    'arco_voltaico': 'Si no apuntas a nadie, busca al enemigo más cercano a menos de 4 bloques del punto que marca la mira.',
    'descarga': 'Sale de ti, no hace falta apuntar.',
    'campo_estatico': 'Te sigue y frena a quien se te pega. Hace muy poco daño.',
    'contragolpe': 'Son 2 corazones dorados y un empujón. Lánzalo cuando ya te tengan encima.',
    'piel_cobre': 'La Prisa minera también acelera los golpes.',
    'pulso_vital': 'Solo te cura a ti.',
    'corriente_calida': 'Va contigo: júntate con los tuyos para que les llegue.',
    'reanimar': 'La cura de un golpe más grande de grado I para otro jugador.',
    'paso_centella': 'Casi a ras de suelo. Encadénalo con el impulso.',
    'cadena_rota': 'Cada salto pierde un poco de fuerza. Rinde con los enemigos juntos.',
    'jabalina_trueno': 'Ponlos en fila.',
    'jaula_arcos': 'No pueden andar ni saltar, pero sí disparar.',
    'nervio_vivo': 'Lánzalo antes de pelear cuerpo a cuerpo.',
    'salto_voltaico': 'La onda sale de donde estés 0,4 segundos después.',
    'trueno_encadenado': 'Los deja quietos algo más de medio segundo: aprovecha para el siguiente hechizo.',
    'lanza_cielo': 'Un solo impacto. Espera a que se pare.',
    'prision_trueno': 'Cuatro segundos sujetos y un estallido al final.',
    'tormenta_seca': 'Los impactos caen al azar: mejor contra grupos.',
    'juicio_tormenta': 'Primero los paraliza y luego caen los 36 impactos, al azar en un círculo de 26 bloques de lado a lado.',
    'corazon_dinamo': 'Dura 12 segundos. Es la defensa más completa de Rayo.',
    'sangre_ascua': 'Solo prende a quien te pega con la mano o con un arma.',
    'manto_pavesas': 'Cura y aparta a la vez. Para cuando te rodean.',
    'ave_fuego': 'El ave atraviesa a cinco. La llamarada sale hacia donde miras en ese momento.',
    'surtidor': 'Como Géiser, pero con mucho más radio.',
    'leviatan': 'Ponte de frente al grupo: la ola y la llamarada de agua salen hacia donde miras.',
    'marcha_colosos': 'Quien esté a menos de 6 bloques recibe las cuatro ondas, si no lo han empujado fuera.',
    'trinchera': 'Si no hay sitio para la cúpula, no se lanza.',
    'mil_cortes': 'Cinco abanicos seguidos, y puedes girar entre uno y otro. Cada abanico cuenta una vez por enemigo.',
    'campana_viento': 'Cura a cualquier jugador cercano, no solo a tu grupo.',
    'neblina_curativa': 'Se queda donde apuntas. Hay que estar dentro.',
    'locomotora': 'Apunta para acabar entre los enemigos: la onda y el chorro salen de donde estés.',
    'costra': 'Buena antes de cruzar un sitio con muchos arqueros.',
    'mar_lava': 'No deja lava en el suelo.',
    'dragon_aire': 'Tres golpes seguidos hacia donde miras. Puedes girar entre uno y otro.',
    'remolino_chispas': 'Te sigue. Nadie se queda pegado a ti.',
    'lianas': 'Los sujeta y al final los lanza hacia arriba.',
    'brote_vivo': 'Cura a cualquier jugador cercano.',
    'marcha_bosque': 'El veneno no afecta a los no muertos ni a las arañas.',
    'coraza_escarcha': 'Para aguantar, no para pelear: no hace daño.',
    'tumba_blanca': 'Los deja quietos más de cuatro segundos y luego estalla.',
    'espejismo': 'Sirve para huir: mientras eres invisible, los monstruos te ven desde mucho más cerca.',
    'velo_dunas': 'Te sigue y ciega a quien se acerca.',
    'reloj_arena': 'Cura a los tuyos y frena a los demás, sin hacer daño.',
    'arenas_movedizas': 'Lentitud V casi no deja moverse. Lánzalo en un paso estrecho.',
    'diablo_polvo': 'Se queda donde lo pones.',
    'piramide': 'Si no hay sitio para la cúpula, no se lanza y no gastas nada.',
    'sepulcro_dunas': 'Los junta en el centro y remata. Quien salga a tiempo se libra del estallido.',
    'fin_eras': 'Catorce segundos de tormenta. Quien se quede dentro casi no ve.',
    'mina': 'Estalla 1,2 segundos después de ponerla. No espera a que la pisen.',
    'salto_polvora': 'Mira hacia arriba para subir más.',
    'petardos': 'Los cuatro estallan en el mismo sitio, cada uno más grande.',
    'metralla': 'De cerca pueden darle varias al mismo, pero solo cuenta una.',
    'implosion': 'Atrae más de 2 segundos y después estalla. Buena contra grupos sueltos.',
    'bombardeo': 'Los impactos caen al azar.',
    'campo_minado': 'Los impactos caen al azar en un círculo de 22 bloques de lado a lado.',
    'gran_estallido': 'No rompe bloques. Los atrae, estalla y lo que quede vivo sale lanzado.',
    'carga_direccional': 'Todo sale hacia donde miras.',
    'levitar': 'Más rápido que Vuelo del viento, pero gasta un 50 % más. Lánzalo otra vez para apagarlo.',
    'campo_repulsor': 'Después del empujón devuelve flechas y proyectiles mágicos 8 segundos. También aparta el agua.',
    'iman': 'Júntalos y lanza encima otro hechizo de zona.',
    'escudo_ferrico': 'Devuelve proyectiles, y en el agua abre una burbuja seca.',
    'riel': 'Rapidísimo y en línea recta. Atraviesa a cuatro.',
    'polo_opuesto': 'Primero los atrae y luego los lanza. Ponte lejos del centro.',
    'inversion_polar': 'Dos segundos atrayendo y un golpe que los lanza a todos.',
    'aurora': 'La cúpula se queda contigo y también devuelve los proyectiles que van a los tuyos.',
    'tormenta_acero': 'Los mantiene dentro mientras caen los hierros.',
    'corona_solar': 'Como Manto ígneo, pero dura más y te da Velocidad.',
    'burbuja_plasma': 'Te sigue y no deja que nadie se te pegue.',
    'estela_cometa': 'El estallido sale de donde estés 0,3 segundos después.',
    'sobrecarga': 'La Fuerza solo cuenta cuerpo a cuerpo, no en los hechizos.',
    'lanza_plasma': 'Se para si el terreno cambia más de 6 bloques de altura.',
    'estrella_enana': 'Quien salga antes de que acabe se libra del estallido.',
    'supernova': 'Tres golpes en el mismo sitio: apunta donde estén más juntos.',
    'red_plasma': 'Dos relámpagos seguidos. Contra uno solo, los dos le dan a él.',
    'agua_electrica': 'El relámpago busca a quien tengas en la mira.',
    'ojo_tormenta': 'Hace daño, cura a los tuyos y va contigo.',
    'tromba': 'Los levanta y los mantiene en el centro.',
    'calma_despues': 'Quita todos los efectos negativos, también a los demás.',
    'diluvio_electrico': 'Los dos relámpagos salen cuando ya ha empezado la lluvia.',
    'senor_tormentas': 'La nube cura a los tuyos mientras daña a los demás.',
    'manto_nubes': 'Solo para ti.',
    'frente_frio': 'Se para si el terreno cambia más de 6 bloques de altura.',
    'soldadura': 'De muy cerca. Es de lo que más quema de grado II.',
}
CIRCULO = {'mano': 'en la mano', 'pies': 'a tus pies', 'ambos': 'en la mano y a tus pies', 'objetivo': 'donde apuntas'}


def plano(h):
    """Visto desde arriba. La escala cambia para que quepa entero: un cuadro son 1, 2 o 4 bloques."""
    f = h['efecto']
    if f['tipo'] == 'multiple':
        f = max(f['efectos'], key=lambda q: (q['tipo'] != 'cadena', q.get('radio', 0)))
    t = f['tipo']
    propio = t in ('onda', 'propio', 'vuelo') or f.get('forma') == 'cupula' or f.get('en_lanzador')
    lejos = t in ('explosion', 'zona', 'meteoros', 'bloques') and not propio
    if t == 'propio' and not f.get('radio_aliados') or t in ('vuelo', 'impulso', 'parpadeo', 'invocar'):
        return ''
    r = f.get('radio_aliados') or (0 if t == 'cadena' else f.get('radio')) or 0
    r = f['ancho'] / 2 if f.get('forma') == 'muro' else r
    largo = {'cono': f.get('alcance', 0), 'fila': f.get('largo', 0), 'rayo': h['alcance'], 'cadena': h['alcance']}.get(t, 0)
    B = 11
    esc = next(k for k in (1, 2, 4, 8) if (r * 2 + 1) / k <= B + .01 and (largo + 1) / k <= B)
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
    if t in ('rayo', 'cadena'):
        via = {(5, y) for y in range(10 - largo // esc, 10)}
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
        return f'Nodo {e(n["nombre"])} del <a href="{pag_arbol(a)}">árbol {"de" if a["afinidad"] or a["fusion"] else ""} {e(a["nombre"])}</a>: {num(n["coste"])} de Poder, nivel {n["nivel"]}{r}'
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
        elif len({json.dumps({k: v for k, v in x.items() if k != 'radio'}, sort_keys=True) for x in vistos}) == 1:
            r = [num(x['radio']) for x in f['efectos']]
            filas = [('Golpes', f'{len(r)}, cada {num(f["cada_ticks"] / 20)} s'), ('Radio de cada uno', f'{", ".join(r[:-1])} y {r[-1]} bloques')] + [d for d in partes[0][1] if d[0] != 'Radio']
        else:
            filas = []
            for i, (_, d) in enumerate(partes, 1):
                filas += [(f'{n} ({"primero" if i == 1 else "después"})', v) for n, v in d]
    else:
        filas = detalle(f, h)
    filas += [('Círculo', CIRCULO[h['circulo']]), ('Cómo se consigue', conseguir(h))]
    pl = plano(h)
    return (f'<article class="hechizo{"" if pl else " sinplano"}" id="{h["id"]}"><header><h3>{e(h["nombre"])}</h3><p class="tipo">{CLASES[h["clase"]]}, grado {ROMANO[h["grado"]]}</p></header>'
            f'<div><p class="fuerte">{e(h["desc"])}</p>{ficha(datos)}{def_plana(filas)}{f'<p class="uso">{NOTAS[h["id"]]}</p>' if h["id"] in NOTAS else ''}</div>{pl}</article>')


def_plana = lambda xs: '<dl class="defs corta">' + ''.join(f'<div><dt>{n}</dt><dd>{d}</dd></div>' for n, d in xs) + '</dl>'
LEER = '<p>El daño y la cura son la base, en puntos de vida (2 son un corazón); <a href="combate.html">Daño y defensa</a> explica cuánto crecen. En los planos, el cuadro hueco eres tú mirando hacia arriba.</p>'
INTRO = {
    'fuego': ('Casi todo lo que toca se queda ardiendo.', 'No tiene curas de grupo potentes ni forma de sujetar a nadie. Flojea contra Agua y contra lo que es inmune al fuego.'),
    'agua': ('Mueve a los enemigos: los atrae, los lanza al aire o los aparta. Es la que más cura de más formas.', 'Pega menos que Fuego y Tierra en grado I. Flojea contra Rayo.'),
    'tierra': ('Aguanta. Levanta muros y cúpulas que se deshacen solos y golpea lento y fuerte.', 'Casi todo es lento o de corto alcance. Flojea contra Viento.'),
    'viento': ('Aparta, desvía proyectiles y desaparece. Tiene el único vuelo libre de grado I.', 'Hace poco daño hasta el grado II. Flojea contra Fuego.'),
    'rayo': ('Salta de un enemigo a otro. Cuantos más haya juntos, mejor.', 'Contra uno solo pega menos que Fuego o Tierra, y casi no aguanta golpes. Flojea contra Tierra.'),
    'metal': ('Corta, clava y se cubre. Da armadura solo por tenerla.', 'Es rara. Flojea contra Rayo y contra Espacio.'),
    'naturaleza': ('Ata, envenena y cura poco a poco. También llama a criaturas que pelean contigo.', 'Es rara. Sus daños tardan en hacer efecto. Flojea contra Fuego y contra Metal.'),
    'luz': ('Rayos rectos y curas. Aparece donde mira.', 'Es épica: solo le toca a 1 de cada 40. Contra Oscuridad pega más, y recibe más de ella.'),
    'oscuridad': ('Ciega, roba vida y se esconde. Cuanto más la usas, más fuerte pega y más caro sale.', 'Es épica. Cada hechizo suyo te sube la <a href="corrupcion.html">corrupción</a>. Contra Luz pega más, y recibe más de ella.'),
    'espacio': ('Te cambia de sitio, a ti y a los demás.', 'Es épica. Pide apuntar bien y saber dónde vas a caer. Flojea contra Oscuridad.')}
DON = {'fuego': 'inmune a las llamas', 'agua': 'nadas un 60 % más rápido', 'tierra': 'corres y saltas más sobre suelo natural', 'viento': 'corres y saltas más', 'rayo': 'golpeas y picas más deprisa, y los rayos no te dañan', 'metal': '+4 de armadura y cuesta empujarte', 'naturaleza': 'el hambre baja más despacio', 'luz': 'de día, al aire libre, te curas solo', 'oscuridad': 'a oscuras pegas más', 'espacio': 'alcanzas más lejos con las manos'}
for a in AF:
    suyos = sorted((h for h in HECHIZOS if h['afinidad'] == a and not h.get('fusion')), key=lambda h: (h['grado'], h['nombre']))
    porclase = [(cn, [h for h in suyos if h['clase'] == c]) for c, cn in CLASES.items()]
    resumen = cuadro(['Hechizo', 'Clase', 'Grado', 'Maná', 'Espera', 'Qué hace'], [(f'<a href="#{h["id"]}">{e(h["nombre"])}</a>', CLASES[h['clase']], ROMANO[h['grado']], num(h['coste_mana']), num(h['enfriamiento'], 1) + ' s', e(h['desc'])) for _, hs in porclase for h in hs], (3, 4))
    fus = [f'<a href="fusion-{f}.html">{n}</a> (con {AF[y if x == a else x]})' for f, (n, x, y) in FUSIONES.items() if a in (x, y)]
    pagina(a, AF[a], f'Los {len(suyos)} hechizos de {AF[a]}, con daño, zona, duración, coste, enfriamiento y cómo conseguir cada uno.',
           f'{ficha([("Vence a", afs(VENCE[a])), ("Pierde contra", afs(VENCIDA[a])), ("Siempre activo", DON[a]), ("Fusiones", ", ".join(fus)), ("Árbol", f"<a href={chr(34)}arboles.html#{a}{chr(34)}>{next(len(x['nodos']) for x in ARBOLES if x['id'] == a)} nodos</a>")])}<p>{INTRO[a][1]}</p>'
           + sec('De un vistazo', resumen) + ''.join(sec(cn, (LEER if i == 0 else '') + ''.join(ficha_h(h) for h in hs), ancla(cn)) for i, (cn, hs) in enumerate(porclase)),
           entrada=INTRO[a][0], clase=a, subs=[('De un vistazo', 'de-un-vistazo')] + [(h['nombre'], h['id']) for _, hs in porclase for h in hs])
for h in HECHIZOS:
    EXTRA.append((h['nombre'], f'{pag_hechizo(h)}#{h["id"]}', f'Hechizo de {FUSIONES[h["fusion"]][0] if h.get("fusion") else AF[h["afinidad"]]}', h['desc']))

# --- Buscador ---
nec = {c: i for i, c in enumerate(CLASES)}
filas, atr = [], []
for h in sorted(HECHIZOS, key=lambda h: (bool(h.get('fusion')), list(AF).index(h['afinidad']), h['grado'], nec[h['clase']], h['nombre'])):
    quien = f'<a href="fusion-{h["fusion"]}.html">{FUSIONES[h["fusion"]][0]}</a>' if h.get('fusion') else af(h['afinidad'])
    filas.append((f'<a href="{pag_hechizo(h)}#{h["id"]}">{e(h["nombre"])}</a>', quien, CLASES[h['clase']], ROMANO[h['grado']], num(h['coste_mana']), num(h['enfriamiento'], 1) + ' s', e(h['desc'])))
    atr.append((h['afinidad'] if not h.get('fusion') else 'fusion', h['clase'], h['grado'], h['coste_mana'], h['enfriamiento']))
tabla = cuadro(['Hechizo', 'De', 'Clase', 'Grado', '<button type="button" class="ord" data-ord="mana">Maná</button>', '<button type="button" class="ord" data-ord="espera">Espera</button>', 'Qué hace'], filas, (4, 5))
it = iter(atr)
cab_, cue_ = tabla.split('<tbody>')
cue_ = re.sub('<tr>', lambda m: (lambda x: f'<tr data-de="{x[0]}" data-clase="{x[1]}" data-grado="{x[2]}" data-mana="{x[3]}" data-espera="{x[4]}">')(next(it)), cue_)
bot = lambda g, v, n: f'<button type="button" data-grupo="{g}" data-valor="{v}" aria-pressed="false">{n}</button>'
pagina('hechizos', f'Los {len(HECHIZOS)} hechizos', f'Tabla de los {len(HECHIZOS)} hechizos con filtros por afinidad, clase y grado, y orden por maná o enfriamiento.', f'''
<div class="filtros solojs"><div><label for="buscar">Contiene</label><input id="buscar" type="search" placeholder="cura, muro, 8 s…" autocomplete="off"></div>
<fieldset><legend>De</legend>{''.join(bot('de', a, n) for a, n in AF.items())}{bot('de', 'fusion', 'Fusión')}</fieldset>
<fieldset><legend>Clase</legend>{''.join(bot('clase', c, n) for c, n in CLASES.items())}</fieldset>
<fieldset><legend>Grado</legend>{''.join(bot('grado', g, ROMANO[g]) for g in sorted({h['grado'] for h in HECHIZOS}))}</fieldset></div>
<p id="cuenta" role="status">{len(HECHIZOS)} hechizos</p>
<div class="hechizos">{cab_}<tbody>{cue_}</div>''', entrada='Diez de grado I por afinidad y, en cada árbol, unos veinticinco más repartidos en ramas. Pulsa «Maná» o «Espera» para ordenar.')

# --- Árboles ---
RAMAS = [('', 'Tronco'), ('ataque', 'Ataque'), ('defensa', 'Defensa'), ('curacion', 'Curación'), ('invocacion', 'Invocación')]
por_ramas = lambda a: bool(a['afinidad'] or a['fusion'])


def alcanza(a):
    """Nodos y Poder que se pueden tener a la vez: tronco, dos ramas y su mezcla. Lo menos y lo más."""
    de = lambda r: [n for n in a['nodos'] if (n.get('rama') or '') == r]
    r = [k for k, _ in RAMAS[1:]]
    l = [de('') + de(x) + de(y) + de(f'{x}+{y}') for i, x in enumerate(r) for y in r[i + 1:]]
    return min(map(len, l)), max(map(len, l)), min(sum(n['coste'] for n in q) for q in l), max(sum(n['coste'] for n in q) for q in l)


def arbol(a):
    ns = a['nodos']; N = {n['id']: i for i, n in enumerate(ns, 1)}
    x0, x1, y1 = min(n['x'] for n in ns), max(n['x'] for n in ns), max(n['y'] for n in ns)
    paso = 1.35 if por_ramas(a) else 3
    px = lambda n: round((n['x'] - x0) * paso + 1, 2); py = lambda n: n['y'] * 3 + 1
    lin = ''
    for n in ns:
        for q in n['requiere']:
            m = next(k for k in ns if k['id'] == q)
            if n.get('rama') and not m.get('rama'): continue
            if '+' in (n.get('rama') or '') and m['rama'] != n['rama']: continue
            if m['y'] == n['y']:
                lin += f'M{px(m) + 2} {py(m) + 1}H{px(n)}'; continue
            lin += f'M{px(m) + 1} {py(m) + 2}V{(py(m) + 2 + py(n)) / 2}H{px(n) + 1}V{py(n)}'
    caj = ''.join(f'<rect class="franja" x="{min(px(n) for n in de) - .3}" y="{min(py(n) for n in de) - .3}" width="{max(px(n) for n in de) - min(px(n) for n in de) + 2.6}" height="{max(py(n) for n in de) - min(py(n) for n in de) + 2.6}"/>' for r, _ in RAMAS[1:] for de in [[n for n in ns if n.get('rama') == r]] if de)
    caj += ''.join(f'<rect class="{"h" if n.get("hechizo") else ""}" x="{px(n)}" y="{py(n)}" width="2" height="2"/><text class="{"h" if n.get("hechizo") else ""}" x="{px(n) + 1}" y="{py(n) + 1.55}">{N[n["id"]]}</text>' for n in ns)
    filas = []
    for n in ns:
        da = hech(n['hechizo']) if n.get('hechizo') else e(n['da'].replace('+1 cargas', '+1 carga').replace('+1 saltos', '+1 salto').replace('+1 hechizos', '+1 hechizo').replace(': Ojo de Ámbar', '').replace(': Mirada Velada', ''))
        pide = (['nodo\u00a0' + ' y '.join(str(N[q]) for q in n['requiere'])] if n['requiere'] else []) + ([f'Ascensión {ROMANO[n["ascension"]]}'] if n.get('ascension') else []) + ([f'{n["comprados"]} nodos'] if n.get('comprados') else [])
        filas.append((f'{N[n["id"]]}. {e(n["nombre"])}', da, num(n['coste']), n['nivel'], n['reino'], ', '.join(pide) or 'nada'))
    ancho = f'{(x1 - x0) * paso + 4:g}'
    if a['ojo'] == 'velada':
        abre = 'Solo lo ve quien tiene la <a href="ojos.html#velada">Mirada Velada</a>, desde el principio.'
    elif a['ojo']:
        abre = 'Cada uno de los nueve ojos normales tiene el suyo, con la misma forma y los mismos nodos. Solo ves el de los ojos que tienes, y sus bonos solo cuentan con ese ojo. «Fuerza» es la del efecto de cada uno: está en <a href="ojos.html">Ojos místicos</a>.'
    else:
        abre = {'ojos': 'Se abre al tener un ojo místico y llegar al reino 3.'}.get(a['id'], f'Se abre con {af(a["fusion"][0])} y {af(a["fusion"][1])}.' if a['fusion'] else f'Se abre con la afinidad {af(a["afinidad"])}.' if a['afinidad'] else 'Abierto desde el principio.')
    if por_ramas(a):
        def tabla(r, nom):
            q = [f for n, f in zip(ns, filas) if (n.get('rama') or '') == r]
            return f'<h3>{nom}</h3>' + cuadro(['Nodo', 'Qué da', 'Poder', 'Nivel', 'Reino', 'Antes'], q, (2, 3, 4))
        n0, n1, p0, p1 = alcanza(a)
        mez = [f for n, f in zip(ns, filas) if '+' in (n.get('rama') or '')]
        return sec('Su árbol' if a['fusion'] else e(a['nombre']), f'<p>{abre} Con el tronco, dos ramas y su mezcla son {n1} nodos, y entre {num(p0)} y {num(p1)} de Poder según cuáles elijas. <a href="arboles.html#ramas">Cómo van las ramas</a>.</p><div class="ramas porramas"><svg class="dibujo {a["afinidad"] or ""}" viewBox="0 0 {ancho} {y1 * 3 + 4}" role="img" aria-label="Forma del árbol: {len(ns)} nodos en cuatro ramas, de izquierda a derecha ataque, defensa, curación e invocación. Debajo, las mezclas."><path d="{lin}"/>{caj}</svg></div>'
                   + ''.join(tabla(r, nom) for r, nom in RAMAS) + '<h3>Mezclas</h3>' + cuadro(['Nodo', 'Qué da', 'Poder', 'Nivel', 'Reino', 'Antes'], mez, (2, 3, 4)), 'arbol' if a['fusion'] else a['id'])
    return sec('Su árbol' if a['fusion'] else 'El árbol de tu ojo' if a['ojo'] and a['ojo'] != 'velada' else e(a['nombre']), f'<p>{abre} Entero cuesta {num(sum(n["coste"] for n in ns))} de Poder.</p><div class="ramas"><svg class="dibujo {a["afinidad"] or ""}" viewBox="0 0 {(x1 - x0) * 3 + 4} {y1 * 3 + 4}" role="img" aria-label="Forma del árbol: {len(ns)} nodos. La tabla dice de cuál depende cada uno."><path d="{lin}"/>{caj}</svg>'
               + cuadro(['Nodo', 'Qué da', 'Poder', 'Nivel', 'Reino', 'Antes'], filas, (2, 3, 4)) + '</div>', 'arbol' if a['fusion'] else a['id'])

# --- Fusiones ---
de_fusion = lambda f: sorted((h for h in HECHIZOS if h.get('fusion') == f), key=lambda h: h['grado'])
A_ID = {a['id']: a for a in ARBOLES}
pagina('fusiones', 'Fusiones', f'Las {len(FUSIONES)} fusiones y sus {sum(1 for h in HECHIZOS if h.get("fusion"))} hechizos: qué afinidades piden, cuánto cuestan y qué hacen.', f'''
{sec('Cuál sale de cada pareja', P('Busca tu afinidad en una fila y la otra en una columna.') + '<div class="rueda" tabindex="0" role="region" aria-label="Fusión de cada pareja"><table class="parejas"><thead><tr><th scope="col">Con</th>' + ''.join(f'<th scope="col">{af(a)}</th>' for a in AF) + '</tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{af(a)}</th>' + ''.join('<td data-t="' + AF[b] + '">' + next((f'<a href="fusion-{f}.html">{n}</a>' for f, (n, x, y) in FUSIONES.items() if {x, y} == {a, b}), '') + '</td>' for b in AF) + '</tr>' for a in AF) + '</tbody></table></div>', 'parejas')}
{sec('Cómo se abren', P('Necesitas las dos afinidades, aunque una esté al 60 %. Entonces aparece su rueda en el mapa de habilidades, repartida en <a href="arboles.html#ramas">cuatro ramas</a>, de las que puedes abrir dos. No pide ningún hechizo de las dos afinidades: da igual en qué ramas te hayas especializado. Empieza en el nivel 12 y su definitiva llega en el 70. El árbol de cada una está en su página.', 'Los nodos de una fusión solo mejoran los hechizos de esa fusión. Cada hechizo lo pone la afinidad de las dos a la que mejor se le da, y las invocaciones traen criaturas de ambas.', 'Desde el reino 3 gastan además <a href="recursos.html#esencia">esencia</a>: 10 los de grado II, 20 los de grado III, 30 los de grado IV, 40 los de grado V y 50 las definitivas. El daño de una fusión crece con tus estadísticas, con los nodos de su árbol y con los de una sola de sus afinidades: la que pone en su ficha.', 'La segunda afinidad se consigue al despertar, con un <a href="runas.html#grimorios">grimorio</a> o con una <a href="ascension.html">Ascensión</a>. Si una de las dos la has aprendido en un grimorio, el árbol y sus hechizos solo funcionan mientras lo llevas equipado.', 'Las que llevan Oscuridad suben la <a href="corrupcion.html">corrupción</a>.'))}
{sec('Todas', cuadro(['Fusión', 'Necesita', 'Hechizos'], [(f'<a href="fusion-{f}.html">{n}</a>', f'{af(a)} y {af(b)}', ', '.join(hech(h['id']) for h in de_fusion(f))) for f, (n, a, b) in FUSIONES.items()]))}''',
    entrada='Dos afinidades abren un árbol nuevo con hechizos que no salen de ninguna de las dos por separado. Hay una por cada pareja.')
HIJAS['fusiones'] = [f'fusion-{f}' for f in FUSIONES]
for f, (n, a, b) in FUSIONES.items():
    hs = de_fusion(f)
    pagina(f'fusion-{f}', n, f'Los {len(hs)} hechizos de {n}, la fusión de {AF[a]} y {AF[b]}, y su árbol.',
           sec('De un vistazo', cuadro(['Hechizo', 'Clase', 'Grado', 'Maná', 'Espera', 'Qué hace'], [(f'<a href="#{h["id"]}">{e(h["nombre"])}</a>', CLASES[h['clase']], ROMANO[h['grado']], num(h['coste_mana']), num(h['enfriamiento'], 1) + ' s', e(h['desc'])) for h in hs], (3, 4)))
           + sec('Hechizos', LEER + ''.join(ficha_h(h).replace('<dl class="defs corta">', f'<dl class="defs corta"><div><dt>Crece con</dt><dd>{AF[h["afinidad"]]}</dd></div>', 1) for h in hs))
           + arbol(A_ID[f]), entrada=f'Fusión de {af(a)} y {af(b)}. <a href="fusiones.html">Cómo se abren las fusiones</a>.')


DUDAS = {'Más daño': 'Foco y la rama de Ataque en tu afinidad, y Calma en Espíritu. Más adelante, Filo de la mente', 'Subir más deprisa': 'Respirar, Hondura, Vacío y Raíz del loto en Meditación', 'Aguantar más': 'Fibra, Piel dura, Hueso de hierro y Corazón fuerte en Cuerpo', 'Lanzar más veces': 'Canal y Ahorro en Meridianos, Fluidez en tu afinidad y Memoria en Espíritu, que además da más hechizos por hueco', 'Moverte mejor': 'Segundo impulso y Salto en el aire en Cuerpo', 'Sacar partido a una fusión': 'Foco y el primer paso de las dos ramas que quieras', 'Ver más con la Mirada Velada': 'Tanteo, Contar pasos y Rumor en su árbol'}
nn = sum(len(a['nodos']) for a in ARBOLES)
pagina('arboles', 'Árboles de habilidades', f'Los {len(ARBOLES)} árboles con sus {nn} nodos: qué da cada uno, cuánto Poder cuesta y qué pide.', f'''
{sec('Qué comprar primero', cuadro(['Si quieres', 'Empieza por'], list(DUDAS.items())) + P('Se compran con el <a href="poder.html">Poder</a> de cada árbol, meditando o en el Mundo Interior. No se pueden devolver. En los dibujos, los cuadros claros dan un hechizo.'))}
{sec('El mapa', P('Todos tus árboles están en un solo mapa: tú en el centro, los del cuerpo alrededor y una rueda por cada afinidad y cada fusión. Solo salen los que ya puedes tocar.', 'Arrastra para moverte y usa la rueda del ratón para acercarte. Un clic en un árbol lejano te lleva a él. De cerca, un clic en un nodo lo compra: los que brillan en dorado son los que puedes pagar ya.') + foto('mapa', 'Mapa de habilidades con el jugador en el centro y tres ruedas de magia: Fuego, Agua y Vapor', 'El mapa entero con Fuego, Agua y su fusión, Vapor.') + foto('mapa_fuego', 'El árbol de Fuego de cerca, con las ramas de Defensa e Invocación empezadas', 'Fuego, de cerca.'))}
{sec('Las ramas', P('Los árboles de las afinidades y de las fusiones tienen un tronco común y cuatro ramas: Ataque, Defensa, Curación e Invocación. <b>Solo puedes abrir dos en cada árbol</b>, y no se cambian: una rama queda elegida al comprar su primer nodo.', 'Entre cada dos ramas hay una mezcla, con un hechizo que hace las dos cosas. La tuya es la de las dos que elijas.', 'Las cuatro miden lo mismo en todas las afinidades y fusiones: cuatro hechizos, de grado II a V. Ninguna magia te empuja hacia una rama; el camino lo eliges tú.', 'Cada árbol es aparte: puedes ir a Ataque e Invocación en una afinidad y a Defensa y Curación en otra. Para empezar de nuevo hace falta una <a href="objetos.html#piedra-del-renacer">Piedra del Renacer</a>.') + def_([('Ataque', 'Sus nodos sueltos dan daño y menos espera.'), ('Defensa', 'Armadura, vida y defensas que duran más.'), ('Curación', 'Curas más fuertes, regeneración y menos coste.'), ('Invocación', 'Criaturas más fuertes, con más vida, que duran más. El último nodo añade una a cada invocación.')]), 'ramas')}
{''.join(arbol(a) for a in ARBOLES if a['ojo'] in (None, 'ambar', 'velada') and not a['fusion'])}
{sec('Los de las fusiones', P('Están en la página de cada una: ' + ', '.join(f'<a href="{pag_arbol(a)}">{e(a["nombre"])}</a>' for a in ARBOLES if a['fusion']) + '.'))}''', entrada=f'{len(ARBOLES)} árboles y {nn} nodos. Los de afinidad y los de fusión van por ramas y tienen todos la misma forma; cambian los hechizos. Los de los nueve ojos normales son iguales.')
for a in ARBOLES:
    if a['id'] in ('fuego', 'vapor', 'ojo_ambar') or not a['afinidad'] and not a['fusion'] and a['ojo'] in (None, 'velada'):
        for n in a['nodos']:
            if not n.get('hechizo'):
                EXTRA.append((n['nombre'], pag_arbol(a), 'Nodo' + ('' if a['afinidad'] else ' de fusión' if a['fusion'] else ' de tu ojo' if a['ojo'] == 'ambar' else f' de {a["nombre"]}'), n['da'].replace(': Ojo de Ámbar', '').replace(' de Fuego', '').replace(' de Vapor', ' de esa fusión')))
