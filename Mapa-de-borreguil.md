*[English version](Borreguil-map)*

# Mapa de borreguil

En la pestaña **🌿 Mapa Modelo RF** se entrena un modelo con **tus puntos revisados** y se hace
el **mapa de tu zona**, píxel a píxel (10 m). Necesita Earth Engine.

Arriba eliges **qué quieres cartografiar**:

| Opción | Categorías |
|---|---|
| **Borreguil sí o no** (la que viene elegida) | borreguil · no borreguil |
| Humedad | húmedo · seco |
| Ambiente y humedad | arroyo, laguna o ladera, y dentro de cada uno húmedo o seco |

Una línea de estado dice por dónde va cada paso. Los pasos van en orden, cada uno en su
pestaña.

## 1 · Datos

- **Muestras**: qué puntos sirven y con qué categoría. En **borreguil sí o no** cuenta cada punto
  verificado como borreguil o no borreguil (de campo, verificado en la app o añadido en el
  mapa). En los niveles del tipo, solo los borreguiles con ese nivel revisado. Los dudosos y lo
  que solo propone la app no cuentan.
- **¿Son bastantes puntos?** Dónde están tus muestras en la curva de Sierra Nevada (ver abajo) y
  cuántas te faltan para el mínimo.
- **Variables predictoras**: las que existen como mapa continuo (34: Sentinel-2 y relieve).
  Vienen todas marcadas.
- **Variables repetidas**: opción para quitar las variables que dicen casi lo mismo, con el
  VIF o con un PCA. Ver abajo.

## 2 · Tabla de entrenamiento

**📥 Leer las variables… en Earth Engine** lee el valor de cada variable en el píxel de 10 m de
cada muestra: el mismo píxel que después se clasifica. Si verificas o añades puntos después,
la app avisa de las muestras que faltan por leer.

## 3 · Modelo

**🌲 Entrenar y validar** valida el Random Forest **por zonas** (cada cuenca, o celda de unos
5 km, se predice con un modelo que no ha visto ningún punto de ella) y después entrena el modelo
final con todas las muestras. El umbral de borreguil se elige con el F1 o el TSS de la
validación. Si cambian las muestras o las variables, la app avisa de que el modelo es de una
tabla anterior.

## 4 · Mapa y 5 · Peso

**4 · Mapa** clasifica cada píxel de la zona y añade la pureza dentro del píxel. En «Ambiente y
humedad», el ambiente lo pone el mapa por la cercanía a lagunas y cauces. **5 · Peso** dice
cuánto pesa cada variable en el modelo.

## ¿Cuántos puntos necesito?

Se repitió este mismo procedimiento con los 948 puntos revisados de Sierra Nevada (315
borreguiles), entrenando con 20, 30… hasta 682 puntos al azar y midiendo el acierto en zonas que
el modelo no había visto (10 repeticiones):

| Puntos revisados | Borreguiles | AUC en zonas nuevas | |
|---|---|---|---|
| 20 | 7 | 0,896 | por debajo de 50, cambia mucho según qué puntos sean |
| 50 | 17 | 0,930 | |
| **100** | **33** | **0,951** | **mínimo** |
| **250** | **83** | **0,961** | **recomendado** |
| 682 (todos) | 226 | 0,969 | |

Es una referencia: en una montaña más variada pueden hacer falta más, y los puntos repartidos
por toda la zona enseñan más que los concentrados en pocos valles.

## Variables repetidas (VIF o PCA)

Muchas variables dicen casi lo mismo (los índices de verdor, por ejemplo). En **1 · Datos**,
**Quitar las variables repetidas** ofrece dos formas de quedarse con menos:

- **Con el VIF**: quita una a una la variable que mejor se adivina con las demás, mientras
  alguna pase del umbral (10 por defecto).
- **Con un PCA**: de cada eje importante del PCA (valor propio mayor que 1) se queda una
  variable: entre las muy ligadas a él (correlación de 0,65 o más), la que mejor separa las
  categorías por sí sola.

En los dos, la altitud se queda siempre. Se calculan al leer los valores en **2 · Tabla**, que
enseña qué variables se quedan; en **1 · Datos** sale cuántas.

El Random Forest no los necesita para acertar, pero con menos variables el modelo es más
sencillo y su peso se lee mejor. En Sierra Nevada:

| Variables | Cuántas | F1 | Superficie de borreguil |
|---|---|---|---|
| Todas | 34 | 0,858 | 1226 ha |
| VIF ≤ 10 | 14 | 0,865 | 1014 ha |
| PCA + altitud | 4 | 0,861 | 1392 ha |

Al final de **3 · Modelo**, una tabla compara los modelos entrenados con distintas variables.
