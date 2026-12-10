*[English version](Reviewing-points)*

# Revisar puntos

Al terminar el análisis, los resultados salen en la pestaña **📍 Verdad terreno**. El
desplegable **🧭 Modelo usado y acierto con tus puntos de campo** dice qué modelo ha dado la
probabilidad y, si hay puntos de campo, cuántos pastos húmedos de alta montaña y ausencias acierta.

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
| **Resumen de los puntos** | Lo que ha encontrado la app: el reparto de probabilidades (dos grupos separados quieren decir que el modelo distingue bien); cuántos puntos hay de cada resultado, y los tipos de pasto húmedo de alta montaña (ambiente, humedad y homogeneidad), cada categoría con su color, el mismo en toda la app: arroyo verde, laguna azul, ladera amarillo verdoso. |
| **Variables del modelo** | En qué se fija el modelo: el peso de cada variable y, debajo, las que más pesan comparadas entre grupos, en cajas, curvas de distribución, diferencia estandarizada de medianas o dos a la vez: pasto húmedo de alta montaña frente a lo que no lo es, o por humedad o topografía. |
| **Descargas** | Excel, CSV, `puntos.geojson` (para volver a cargar tu trabajo) y el mapa en HTML. |

## La ficha de un punto

Al seleccionar una fila en **Revisar puntos**:

- **Lo que más pesa en el modelo**: el valor del punto en las variables que más pesan.
- **📈 Este punto frente a los pastos húmedos de alta montaña verdaderos**: para cada variable, dónde cae el punto
  entre los pastos húmedos de alta montaña con los que aprendió el modelo (de 0 a 100). La franja verde es la
  mitad central de ellos; el **rombo rojo**, el punto típico que no es pasto húmedo de alta montaña. Si el punto
  está más cerca del rombo que de la franja, se parece más a lo que no es pasto húmedo de alta montaña.
- La **ortofoto** con el píxel de 10 m del punto (recuadro amarillo).

## Revisar: sí o no, y el tipo

Con uno o varios puntos seleccionados, junto al mapa del punto sale la revisión, en dos pasos:

1. **¿Es pasto húmedo de alta montaña?** **Sí**, **No** o **No estoy seguro** (queda como dudoso: no entrena).
   Puedes indicar la **certidumbre**: **alta** (no hay duda), **media** (hay alguna duda) o
   **baja** (es lo más probable, pero hay bastante duda).
2. **Tipo**, solo si es sí (ver abajo).

**Mira el píxel, no solo el punto.** Decide por lo que hay dentro del recuadro amarillo (el
píxel de 10 m del que aprende el mapa); el detector de puntos promedia además unos 50 m
alrededor. Si el píxel es casi todo roca o agua, márcalo como heterogéneo o marca **No estoy seguro**.
En el mapa del punto van en azul los ríos y arroyos de OpenStreetMap, y debajo, a cuántos
metros está el más cercano (para «arroyo», 30 m o menos).

**Guardar y siguiente punto** guarda las dos cosas a la vez y pasa al siguiente. **↩ Deshacer** deshace la última
revisión y **🗑 Quitar del análisis** quita los puntos del mapa, la tabla y las descargas.

**Comentario.** Debajo del tipo hay un cuadro **Comentario (opcional)** para apuntar lo que quieras del punto (qué se ve en la ortofoto, por qué hay dudas). Se guarda con la revisión y sale en las descargas: columna `notes` del GeoJSON y «Comentario» del Excel. Con varios puntos seleccionados se aplica a todos; si se deja vacío, cada punto conserva el suyo.

**Ordenar y seleccionar.** Encima de la lista de puntos se elige qué puntos salen y en qué orden: *Sin revisar*, *Dudosos primero*, *Todos*, *Probabilidad, de menos a más* y *Probabilidad, de más a menos*. Con puntos marcados en la tabla, al pinchar en el mapa en uno de ellos se quita de la selección, y al pinchar en otro se añade (los seleccionados llevan un aro blanco). **Deseleccionar puntos**, junto a «N puntos seleccionados», los quita todos y deja abierto el punto que se estaba mirando.

Los verificados cuentan para medir cuánto acierta el modelo. En **🧭 Modelo usado…**, el
desplegable **Acierto según la certidumbre y el perfil de quien revisa** separa los aciertos:
si el modelo falla sobre todo en los puntos de certidumbre baja, puede que el error esté en la
etiqueta y no en el modelo.

## El tipo

