"""Genera la wiki.  Uso: python generar.py   (Python 3.12 o posterior, sin instalar nada)

Los datos salen de datos/*.json y los textos están en wiki/:
  inicio.py     portada, primeros pasos, controles, camino por reinos y mensajes
  mecanicas.py  meditar, lanzar, daño, recursos, reinos, poder, afinidades, ascensión, mundo interior, movimiento y ojos
  hechizos.py   tabla, afinidades, fusiones y árboles
  saberes.py    artefactos, habilidades, conjuros propios, corrupción y encargos
  mundo.py      criaturas, jefes, Brechas, estructuras, lugares, objetos, runas, arcanista, ajustes y hoja de ruta
  base.py       índice lateral, buscador y piezas comunes
"""
from wiki import inicio, mecanicas, saberes, hechizos, mundo  # noqa: F401  (cada módulo registra sus páginas)
from wiki.base import montar

print('Páginas: %d. Entradas del buscador: %d.' % montar())
