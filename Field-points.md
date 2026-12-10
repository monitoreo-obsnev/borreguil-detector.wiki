*[Versión en español](Puntos-de-campo)*

# Field points

They are the places where you already know whether there is an alpine wet meadow, because you visited
them or from the orthophoto. They are used to **measure how well the model does**, to
**retrain it** and to **map your area**.

They can go in two places of **Your points**, in the **1 · Analyse** panel:

- **In your points file** (**Points to be verified**), in a `presence` column. The app reads
  them directly.
- **In a separate file**, under **Points already verified for external validation (optional)**.
  If a field point is less than 20 m from one of your points, it labels it; otherwise, it adds
  it. With the **Do not show them on the map, table or downloads** box ticked they are still used
  to measure how well the model does and, if you ask for it, to train it, but they are not shown:
  this way they do not hide the points you are reviewing.

## The template

It is an Excel file. Download it on the start screen (**Download the point data template**,
below **Analyse my points**) or in **Your points** (**Point data template**). It is the same for
all partners. One row per point; only the point and `presence` are required:

| Column | Values | Required? |
|---|---|---|
| `lon`, `lat` | decimal degrees (in a CSV; a layer, in its own projection) | yes |
| `presence` | `1` alpine wet meadow · `0` not an alpine wet meadow | yes |
| `id` | anything (if missing, the app sets one) | no |
| `doubtful` | `1` if you cannot tell: it does not count | no |
| `environment` | `stream` · `lake` · `slope` | no (only if `presence` = 1) |
| `moisture` | `wet` · `dry` | no (only if `presence` = 1) |
| `purity` (pixel homogeneity) | `pure` (homogeneous) · `mixed-water` (heterogeneous with water) · `mixed-rock` (heterogeneous with rock) | no (only if `presence` = 1) |
| `method` | `field` · `orthophoto` (the app writes `local knowledge` for points added on the map) | recommended |
| `date` | `YYYY-MM-DD` | recommended |
| `observer` | who observed or reviewed the point | no |
| `expertise` | `student` · `manager` · `researcher` | no |
| `certainty` | `high` · `medium` · `low`: how sure the answer is | no |
| `notes` | text | no |

> **Projection.** Layers (Shapefile, GeoPackage, GeoJSON, KML) can be in any projection, for instance ETRS89 / UTM zone 30N, but they must have one: a Shapefile, with its `.prj`; a GeoPackage, with its coordinate reference system. The app converts them to WGS84 on its own when reading them; a layer without a projection cannot be used. In a CSV, `lon` and `lat` go in decimal degrees.

- Save it as CSV (`lon` and `lat` columns) or as GeoJSON, Shapefile or KML with those column
  names.
- **The type counts by level**: a point with only `moisture` is useful for the moisture model.
  Spanish column names and values also work: `ambiente` (`arroyo` · `laguna` · `ladera`),
  `humedad` (`húmedo` · `seco`) and `homogeneidad` (`homogéneo` · `heterogéneo-agua` · `heterogéneo-roca`; `pureza` with `puro` · `mixto-agua` · `mixto-roca` also works).
- The definition of each value is in `plantilla/definitions_EN.md` (**draft**, still to be
  agreed with the partners). Use the same criterion for
  every point.

## Include absences

The places where you have checked there is **no** alpine wet meadow (`presence` = 0) are worth as much
as the alpine wet meadows. Without them, how well the model does cannot be measured properly and the
alpine wet meadow yes-or-no map cannot be made: **the app never invents absences**.

## Other column names

If your file carries the label under another name (`Borreguil`, `presencia`, `label`,
`clase`…, case-insensitive) with yes/no, 1/0 (also 1.0/0.0), sí/no or true/false values, the
app recognises it. When you upload the file it says which column it has read and how many
alpine wet meadows and absences there are. If the column exists but its values cannot be
understood, no point is used, so that absences are never taken as alpine wet meadows.

**With no label column at all** (only in the field-points file), every point is taken as a
alpine wet meadow. It shows how many alpine wet meadows the model gets right, but it brings no absences.

## Saving your work

In Results → **Downloads**, `puntos.geojson` carries your points with the template columns: what you
verified, the reviewed type, who reviewed and with what certainty. Next time, upload it under
**Your points** (**Points to be verified**) and carry on where you left off.
