*[English version](Troubleshooting)*

# Problemas frecuentes

| Qué pasa | Qué hacer |
|---|---|
| Windows bloquea la app | **Más información → Ejecutar de todas formas**. |
| macOS no deja abrir `Instalar Borreguil.command` («no se puede comprobar», «no se puede abrir») | Instálala con la línea de la Terminal ([Primeros pasos, En Mac](Primeros-pasos#en-mac)), que no lo pide, o **Ajustes del Sistema → Privacidad y seguridad → «Abrir igualmente»**. «Clic derecho → Abrir» ya no sirve desde macOS 15. |
| El instalador de Mac dice «ERROR» | Lee lo que dice encima. Casi siempre es la conexión: vuelve a pegar la línea. Si dice que la Terminal no tiene permiso para entrar en el Escritorio: **Ajustes del Sistema → Privacidad y seguridad → Archivos y carpetas → Terminal**, activa **Escritorio** y vuelve a pegarla. |
| En Mac, la ventana sale en blanco o dice «Este Mac necesita una actualización» | Tu Safari es anterior a la 16.4 (macOS 13.0-13.2 sin actualizar, por ejemplo). Actualiza macOS en **Ajustes del Sistema → General → Actualización de software**: basta con la última versión del tuyo. Mientras, con la app abierta, entra con Chrome o Firefox en la dirección que da la ventana, normalmente http://localhost:8501, (en Safari tampoco se ve). Si no puedes actualizarlo y vas a usar la app en Chrome o Firefox, instálala igual con la línea de la Terminal, poniendo `BORREGUIL_SAFARI_ANTIGUO=1` y un espacio delante (con el doble clic no se puede): `BORREGUIL_SAFARI_ANTIGUO=1 /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/monitoreo-obsnev/borreguil-detector/main/instalador/macos/instalar.command)"` (ver [Primeros pasos](Primeros-pasos#en-mac)). |
| En Mac, la app del Escritorio no se abre | Mira las últimas líneas de `Borreguil/salida.log` en tu carpeta personal. Vuelve a pegar la línea del instalador ([Primeros pasos](Primeros-pasos#en-mac)): repara lo que falte. |
| La ventana de la app no se abre o sale en blanco | El programa abre entonces el navegador; si tampoco, entra en la dirección que da la consola, normalmente http://localhost:8501. En Windows, la ventana necesita el motor de Edge (*WebView2 Runtime*, developer.microsoft.com/microsoft-edge/webview2). También se puede abrir con `Borreguil --navegador`. |
| «Sin conexión con GitHub» en **Ayuda**, en la tarjeta **Esta instalación** | La app sigue con los modelos que ya tiene. Para recibir los nuevos, la red tiene que dejar salir el puerto 443 (HTTPS) hacia `raw.githubusercontent.com`, el mismo que usa Earth Engine. |
| Error de Earth Engine | Con **Mi cuenta** (en **1 · Analizar → Datos de satélite**): revisa el identificador de **Tu proyecto de Google Cloud** y vuelve a pulsar **Entrar con Google** y **Probar conexión**. Con la **Cuenta compartida**: prueba más tarde o usa tu proyecto. |
| «Has gastado las horas de cálculo de este mes» | Se han acabado las de la cuenta compartida de MonitorEO. Usa tu propio proyecto (ver [Primeros pasos](Primeros-pasos)) o espera al día 1. |
| Va muy lento | Usa Earth Engine en vez de Planetary Computer. |
| En Resultados, el radar sale como «no se ha leído» | Solo se lee con Earth Engine. Con Planetary Computer, la app usa sola la versión del modelo sin radar. |
| La homogeneidad sale como «—» | Necesita Earth Engine. |
| «Al Shapefile le falta .dbf y .shx» | Selecciona a la vez todos sus ficheros (`.shp`, `.dbf`, `.shx` y `.prj`) o súbelo en un `.zip`. |
| Al subir los puntos de campo, todos salen como pasto húmedo de alta montaña | El fichero no trae columna de etiqueta. Pon una columna `presence` (1 = pasto húmedo de alta montaña, 0 = no). Ver [Puntos de campo](Puntos-de-campo). |
| «La tabla ha cambiado desde que se entrenó este modelo» | Has verificado, añadido o quitado puntos, o cambiado las variables. Lee las muestras nuevas en **2 · Tabla de entrenamiento** y vuelve a entrenar en **3 · Modelo**. |
| El modelo acierta poco en mi zona | Se entrenó solo en Sierra Nevada. Revisa puntos, márcalos como verificados y, en **¿Usar tus puntos para entrenar el modelo?**, elige **Sí, sumar mis puntos a los del modelo (reentrenar)** (o, con muchos puntos, **Sí, hacer un modelo nuevo solo con mis puntos**). Comprueba también que usas el modelo recomendado para tu zona (**Comparar los modelos y cuál usar**). |
| He cambiado solo el tipo de un punto y el modelo no se ha reentrenado | Es lo normal: el modelo solo aprende si hay pasto húmedo de alta montaña. El tipo revisado lo aprende el mapa de tipos al hacer el mapa. Ver [Revisar puntos](Revisar-puntos#el-tipo). |
| Fuera de Sierra Nevada casi todos los puntos salen húmedos (o secos) | La humedad usa un umbral fijo de NDMI (0,100), puesto para Sierra Nevada. Revisa la humedad de algunos puntos de los dos tipos. Ver [Revisar puntos](Revisar-puntos#fuera-de-sierra-nevada). |

¿Sigue sin funcionar? Pulsa **Sugerencias y errores**, arriba a la derecha de la app: desde ahí
puedes abrir una [issue en GitHub](https://github.com/monitoreo-obsnev/borreguil-detector/issues/new/choose) o, sin
cuenta de GitHub, el [formulario anónimo](https://docs.google.com/forms/d/e/1FAIpQLScq7UehnDlaNaYsq9DZNhXc-CxRo57KgdT9e98U0q1xGglRPg/viewform).
Para que el equipo vea qué pasó, pulsa ahí **→ Enviar los registros de este ordenador** (o
**Enviar los registros**, debajo del error): enseña las últimas líneas de lo que hizo la app, sin tu
nombre, correo ni carpetas, y las envía con el formulario anónimo. Ver
[Sugerencias y fallos](Home#sugerencias-y-fallos).
