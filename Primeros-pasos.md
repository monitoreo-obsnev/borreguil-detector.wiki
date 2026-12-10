*[English version](Getting-started)*

# Primeros pasos

## 1. Descargar y abrir la app

En **Windows y Linux** no hay que instalar nada: se descarga, se descomprime y se ejecuta.
En **Mac**, un instalador prepara la app en tu cuenta con una línea en la Terminal (ver
[En Mac](#en-mac), más abajo).

**Dónde está** (Windows y Linux):

- **Si hay una versión publicada** en la página de
  [Releases](https://github.com/monitoreo-obsnev/borreguil-detector/releases), descárgala de
  ahí. No hace falta cuenta.
- **Si Releases está vacía**, descárgalo de la última compilación.
  Hace falta una cuenta de GitHub (es gratis) y haber entrado con ella: abre la
  [lista de compilaciones](https://github.com/monitoreo-obsnev/borreguil-detector/actions/workflows/build-standalone.yml?query=is%3Asuccess),
  entra en la primera (la más reciente), baja hasta **Artifacts** y pulsa el de tu sistema.
  Se descarga un `.zip` que tiene **otro dentro**: descomprime los dos. Cada compilación se
  puede descargar durante 30 días.

El archivo de tu sistema:

| Tu ordenador | Archivo |
|---|---|
| Windows 10/11 | `Borreguil-windows.zip` |
| macOS (Apple Silicon o Intel) | Nada: se instala con una línea en la Terminal ([En Mac](#en-mac)) |
| Linux | `Borreguil-linux.tar.gz` |

- **Windows**: extrae el `.zip` y abre `Borreguil.exe`. Si sale «Windows protegió su PC»,
  pulsa **Más información → Ejecutar de todas formas**.
- **Linux**: `tar -xzf Borreguil-linux.tar.gz`, `cd Borreguil` y `./Borreguil`.

### En Mac

Como los instaladores de MonitorEO y eHabitat+. Sirve para Apple Silicon (M1–M4) e Intel,
con **Safari 16.4 o posterior** (macOS 13.3 o posterior, o macOS 11 y 12 con Safari al día),
porque la ventana de la app usa su motor web. Tu versión: Safari → Acerca de Safari. Si es
anterior, actualiza macOS antes (Ajustes del Sistema → General → Actualización de software);
el instalador lo comprueba y, si hace falta, te lo dice antes de descargar nada.

Si no puedes actualizarlo y vas a usar la app en Chrome o Firefox, instálala igual con la
línea de la Terminal, poniendo `BORREGUIL_SAFARI_ANTIGUO=1` y un espacio delante (con el
doble clic no se puede):

```bash
BORREGUIL_SAFARI_ANTIGUO=1 /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/monitoreo-obsnev/borreguil-detector/main/instalador/macos/instalar.command)"
```

Al abrirla, su ventana dice en qué dirección verla con Chrome o Firefox (normalmente
http://localhost:8501); deja esa ventana abierta mientras la usas.

1. Abre la app **Terminal** (en *Aplicaciones → Utilidades*; o pulsa **Cmd + Espacio** y
   escribe «Terminal»).
2. Copia esta línea, pégala en la Terminal y pulsa **Intro**:

   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/monitoreo-obsnev/borreguil-detector/main/instalador/macos/instalar.command)"
   ```

3. Espera a que termine. La primera vez tarda unos minutos: descarga unos 0,3 GB (Python y
   las librerías científicas) y ocupa 1,4 GB. Si macOS pregunta si la Terminal puede acceder
   al Escritorio, pulsa **Permitir**.
4. Al acabar, la app se abre sola y queda **Borreguil** en el Escritorio. Para abrirla otro
   día: doble clic en ella. No sale ningún aviso de seguridad, porque la app la crea tu
   propio Mac.

Todo va a la carpeta `Borreguil` de tu cuenta (la de tus datos), sin permisos de
administrador. Para reinstalar o reparar, vuelve a pegar la misma línea: si Python y las
librerías ya están bien, solo pone al día la app (unos segundos). Si tenías la versión
anterior de Mac (la carpeta `Borreguil` descomprimida de `Borreguil-macos-arm64.zip`), puedes
borrar esa carpeta: tus modelos guardados siguen en la carpeta `Borreguil` de tu cuenta.

**Sin Terminal**: en las Releases (desde la próxima versión) hay `Borreguil-macos.zip`.
Descomprímelo y haz doble clic en **`Instalar Borreguil.command`**. Como no está firmado, la
primera vez macOS no lo deja abrir: pulsa **OK**, ve a **Ajustes del Sistema → Privacidad y
seguridad**, baja hasta el final, pulsa **«Abrir igualmente»** y vuelve a hacer doble clic.
Se abre la Terminal y sigue como arriba, desde el paso 3.

### Al abrirse

Se abre una ventana de consola (no la cierres; en Mac no hay: lo que escribiría va al
fichero `salida.log` de la carpeta `Borreguil`) y, a los pocos segundos, **la app en su propia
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
| Homogeneidad del píxel y mapa de tu zona | Sí | No |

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
analiza 12 pastos húmedos de alta montaña y 8 sitios sin pasto húmedo de alta montaña (con Earth Engine, alrededor de un minuto) y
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
  van sin etiqueta: al revisarlos salen pastos húmedos de alta montaña y ausencias, y cada uno lleva su cuartil.
- **¿Tienes datos de campo en un fichero aparte?** Súbelos en **Opcional: puntos de campo para
  comprobar el modelo**. Ver [Puntos de campo](Puntos-de-campo).

Después pulsa **▶ Ejecutar pipeline**, abajo del todo en el panel lateral. Con 20 puntos tarda
alrededor de un minuto.

**Siguiente paso:** [Revisar puntos](Revisar-puntos).
