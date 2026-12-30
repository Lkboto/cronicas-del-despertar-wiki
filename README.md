# Wiki de Crónicas del Despertar

Web en español con la guía de **Crónicas del Despertar**, un mod de magia para Minecraft Java (NeoForge 26.1.2) que está en desarrollo: https://lkboto.github.io/cronicas-del-despertar-wiki/

Aquí solo está la wiki. El código del mod no es público y todavía no hay descarga.

## Cambiar la wiki

- Los datos (`datos/*.json`: hechizos, árboles, objetos y textos) se sacan del mod con una herramienta suya. No se editan a mano.
- Los textos están en `wiki/`:
  - `inicio.py`: portada, primeros pasos, controles, camino por reinos y mensajes del juego.
  - `mecanicas.py`: meditar, lanzar, daño, recursos, reinos, poder, afinidades, Rueda del Destino, ascensión, Mundo Interior, movimiento y ojos.
  - `hechizos.py`: tabla de hechizos, afinidades, fusiones y árboles.
  - `saberes.py`: artefactos, habilidades, conjuros propios, corrupción y encargos.
  - `mundo.py`: criaturas, moradores, jefes, Brechas, lugares, objetos, runas, arcanista, ajustes y hoja de ruta.
  - `base.py`: índice lateral, buscador y piezas comunes. Aquí está también la fecha de los datos.
- El aspecto está en `recursos/estilo.css`; el buscador, las acciones de la portada y las calculadoras, en `recursos/wiki.js`.
- Los dibujos de `recursos/objetos/` y `recursos/movimientos/` son texturas del mod.
- Después de un cambio, ejecuta `python generar.py` (Python 3.12 o posterior, sin instalar nada) y sube también los `.html` y `recursos/indice.js` que genera.

## Créditos

- Tipografías: Jersey 10 y Atkinson Hyperlegible, con sus licencias en `recursos/`.
- No es un producto oficial de Minecraft. No está aprobado por Mojang ni por Microsoft, ni asociado con ellos.
