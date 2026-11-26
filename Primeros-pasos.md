*[English version](Getting-started)*

# Primeros pasos

## 1. Descargar y abrir la app

No hay que instalar nada: se descarga, se descomprime y se ejecuta.

**Dónde está:**

- **Si hay una versión publicada** en la página de
  [Releases](https://github.com/monitoreo-obsnev/borreguil-detector/releases), descárgala de
  ahí. No hace falta cuenta.
- **Si Releases está vacía** (ahora todavía lo está), descárgalo de la última compilación.
  Hace falta una cuenta de GitHub (es gratis) y haber entrado con ella: abre la
  [lista de compilaciones](https://github.com/monitoreo-obsnev/borreguil-detector/actions/workflows/build-standalone.yml?query=is%3Asuccess),
  entra en la primera (la más reciente), baja hasta **Artifacts** y pulsa el de tu sistema.
  Se descarga un `.zip` que tiene **otro dentro**: descomprime los dos. Cada compilación se
  puede descargar durante 30 días.

El archivo de tu sistema:

| Tu ordenador | Archivo |
|---|---|
| Windows 10/11 | `Borreguil-windows.zip` |
| macOS Apple Silicon (M1–M4), con macOS 15 o posterior | `Borreguil-macos-arm64.zip` |
| macOS Intel | `Borreguil-macos-intel.zip` (solo si se ha compilado aparte) |
| Linux | `Borreguil-linux.tar.gz` |

- **Windows**: extrae el `.zip` y abre `Borreguil.exe`. Si sale «Windows protegió su PC»,
  pulsa **Más información → Ejecutar de todas formas**.
- **macOS**: descomprime el `.zip` (si dentro hay otro, también). La primera vez macOS
  bloquea el programa porque no está firmado, y desde macOS 15 ya no sirve «clic derecho →
  Abrir». Desbloquéalo de una de estas dos formas:
  - **En Terminal** (la más segura: desbloquea toda la carpeta de una vez): escribe
    `xattr -dr com.apple.quarantine ` **con un espacio al final**, arrastra la carpeta
    `Borreguil` a la ventana de Terminal y pulsa **Intro**. Después, doble clic en
    `Borreguil`.
  - **Sin Terminal**: doble clic en `Borreguil`; cuando diga que no se puede abrir, pulsa
    **OK**. Ve a **Ajustes del Sistema → Privacidad y seguridad**, baja hasta el final,
    pulsa **«Abrir igualmente»** y pon tu contraseña. Si al seguir sale otro aviso
    parecido, usa la forma de Terminal.
- **Linux**: `tar -xzf Borreguil-linux.tar.gz`, `cd Borreguil` y `./Borreguil`.

Se abre una ventana de consola (no la cierres) y, a los pocos segundos, **la app en su propia
ventana**. Para cerrar el programa, cierra esa ventana. El primer arranque tarda 30–60
segundos. Si la ventana no se puede abrir (en Windows, si falta el motor de Edge, WebView2),
la app se abre en el navegador; si tampoco, entra en la dirección que da la consola,
normalmente http://localhost:8501. Para abrirla siempre en el navegador:
`Borreguil --navegador`.

**El programa se actualiza solo.** Al abrirse, mira en GitHub si hay una versión nueva de la
app. Si la hay, la descarga, la comprueba y arranca con ella; la consola dice «App
actualizada». Sin internet, abre con la que ya tenía. No hace falta volver a descargarlo.

Al abrirse, la app trae de GitHub los modelos nuevos o actualizados; la última línea del panel
lateral dice si están al día.

## 2. Earth Engine o Planetary Computer

La app calcula las variables con uno de estos dos servicios gratuitos. Se elige en el panel
lateral, en **Fuente de datos satelitales**.

| | Google Earth Engine | Microsoft Planetary Computer |
|---|---|---|
| Cuenta | No: de entrada, la cuenta compartida de MonitorEO; o la tuya | No |
| Velocidad | Segundos: calcula en los servidores de Google | Más lento: descarga las imágenes |
| Radar (Sentinel-1) | Sí (AUC 0,847) | No: usa un modelo sin radar (AUC 0,833) |
| Pureza del borreguil y mapa de tu zona | Sí | No |

**Con la cuenta compartida de MonitorEO no hay que hacer nada.** Con el campo **Proyecto
de Google Cloud** vacío, que es lo que viene de entrada, la app calcula como las
herramientas de MonitorEO: pide a su servicio un permiso de una hora, que se renueva solo,
sin iniciar sesión. Cada ordenador tiene unas horas de cálculo de Earth Engine al mes, para
uso no comercial; debajo del campo, la app dice cuántas te quedan.

**Con tu propia cuenta** (para mapas grandes, o si se acaban esas horas), una sola vez por
ordenador:

1. Regístrate en https://earthengine.google.com con uso no comercial y crea o elige un
   proyecto de Google Cloud. Anota su identificador (por ejemplo, `ee-tunombre`).
2. En la app, escribe el proyecto en **Proyecto de Google Cloud** y pulsa
   **🔑 Autenticar GEE**.
3. Elige tu cuenta de Google en el navegador y acepta. Después, **✓ Probar conexión**.

Las credenciales se quedan en tu ordenador. Para volver a la cuenta compartida, deja el
campo vacío.

## 3. La primera prueba: 20 puntos de ejemplo

En la pantalla de inicio, pulsa **▶ Probar con 20 puntos de ejemplo de Sierra Nevada**. La app
analiza 12 borreguiles y 8 sitios sin borreguil (con Earth Engine, alrededor de un minuto) y
enseña los resultados. Es la forma más rápida de ver qué hace.

## 4. Con tus puntos

En el panel lateral, **Datos de entrada**:

- **¿Tienes puntos?** Elige **📁 Subir archivo** y súbelos en **Tus puntos** (KML, GeoJSON,
  Shapefile o CSV). Un Shapefile se sube seleccionando a la vez todos sus ficheros (`.shp`,
  `.dbf`, `.shx` y `.prj`) o en un `.zip`.
- **¿No tienes puntos?** Elige **🎲 Generar aleatoriamente en el área**, indica el área y la
  estrategia: **Repartidos por altitud** (cinco franjas iguales), **Al azar**, **Al azar,
  separados una distancia mínima** o **Por cuartiles de una capa**.
- **¿Tienes una capa de áreas probables?** Con **Por cuartiles de una capa** subes una capa de
  polígonos (GeoPackage o GeoJSON). Si trae una columna `cuartil` (1 a 4), la app la usa sin
  preguntar; si no, eliges el campo numérico con el que calcular los cuartiles (el 1, el 25 %
  de los polígonos con los valores más altos). El 75 % de los puntos (ajustable) cae en
  los polígonos del cuartil 1 y el resto en los demás, al azar según la superficie. Los puntos
  van sin etiqueta: al revisarlos salen borreguiles y ausencias, y cada uno lleva su cuartil.
- **¿Tienes datos de campo en un fichero aparte?** Súbelos en **Opcional: puntos de campo para
  comprobar el modelo**. Ver [Puntos de campo](Puntos-de-campo).

Después pulsa **▶ Ejecutar pipeline**, abajo del todo en el panel lateral. Con 20 puntos tarda
alrededor de un minuto.

**Siguiente paso:** [Revisar puntos](Revisar-puntos).
