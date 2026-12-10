*[English version](Create-the-map)*

# Hacer el mapa

En **3 · Hacer el mapa** se entrena un modelo con **tus puntos revisados** y se hace
el **mapa de tu zona**, píxel a píxel (10 m). Necesita Earth Engine.

Arriba eliges **Qué quieres cartografiar:**

| Opción | Categorías |
|---|---|
| **Pasto húmedo de alta montaña sí o no** (la que viene elegida) | pasto húmedo de alta montaña · no es pasto húmedo de alta montaña |
| **Por topografía** | arroyo · laguna · ladera, con el modelo de sí o no: la topografía de cada píxel sale de su cercanía a lagunas y cauces |
| **Por humedad** | húmedo · seco |
| **Por topografía y humedad** | arroyo, laguna o ladera y, dentro de cada una, húmedo o seco |

Una línea de estado dice por dónde va cada paso. Los pasos van en orden, cada uno en su
pestaña.

## 1 · Datos

- **Muestras**: qué puntos sirven y con qué categoría. En **pasto húmedo de alta montaña sí o no** cuenta cada punto
  verificado como pasto húmedo de alta montaña o como no (de campo, verificado en la app o añadido en el
  mapa). En los niveles del tipo, solo los pastos húmedos de alta montaña con ese nivel revisado. Los dudosos y lo
  que solo propone la app no cuentan.
- **¿Está todo listo para hacer mi mapa?** La respuesta (sí, sí pero poco fiable o todavía
  no) y un resumen de tus puntos.
- **¿Son bastantes puntos?** Dónde están tus muestras en la curva de Sierra Nevada (ver abajo) y
  cuántas te faltan para el mínimo.
- **Elige las variables predictoras del mapa**: las que existen como mapa continuo (34: Sentinel-2 y relieve).
  Vienen todas marcadas. Las de Sentinel-2 son del inicio de verano (15 jun – 24 jul), del fin
  de verano (1 ago – 29 sep) y estadísticas de junio a septiembre (1 jun – 29 sep) de cada año;
  la «variabilidad» es la desviación típica. Antes se quitan de las imágenes las nubes: en inicio
  y fin de verano, también sus sombras, los cirros y los píxeles oscuros o saturados (la nieve
  no); en las de junio a septiembre, también la nieve (las sombras de nube no).
- **Variables correlacionadas**: opción para quitar las variables que dicen casi lo mismo, con el
  VIF o con un PCA. Ver abajo.

## 2 · Tabla de entrenamiento

**Leer las variables de N muestras en Earth Engine** lee el valor de cada variable en el píxel de 10 m de
cada muestra: el mismo píxel que después se clasifica. Si verificas o añades puntos después,
la app avisa de las muestras que faltan por leer.

## 3 · Modelo

**Entrenar y validar** valida el Random Forest **por zonas** (cada cuenca, o celda de unos
5 km, se predice con un modelo que no ha visto ningún punto de ella) y después entrena el modelo
final con todas las muestras. El umbral es, de entrada, el de mayor F1 en la validación;
también se puede usar el de mayor TSS o fijarlo a mano. Si cambian las muestras o las variables, la app avisa de que el modelo es de una
tabla anterior.

## 4 · Mapa y 5 · Peso

**4 · Mapa** clasifica cada píxel de la zona y añade la homogeneidad del píxel. En «Por topografía» y en
«Por topografía y humedad», la topografía la pone el mapa por la cercanía a lagunas y cauces. Pincha
en un píxel del mapa: se abre un globo con su categoría, su probabilidad, su homogeneidad y su
topografía. Las capas se eligen en el recuadro **▤** de arriba a la derecha, que sale plegado (pasa
el ratón por encima o púlsalo para abrirlo); debajo está la opacidad de las capas. **5 · Peso** dice
cuánto pesa cada variable en el modelo y, debajo, cómo son las que más pesan en cada categoría que
aprende el modelo (cajas, curvas, diferencia estandarizada de medianas o dos variables a la vez), cada una con su color del mapa.

## ¿Cuántos puntos necesito?

Se repitió este mismo procedimiento, con el VIF (umbral 10), con los 948 puntos revisados de Sierra Nevada (315
pastos húmedos de alta montaña), entrenando con 20, 30… hasta 682 puntos al azar y midiendo el acierto en zonas que
el modelo no había visto (10 repeticiones):

| Puntos revisados | Pastos húmedos de alta montaña | AUC en zonas nuevas | |
|---|---|---|---|
| 20 | 7 | 0,896 | por debajo de 50, cambia mucho según qué puntos sean |
| 50 | 17 | 0,930 | |
| **100** | **33** | **0,951** | **mínimo** |
| **250** | **83** | **0,961** | **recomendado** |
| 682 (todos) | 226 | 0,969 | |

Es una referencia: en una montaña más variada pueden hacer falta más, y los puntos repartidos
por toda la zona enseñan más que los concentrados en pocos valles.

### La curva con tus puntos

En tu zona, lo que vale es la curva con **tus** puntos. En **3 · Modelo**, después de entrenar,
**¿Mejoraría con más puntos?** → **Calcular la curva de rendimiento** repite la validación por zonas del modelo, con las mismas
partes. En cada parte, el modelo aprende solo con el 25, el 50 o el 75 % de los puntos de las
otras zonas, con 3 sorteos de cada fracción; el 100 % es la validación del propio modelo.

Después mira lo que pasa de la mitad de los puntos a todos, es decir, con el doble:

- Si el AUC sube **0,010 o más**: **todavía sube**. Con el doble de puntos que ahora, cabe
  esperar que suba algo parecido, o algo menos.
- Si sube menos: **ya casi no sube**. Más puntos parecidos apenas cambiarán el mapa.

Con los 948 puntos de Sierra Nevada, de la mitad a todos el AUC sube 0,004 (de 0,964 a 0,968).
Con unos mil puntos, la curva tarda medio minuto.

## Variables correlacionadas (VIF o PCA)

Muchas variables dicen casi lo mismo (los índices de verdor, por ejemplo). En **1 · Datos**,
**Quitar las variables correlacionadas** ofrece dos formas de quedarse con menos:

- **Con el VIF**: quita una a una la variable que mejor se adivina con las demás, mientras
  alguna pase del umbral (10 por defecto).
- **Con un PCA**: de cada eje importante del PCA (valor propio mayor que 1) se queda una
  variable: entre las muy ligadas a él (correlación de 0,65 o más), la que mejor separa las
  categorías por sí sola.

De entrada no se quita ninguna. En los dos, la altitud se queda siempre. Se calculan con los
valores de las muestras, que se leen en **2 · Tabla de entrenamiento**.

El botón **Aplicar el VIF** (o **Aplicar el PCA**) enseña en **1 · Datos** qué variables se
quedan y por qué, y deja **marcadas solo esas** en **Elige las variables predictoras del mapa**.
**Volver a marcar las de antes** devuelve las que había, por ejemplo para entrenar con todas y comparar.

El Random Forest no los necesita para acertar, pero con menos variables el modelo es más
sencillo y su peso se lee mejor. En Sierra Nevada:

| Variables | Cuántas | F1 | Superficie de pasto húmedo de alta montaña |
|---|---|---|---|
| Todas | 34 | 0,858 | 1226 ha |
| VIF ≤ 10 | 14 | 0,865 | 1014 ha |
| PCA + altitud | 4 | 0,861 | 1392 ha |

Al final de **3 · Modelo**, una tabla compara los modelos entrenados con distintas variables.
