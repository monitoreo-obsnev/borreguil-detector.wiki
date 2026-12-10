*[English version](Field-points)*

# Puntos de campo

Son los sitios donde ya sabes si hay pasto húmedo de alta montaña, por haberlos visitado o por la ortofoto. Sirven
para **medir cuánto acierta el modelo**, para **reentrenarlo** y para **hacer el mapa de tu
zona**.

Pueden ir en dos sitios de **Tus puntos**, en el panel de **1 · Analizar**:

- **En tu fichero de puntos** (**Puntos pendientes de verificar**), en una columna `presence`. La
  app los lee directamente.
- **En un fichero aparte**, en **Puntos ya verificados para validación externa (opcional)**. Si
  un punto de campo está a menos de 20 m de uno de tus puntos, lo etiqueta; si no, lo añade. Con
  la casilla **No mostrar estos puntos en el mapa, en la tabla ni en los archivos de descarga.**
  siguen sirviendo para medir cuánto acierta el modelo y, si lo pides, para entrenarlo, pero no
  se ven: así no tapan los puntos que estás revisando.

## La plantilla

Es un Excel. Descárgala en la pantalla de inicio (**Descarga la plantilla de datos de los
puntos**, debajo de **Analiza mis puntos**) o en **Tus puntos** (**Plantilla de datos de
puntos**).
Es la misma para todos los socios. Una fila por punto; solo son obligatorios el punto y
`presence`:

| Columna | Valores | ¿Obligatoria? |
|---|---|---|
| `lon`, `lat` | grados decimales (en un CSV; una capa, en su proyección) | sí |
| `presence` | `1` pasto húmedo de alta montaña · `0` no es pasto húmedo de alta montaña | sí |
| `id` | cualquiera (si falta, la app pone uno) | no |
| `doubtful` | `1` si no sabes decirlo: no cuenta | no |
| `environment` | `stream` · `lake` · `slope` | no (solo si `presence` = 1) |
| `moisture` | `wet` · `dry` | no (solo si `presence` = 1) |
| `purity` (homogeneidad del píxel) | `pure` (homogéneo) · `mixed-water` (heterogéneo con agua) · `mixed-rock` (heterogéneo con roca) | no (solo si `presence` = 1) |
| `method` | `field` · `orthophoto` (la app pone `local knowledge` en los puntos añadidos en el mapa) | recomendada |
| `date` | `AAAA-MM-DD` | recomendada |
| `observer` | quién observó o revisó el punto | no |
| `expertise` | `student` · `manager` · `researcher` | no |
| `certainty` | `high` · `medium` · `low`: lo segura que es la respuesta | no |
| `notes` | texto | no |

> **Proyección.** Las capas (Shapefile, GeoPackage, GeoJSON, KML) pueden venir en cualquier proyección, por ejemplo ETRS89 / UTM 30N, pero tienen que tenerla: un Shapefile, con su `.prj`; un GeoPackage, con su sistema de referencia. La app las pasa sola a WGS84 al leerlas; si una capa no tiene proyección, no deja usarla. En un CSV, `lon` y `lat` van en grados decimales.

- Se guarda como CSV (columnas `lon` y `lat`) o como GeoJSON, Shapefile o KML con esos
  nombres de columna.
- **El tipo cuenta por niveles**: un punto con solo `moisture` sirve para el modelo de humedad.
  En español, las columnas y sus valores son: `ambiente` (`arroyo` · `laguna` · `ladera`),
  `humedad` (`húmedo` · `seco`) y `homogeneidad` (`homogéneo` · `heterogéneo-agua` · `heterogéneo-roca`; también vale `pureza`, con `puro` · `mixto-agua` · `mixto-roca`).
- La definición de cada valor está en `plantilla/definitions_EN.md` (**borrador**, pendiente de
  acordar con los socios). Usa el mismo criterio en
  todos los puntos.

## Incluye ausencias

Los sitios donde has comprobado que **no** hay pasto húmedo de alta montaña (`presence` = 0) valen tanto como los
pastos húmedos de alta montaña. Sin ellos no se mide bien cuánto acierta el modelo ni se puede hacer el mapa de
pasto húmedo de alta montaña sí o no: **la app no se inventa ausencias**.

## Otros nombres de columna

Si tu fichero ya trae la etiqueta con otro nombre (`Borreguil`, `presencia`, `label`, `clase`…,
sin distinguir mayúsculas) y valores sí/no, 1/0 (también 1.0/0.0), yes/no o true/false, la app
la reconoce. Al subir el fichero dice qué columna ha leído y cuántos pastos húmedos de alta montaña y
cuántas ausencias hay. Si la columna existe pero sus valores no se entienden, no se usa ningún punto,
para no tomar ausencias por pastos húmedos de alta montaña.

**Sin ninguna columna de etiqueta** (solo en el fichero de puntos de campo), cada punto se toma
como pasto húmedo de alta montaña. Sirve para ver cuántos pastos húmedos de alta montaña acierta el modelo, pero no aporta
ausencias.

## Guardar tu trabajo

En Resultados → **Descargas**, `puntos.geojson` lleva tus puntos con las columnas de la
plantilla: lo que verificaste, el tipo revisado, quién revisó y con qué certidumbre. La próxima
vez, súbelo en **Tus puntos** (**Puntos pendientes de verificar**) y sigues donde lo dejaste.
