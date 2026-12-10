*[English version](English)*

<p align="center"><img src="images/logos.png" alt="Observatorio de Cambio Global de Sierra Nevada, Universidad de Granada, Ministerio de Ciencia, Innovación y Universidades, Cofinanciado por la Unión Europea, Agencia Estatal de Investigación y Biodiversa+" width="850"></p>

<img src="images/logo_app.png" width="120" align="right" alt="Logo de Alpine Wet Meadow Mapper">

**Alpine Wet Meadow Mapper** es una herramienta abierta para encontrar los **pastos húmedos de alta
montaña** de una zona (cervunales higroturbosos; en inglés, *alpine wet meadows*) y hacer su mapa.
Combina ortofotos, topografía, Óptico Sentinel-2 y Radar Sentinel-1 con modelos Random Forest
entrenados en Sierra Nevada. La pueden usar gestores sin experiencia previa, pero el método es
científico: cada resultado viene con su validación.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24571286.svg)](https://doi.org/10.5281/zenodo.24571286)

## Qué hace

La aplicación tiene tres pasos, como sus pantallas:

- **1 · Analizar.** A partir de datos topográficos, imágenes de satélite y ortofotos, el modelo
   estima la probabilidad de presencia de pastos húmedos de alta montaña en cada punto, y de qué
   tipo (topografía, humedad y homogeneidad del píxel).
- **2 · Revisar.** Sobre la ortofoto, indicas si cada punto es pasto húmedo de alta montaña (sí,
   no o no estoy seguro/a), de qué tipo es, con qué certidumbre y, si quieres, un comentario.
- **3 · Hacer el mapa.** Con los puntos verificados, un modelo nuevo estima, para cada píxel de
   10 m de tu zona, la probabilidad de presencia de pastos húmedos de alta montaña y su tipo.

¿No tienes puntos? La aplicación los genera al azar en tu zona.

## Por dónde empezar

| Quiero... | Página |
|---|---|
| Instalar la app, conectar Earth Engine y hacer la primera prueba | [Primeros pasos](Primeros-pasos) |
| Preparar mis datos de campo (plantilla, columnas, ausencias) | [Puntos de campo](Puntos-de-campo) |
| Entender los resultados y revisar los puntos | [Revisar puntos](Revisar-puntos) |
| Hacer el mapa de los pastos húmedos de alta montaña de mi zona y saber cuántos puntos necesito | [Hacer el mapa](Hacer-el-mapa) |
| Resolver un problema | [Problemas frecuentes](Problemas-frecuentes) |

El [manual completo](https://github.com/monitoreo-obsnev/borreguil-detector/blob/main/MANUAL.md)
(en español) explica cada opción con detalle.

## Qué modelo elegir

La app trae **seis modelos**, numerados de mayor a menor acierto. Todos usan el relieve, el
Óptico Sentinel-2 y una foto aérea de cada punto; cambian en tres cosas: de qué ortofoto sale
la foto (**ESRI**, de todo el mundo, o el **PNOA**, solo España), si usan la **ortofoto
infrarroja** y si usan el **Radar Sentinel-1**.

| Modelo | Usa | AUC (acierto) | Tiempo de procesamiento (100 puntos) | Se puede usar en |
|---|---|---|---|---|
| **Modelo 1** | radar, óptico, relieve, foto del PNOA e infrarrojo | 0,948 | unos 2,0 min | Andalucía, Cataluña y Canarias |
| **Modelo 2** | radar, óptico, relieve, foto de ESRI e infrarrojo | 0,945 | unos 2,0 min | Andalucía, Cataluña, Canarias y Portugal |
| **Modelo 3** | óptico, relieve, foto de ESRI e infrarrojo | 0,937 | unos 1,3 min | Andalucía, Cataluña, Canarias y Portugal |
| **Modelo 4** | radar, óptico, relieve y foto del PNOA | 0,858 | unos 1,6 min | España |
| **Modelo 5** | radar, óptico, relieve y foto de ESRI | 0,847 | unos 1,6 min | En cualquier sitio |
| **Modelo 6** | óptico, relieve y foto de ESRI | 0,833 | unos 0,9 min | En cualquier sitio |

**Cuál usar:** en Andalucía, Cataluña y Canarias, el **Modelo 1**; en el resto de España, el
**Modelo 4**; en Portugal, el **Modelo 2**; en el resto del mundo, el **Modelo 5** (el que
viene elegido). Al analizar, la app comprueba que el modelo vale en tu zona y te dice cuál se
recomienda. La misma tabla sale en la app con **Comparar los modelos y cuál usar**.

- El **AUC** dice lo bien que el modelo distingue un pasto húmedo de alta montaña de lo que
  no lo es (0,5 es como echarlo a cara o cruz y 1 es acertar siempre), **medido en Sierra
  Nevada**, en zonas que el modelo no había visto al entrenar.
- **Sin radar**: con Microsoft Planetary Computer no se lee el Radar Sentinel-1 y, con los
  modelos de ESRI, la app usa sola su versión entrenada sin él (la del Modelo 3 y la del
  Modelo 6). Los del PNOA no tienen versión sin radar: úsalos con Earth Engine.
- **El tiempo** se midió con Earth Engine; depende de la red y de lo repartidos que estén los
  puntos.

Todos se entrenaron con 769 puntos de Sierra Nevada. **En otras montañas, revisa los
resultados antes de fiarte de ellos**: la app te dice cuánto acierta con tus puntos ya
verificados, y con ellos puedes **reentrenar** el modelo o **hacer uno nuevo desde cero**
(ver [Revisar puntos](Revisar-puntos#entrenar-el-modelo-con-tus-puntos)).

## Sugerencias y fallos

Para proponer un cambio o avisar de algo que no funciona, pulsa **Sugerencias y errores**, arriba
a la derecha de la app: lleva a **Ayuda → Sugerir un cambio o informar de un error**. También está
el desplegable **💬 Sugerir un cambio o informar de un error**, al final del panel de
**1 · Analizar**. Tienes dos caminos:

- **[Una issue en GitHub](https://github.com/monitoreo-obsnev/borreguil-detector/issues/new/choose)**: pública y con cuenta de GitHub;
  puedes pegar pantallazos y seguir la respuesta.
- **[El formulario anónimo](https://docs.google.com/forms/d/e/1FAIpQLScq7UehnDlaNaYsq9DZNhXc-CxRo57KgdT9e98U0q1xGglRPg/viewform)**:
  sin cuenta, nombre ni correo, así que no te podrán contestar. Pregunta qué quieres hacer, en qué
  parte de la app, la versión, el ordenador y la descripción y, si quieres, un enlace a pantallazos
  y el texto de la consola. Si lo abres desde el botón de la app, la versión ya va puesta.

**Enviar los registros** (desde la versión 1.0.4, como en el asistente de MonitorEO). La app apunta
lo que hace y los errores que tiene en `registro.log`, en la carpeta **Borreguil** de tu usuario
(guarda solo lo más reciente). Si algo falla, pulsa **→ Enviar los registros de este ordenador**,
en **Ayuda → Sugerir un cambio o informar de un error** (o en el desplegable del panel), o
**Enviar los registros**, debajo del error. Se abre una ventana con las últimas líneas, **sin tus carpetas, tu nombre de usuario, el del
ordenador, correos, claves ni tu proyecto de Earth Engine**: léelas, borra o cambia lo que prefieras
no enviar, di si quieres qué estabas haciendo y en qué parte de la app, y pulsa **Enviar** (o
**Cancelar**). Van al equipo con el formulario anónimo, en «Texto de la consola».

## ¿Cómo se cita?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24571286.svg)](https://doi.org/10.5281/zenodo.24571286)

Si usas Alpine Wet Meadow Mapper en un trabajo, cítalo con su DOI de Zenodo, que lleva siempre a
la última versión:

> Cazorla, B. P., Alcaraz-Segura, D., & Martínez-López, J. (2026). *Alpine Wet Meadow Mapper: remote
> sensing and model-assisted ground-truth generation for mapping high-mountain wet meadows* [Computer
> software]. Zenodo. https://doi.org/10.5281/zenodo.24571286

Cada versión tiene además su propio DOI, en su página de [Zenodo](https://doi.org/10.5281/zenodo.24571286),
para citar exactamente la que usaste. El [repositorio](https://github.com/monitoreo-obsnev/borreguil-detector)
da la cita en APA y BibTeX en «Cite this repository».

## Agradecimientos

Alpine Wet Meadow Mapper es un resultado del Proyecto PRESINMED (Preserving the singularity of
Mediterranean high-mountain biodiversity hotspots: a NBS approach, PCI 2025-163175) de la
convocatoria Biodiversa+ NBS 2023, financiado por el Programa Plurirregional de España a través
del Ministerio de Ciencia, Innovación y Universidades (investigador principal: Regino Zamora,
Universidad de Granada), y del Proyecto EVEREST (PID2023-151939OB-I00), financiado por
MICIU/AEI/10.13039/501100011033 y por FEDER/UE (investigadores principales: Javier
Martínez-López y Domingo Alcaraz-Segura, Universidad de Granada).

Los logotipos de las entidades están al principio y al pie de cada página.

## Licencia

Copyright (C) 2026 los autores de este programa.
[GNU General Public License v3.0 o posterior](https://github.com/monitoreo-obsnev/borreguil-detector/blob/main/LICENSE):
se puede usar, estudiar y modificar libremente; si se distribuye una versión modificada, hay que
publicarla también bajo GPL-3.0 y con su código fuente.
