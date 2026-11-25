*[English version](Reviewing-points)*

# Revisar puntos

Al terminar el análisis, los resultados salen en la pestaña **📍 Verdad terreno**. El
desplegable **🧭 Modelo usado y acierto con tus puntos de campo** dice qué modelo ha dado la
probabilidad y, si hay puntos de campo, cuántos borreguiles y ausencias acierta.

## Quién revisa

Encima de las pestañas de resultados puedes escribir **quién revisa** y elegir su **perfil**
(estudiante, gestor/a o investigador/a). Se apuntan en cada punto que verifiques o añadas en el
mapa, junto con la **certidumbre** que indiques al hacerlo. Todo es opcional y sale en las
descargas (`observer`, `expertise`, `certainty`).

## Las cinco pestañas

| Pestaña | Para qué |
|---|---|
| **Mapa de los puntos** | Todos los puntos, coloreados por su resultado. Con **➕ Añadir puntos pinchando en el mapa** añades sitios que conoces. |
| **Revisar puntos** | La tabla de puntos. Al seleccionar uno sale su ficha y puedes verificarlo, quitarlo o revisar su tipo. |
| **Resumen de los puntos** | Lo que ha encontrado la app: el reparto de probabilidades (dos grupos separados quieren decir que el modelo distingue bien); cuántos puntos hay de cada resultado, y los tipos de borreguil (ambiente, humedad y pureza), cada categoría con su color, el mismo en toda la app: arroyo verde, laguna azul, ladera amarillo verdoso. |
| **Variables del modelo** | En qué se fija el modelo: el peso de cada variable y, debajo, las que más pesan comparadas entre grupos, en cajas, curvas de distribución, diferencia estandarizada de medianas o dos a la vez: borreguil frente a no borreguil, o por humedad o ambiente. |
| **Descargas** | Excel, CSV, `puntos.geojson` (para volver a cargar tu trabajo) y el mapa en HTML. |

## La ficha de un punto

Al seleccionar una fila en **Revisar puntos**:

- **Lo que más pesa en el modelo**: el valor del punto en las variables que más pesan.
- **📈 Este punto frente a los borreguiles verdaderos**: para cada variable, dónde cae el punto
  entre los borreguiles con los que aprendió el modelo (de 0 a 100). La franja verde es la
  mitad central de ellos; el **rombo rojo**, el no borreguil típico. Si el punto está más cerca
  del rombo que de la franja, se parece más a un no borreguil.
- La **ortofoto** con el píxel de 10 m del punto (recuadro amarillo).

## Revisar: sí o no, y el tipo

Con uno o varios puntos seleccionados, junto al mapa del punto sale la revisión, en dos pasos:

1. **¿Es borreguil?** **Sí**, **No** o **No estoy seguro** (queda como dudoso: no entrena).
   Puedes indicar la **certidumbre**: **alta** (no hay duda), **media** (hay alguna duda) o
   **baja** (es lo más probable, pero hay bastante duda).
2. **Tipo**, solo si es sí (ver abajo).

**Mira el píxel, no solo el punto.** Decide por lo que hay dentro del recuadro amarillo (el
píxel de 10 m del que aprende el mapa); el detector de puntos promedia además unos 50 m
alrededor. Si el píxel es casi todo roca o agua, dilo en la pureza o marca **No estoy seguro**.
En el mapa del punto van en azul los ríos y arroyos de OpenStreetMap, y debajo, a cuántos
metros está el más cercano (para «arroyo», 30 m o menos).

**💾 Guardar la revisión** guarda las dos cosas a la vez. **↩ Deshacer** deshace la última
revisión y **🗑 Quitar del análisis** quita los puntos del mapa, la tabla y las descargas.

Los verificados cuentan para medir cuánto acierta el modelo. En **🧭 Modelo usado…**, el
desplegable **Acierto según la certidumbre y el perfil de quien revisa** separa los aciertos:
si el modelo falla sobre todo en los puntos de certidumbre baja, puede que el error esté en la
etiqueta y no en el modelo.

## El tipo

Al decir que **sí**, se enciende el tipo, con lo que propone la app ya puesto:

- **Ambiente**: arroyo, laguna o ladera, por la cercanía a lagunas y a los ríos y arroyos de
  OpenStreetMap.
- **Humedad**: húmedo o seco, por el NDMI.
- **Pureza**: cuánto verde hay en el píxel de 10 m, según su NDVI de inicio de verano. Es
  **puro** si llega al 75 %; si no, **mixto-agua** si el píxel es agua o toca agua, y
  **mixto-roca** si no. Necesita Earth Engine.

Déjalo si lo ves bien mirando la ortofoto, corrígelo si no, o elige **No lo he podido ver**
(ese nivel no cuenta como revisado). Solo los tipos revisados sirven para entrenar el mapa de
tipos.

## Añadir puntos pinchando en el mapa

En **Mapa de los puntos**, activa **➕ Añadir puntos pinchando en el mapa**, pincha donde sepas
si hay borreguil y contesta **✓ Aquí hay borreguil**, **✗ Aquí no hay** o **? No estoy seguro**
(con la certidumbre, si quieres). La app lee solo ese punto y dice qué opinaba el modelo antes
de saber tu respuesta. Es útil en un taller con quien conoce el terreno.

## Reentrenar el modelo con tus puntos

En el panel lateral, **Modelo de partida**, marca **Sumar mis puntos a los del modelo y
reentrenarlo**. La app vuelve a entrenar el modelo con los 769 puntos de Sierra Nevada y todos
tus puntos con etiqueta, en el momento y sin volver a ejecutar. Mientras esté marcada, se
reentrena cada vez que verificas o añades un punto, y **🧭 Modelo usado…** compara el acierto
en tus puntos con y sin ellos. Para usarlo otro día: **💾 Guardar el modelo reentrenado**, debajo
de las pestañas.

**Siguiente paso:** [Mapa de borreguil](Mapa-de-borreguil).
