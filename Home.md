*[English version](English)*

# Borreguil · Wet Meadow Finder

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24571286.svg)](https://doi.org/10.5281/zenodo.24571286)

*Buscador y mapa de borreguiles*

Los **borreguiles** son los prados húmedos de alta montaña (cervunales higroturbosos; en
inglés, *mountain wet meadows*). Esta app ayuda a **encontrarlos en una zona** y a **hacer su
mapa** con imágenes de satélite, relieve e imagen aérea, y modelos Random Forest entrenados en
Sierra Nevada. La pueden usar gestores sin experiencia previa, pero el método es científico:
cada resultado viene con su validación.

## Qué hace

1. **Mira tus puntos.** Para cada punto calcula variables de Sentinel-1 (radar), Sentinel-2,
   relieve y textura de la imagen aérea, y un Random Forest entrenado en Sierra Nevada estima
   la probabilidad de que sea borreguil, y de qué tipo (ambiente, humedad y pureza).
2. **Te deja revisarlos.** Ves cada punto sobre la ortofoto, lo verificas como borreguil o no
   borreguil (con quién revisa, su perfil y su certidumbre) y corriges su tipo.
3. **Hace el mapa de tu zona.** Con los puntos revisados entrena un modelo para tu zona, lo
   valida por zonas y clasifica cada píxel de 10 m.

¿No tienes puntos? La app los genera al azar en tu zona.

## Por dónde empezar

| Quiero... | Página |
|---|---|
| Instalar la app, conectar Earth Engine y hacer la primera prueba | [Primeros pasos](Primeros-pasos) |
| Preparar mis datos de campo (plantilla, columnas, ausencias) | [Puntos de campo](Puntos-de-campo) |
| Entender los resultados y revisar los puntos | [Revisar puntos](Revisar-puntos) |
| Hacer el mapa de borreguil de mi zona y saber cuántos puntos necesito | [Mapa de borreguil](Mapa-de-borreguil) |
| Resolver un problema | [Problemas frecuentes](Problemas-frecuentes) |

El [manual completo](https://github.com/monitoreo-obsnev/borreguil-detector/blob/main/MANUAL.md)
(en español) explica cada opción con detalle.

## Qué modelo elegir

| Modelo | | Variables | AUC (acierto) | Entrenado en | Se puede usar en |
|---|---|---|---|---|---|
| **General** | Con radar | 27 | 0,847 | Sierra Nevada (España) | En cualquier sitio |
| | Sin radar | 22 | 0,833 | | |
| **Con infrarrojo** | Con radar | 32 | 0,945 | Sierra Nevada (España) | Andalucía, Cataluña y Canarias |
| | Sin radar | 27 | 0,937 | | |

- **Con infrarrojo** añade la ortofoto infrarroja de 0,25 m, que la app solo puede leer en
  Andalucía, Cataluña y Canarias; en el resto, usa el **General**.
- **Sin radar**: con Microsoft Planetary Computer no se lee el Radar Sentinel-1 y la app usa
  sola la versión de cada modelo entrenada sin él.
- El **AUC** dice lo bien que el modelo distingue un borreguil de lo que no lo es (0,5 es
  como echarlo a cara o cruz y 1 es acertar siempre), medido en zonas que el modelo no había
  visto al entrenar.

Los dos se entrenaron con 769 puntos de Sierra Nevada. **En otras montañas, revisa los
resultados antes de fiarte de ellos**: la app te dice cuánto acierta con tus puntos ya
verificados y te deja sumarlos al modelo.

## Sugerencias y fallos

Para proponer un cambio o avisar de algo que no funciona, usa el botón **💬 Sugerir un cambio o
informar de un error** de la app (panel lateral, abajo). Tienes dos caminos:

- **[Una issue en GitHub](https://github.com/monitoreo-obsnev/borreguil-detector/issues/new/choose)**: pública y con cuenta de GitHub;
  puedes pegar pantallazos y seguir la respuesta.
- **[El formulario anónimo](https://docs.google.com/forms/d/e/1FAIpQLScq7UehnDlaNaYsq9DZNhXc-CxRo57KgdT9e98U0q1xGglRPg/viewform)**:
  sin cuenta, nombre ni correo, así que no te podrán contestar. Pregunta qué quieres hacer, en qué
  parte de la app, la versión, el ordenador y la descripción y, si quieres, un enlace a pantallazos
  y el texto de la consola. Si lo abres desde el botón de la app, la versión ya va puesta.

**Enviar los registros** (desde la versión 1.0.4, como en el asistente de MonitorEO). La app apunta
lo que hace y los errores que tiene en `registro.log`, en la carpeta **Borreguil** de tu usuario
(guarda solo lo más reciente). Si algo falla, pulsa **→ Enviar los registros de este ordenador**,
dentro de **💬 Sugerir un cambio o informar de un error**, o **Enviar los registros**, debajo del
error. Se abre una ventana con las últimas líneas, **sin tus carpetas, tu nombre de usuario, el del
ordenador, correos, claves ni tu proyecto de Earth Engine**: léelas, borra o cambia lo que prefieras
no enviar, di si quieres qué estabas haciendo y en qué parte de la app, y pulsa **Enviar** (o
**Cancelar**). Van al equipo con el formulario anónimo, en «Texto de la consola».
