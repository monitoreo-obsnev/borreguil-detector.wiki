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

Al abrirse, la app trae de GitHub los modelos nuevos o actualizados. En **Ayuda**, la tarjeta
**Esta instalación** dice si están al día.

## 2. Earth Engine o Planetary Computer

La app calcula las variables con uno de estos dos servicios gratuitos. Se elige en
**1 · Analizar**, en **Datos de satélite**: **Cuenta compartida** y **Mi cuenta** son Earth Engine;
la tercera opción es **Microsoft Planetary Computer**.

| | Google Earth Engine | Microsoft Planetary Computer |
|---|---|---|
| Cuenta | No: de entrada, la cuenta compartida de MonitorEO; o la tuya | No |
| Velocidad | Segundos: calcula en los servidores de Google | Más lento: descarga las imágenes |
| Radar (Sentinel-1) | Sí (AUC 0,847) | No: usa un modelo sin radar (AUC 0,833) |
| Homogeneidad del píxel y mapa de tu zona | Sí | No |

**Con la cuenta compartida de MonitorEO no hay que hacer nada.** **Cuenta compartida** es la que
viene elegida: la app calcula como las herramientas de MonitorEO, pide a su servicio un permiso
de una hora, que se renueva solo, sin iniciar sesión. Cada ordenador tiene unas horas de cálculo
de Earth Engine al mes, para uso no comercial; cuántas te quedan lo dice **Ayuda**, en la tarjeta
**Esta instalación**.

**Con tu propia cuenta** (para mapas grandes, o si se acaban esas horas), una sola vez por
ordenador:

1. Regístrate en https://earthengine.google.com con uso no comercial y crea o elige un
   proyecto de Google Cloud. Anota su identificador (por ejemplo, `ee-tunombre`).
2. En la app, en **Datos de satélite**, elige **Mi cuenta**, escribe el proyecto en **Tu proyecto
   de Google Cloud** y pulsa **Entrar con Google**.
3. Elige tu cuenta de Google en el navegador y acepta. Después, si quieres, comprueba que funciona
   con **Probar conexión**.

Las credenciales se quedan en tu ordenador y la app recuerda el proyecto. Para volver a la cuenta
compartida, elige **Cuenta compartida**.

## 3. La primera prueba: 20 puntos de ejemplo

En la pantalla de inicio, pulsa **Prueba un ejemplo** (20 puntos de Sierra Nevada · 1 minuto). La
app analiza 12 pastos húmedos de alta montaña y 8 sitios sin pasto húmedo de alta montaña (con
Earth Engine, alrededor de un minuto) y enseña los resultados. Es la forma más rápida de ver qué
hace. Debajo del botón se puede descargar la tabla de esos 20 puntos.

## 4. Con tus puntos

En la pantalla de inicio, pulsa **Analiza mis puntos**: se abre **1 · Analizar**. A la izquierda
está el panel con las opciones, de arriba abajo; a la derecha, el mapa **Tus puntos y tu zona**,
para comprobar que todo cae donde esperas.

- **Tu zona de estudio**: un área protegida (por su nombre en OpenStreetMap o por su código WDPA),
  un polígono que subes o dibujas, o el rectángulo **alrededor de los puntos**.
- **Tus puntos**, en **Origen de los puntos**:
  - **¿Tienes puntos?** Elige **Subir un archivo** y súbelos en **Puntos pendientes de verificar**
    (KML, GeoJSON, Shapefile o CSV). Un Shapefile se sube seleccionando a la vez todos sus
    ficheros (`.shp`, `.dbf`, `.shx` y `.prj`) o en un `.zip`.
  - **¿No tienes puntos?** Elige **Generar puntos aleatorios**, cuántos (**Cuántos puntos**, de 30
    a 1000) y **Cómo se reparten**: **Puntos al azar**, **Al azar, separados una distancia
    mínima**, **Al azar, estratificados por altitud** o, en 14 espacios protegidos, **Al azar, por
    clase de probabilidad** (sale si tu zona es uno de ellos).
  - **¿Tienes datos de campo en un fichero aparte?** Súbelos en **Puntos ya verificados para
    validación externa (opcional)**. Ver [Puntos de campo](Puntos-de-campo).
- **Modelos para obtener puntos de entrenamiento candidatos**: el modelo (ver
  [Qué modelo elegir](Home#qué-modelo-elegir)), si quieres **usar tus puntos para entrenarlo** y el
  **umbral** de presencia.
- **Datos de satélite**: la cuenta (ver arriba) y los **años** de las imágenes.
- **Imágenes aéreas**: de qué ortofoto sale la foto de cada punto, **Mundial** (ESRI) o
  **Por país**.

Después pulsa **Analizar y ver los resultados**, al final del panel. Con 20 puntos tarda alrededor
de un minuto. Los resultados salen en cinco vistas: **Mapa**, **Tabla**, **Tipos**, **El modelo** y
**Descargas** (ver [Revisar puntos](Revisar-puntos#los-resultados)).

**Siguiente paso:** [Revisar puntos](Revisar-puntos).