Al decir que **sí**, se enciende el tipo, con lo que propone la app ya puesto:

- **Topografía**: arroyo, laguna o ladera, por la cercanía a lagunas y a los ríos y arroyos de
  OpenStreetMap.
- **Humedad**: **húmedo** si el NDMI medio del punto (la humedad de la vegetación) pasa de
  **0,100**; si no, **seco**. Es un valor fijo, puesto para Sierra Nevada.
- **Homogeneidad del píxel**: cuánto verde hay en el píxel de 10 m, según su NDVI de inicio de verano. Es
  **homogéneo** si llega al 75 %; si no, **heterogéneo con agua** si el píxel es agua o toca agua, y
  **heterogéneo con roca** si no. Necesita Earth Engine.

Déjalo si lo ves bien mirando la ortofoto, corrígelo si no, o elige **No lo he podido ver**
(ese nivel no cuenta como revisado). Lo revisado no se pisa nunca y se aprovecha en dos
sitios:

- **El mapa de tipos** aprende la humedad solo de los pastos húmedos de alta montaña con la humedad revisada. Se
  entrena al hacer el mapa ([Hacer el mapa](Hacer-el-mapa)), no al guardar cada
  revisión.
- **La homogeneidad de los demás puntos**: con 5 o más puntos revisados como **homogéneo**, la app toma
  su verdor como «todo verde», y así la homogeneidad se propone con tu criterio.

### Fuera de Sierra Nevada

El tipo sale de reglas pensadas en Sierra Nevada. En otras montañas conviene revisarlo:

- **Humedad**: el 0,100 es fijo. En una zona más lluviosa o más seca puede salir húmedo, o
  seco, casi todo. Revisa la humedad de algunos puntos de los dos tipos: el mapa de tipos la
  aprende de lo que revises.
- **Topografía**: las capas de lagunas y de ríos y arroyos de la app solo cubren Sierra Nevada.
  Fuera, un punto es de laguna solo si se ve agua cerca, y los ríos se descargan de
  OpenStreetMap al analizar; si no se pueden descargar, «arroyo» se decide solo por la
  pendiente.
- **Homogeneidad del píxel**: mira el verde y el agua del propio píxel, así que funciona mejor fuera. Con 5 o
  más puntos revisados como **homogéneo**, se ajusta a tu zona.

## Añadir puntos pinchando en el mapa

En **Mapa de los puntos**, activa **➕ Añadir puntos pinchando en el mapa**, pincha donde sepas
si hay pasto húmedo de alta montaña y contesta **Aquí hay pasto húmedo de alta montaña**, **Aquí no hay** o **No estoy seguro/a**
(con la certidumbre, si quieres). La app lee solo ese punto y dice qué opinaba el modelo antes
de saber tu respuesta. Es útil en un taller con quien conoce el terreno.

## Entrenar el modelo con tus puntos

En el panel de **1 · Analizar**, debajo del modelo, **¿Usar tus puntos para entrenar el
modelo?** tiene tres respuestas:

- **No, usar el modelo como está** (de entrada): tus puntos solo sirven para ver cuánto acierta.
- **Sí, sumar mis puntos a los del modelo (reentrenar)**: el modelo vuelve a aprender con sus
  769 puntos de Sierra Nevada y todos tus puntos con etiqueta. Va bien aunque tengas pocos.
- **Sí, hacer un modelo nuevo solo con mis puntos (desde cero)**: un modelo nuevo que aprende
  solo de tus puntos, con las variables del modelo elegido (así eliges su tipo). Necesita al
  menos 15 de pasto húmedo y 15 sin él; mejor 100 o más.

Con una respuesta «Sí», el modelo se vuelve a entrenar en el momento, sin volver a analizar, y
cada vez que verificas o añades un punto; la tarjeta **Modelo usado** de Resultados compara el
acierto en tus puntos. Para usarlo otro día: Resultados → **Descargas** → **Guardar el modelo
reentrenado** (o **nuevo**). El modelo guardado guarda también tus puntos: si otro día lo eliges
y lo vuelves a reentrenar, se suman a los nuevos.

Al guardar una revisión, solo se reentrena si cambia el **sí o el no**. Este modelo aprende
únicamente si hay pasto húmedo de alta montaña; el tipo lo proponen las reglas de
[El tipo](#el-tipo). Si solo cambias la topografía, la humedad o la homogeneidad, no tiene nada nuevo
que aprender.

**Siguiente paso:** [Hacer el mapa](Hacer-el-mapa).
