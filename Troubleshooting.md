*[Versión en español](Problemas-frecuentes)*

# Troubleshooting

| What happens | What to do |
|---|---|
| Windows blocks the app | **More info → Run anyway**. |
| macOS will not open `Instalar Borreguil.command` ("cannot be verified", "cannot be opened") | Install it with the Terminal line ([Getting started, On Mac](Getting-started#on-mac)), which does not ask, or **System Settings → Privacy & Security → "Open Anyway"**. "Right-click → Open" no longer works since macOS 15. |
| The Mac installer says "ERROR" | Read what it says above. It is almost always the connection: paste the line again. If it says Terminal may not access the Desktop: **System Settings → Privacy & Security → Files and Folders → Terminal**, turn on **Desktop** and paste it again. |
| On Mac, the window is blank or says "Este Mac necesita una actualización" (this Mac needs an update) | Your Safari is older than 16.4 (for example macOS 13.0–13.2 not updated). Update macOS in **System Settings → General → Software Update**: the latest version of yours is enough. Meanwhile, with the app open, open in Chrome or Firefox the address the window shows, usually http://localhost:8501, (it does not work in Safari either). If you cannot update it and will use the app in Chrome or Firefox, install it anyway with the Terminal line, putting `BORREGUIL_SAFARI_ANTIGUO=1` and a space in front (it cannot be done with the double click): `BORREGUIL_SAFARI_ANTIGUO=1 /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/monitoreo-obsnev/borreguil-detector/main/instalador/macos/instalar.command)"` (see [Getting started](Getting-started#on-mac)). |
| On Mac, the Desktop app does not open | Look at the last lines of `Borreguil/salida.log` in your home folder. Paste the installer line again ([Getting started](Getting-started#on-mac)): it repairs what is missing. |
| The app window does not open or is blank | The program then opens the browser; if not even that, go to the address shown in the console, usually http://localhost:8501. On Windows, the window needs the Edge engine (*WebView2 Runtime*, developer.microsoft.com/microsoft-edge/webview2). You can also open it with `Borreguil --navegador`. |
| "No connection to GitHub" in **Help**, on the **This installation** card | The app goes on with the models it already has. To receive new ones, the network has to let port 443 (HTTPS) out to `raw.githubusercontent.com`, the same one Earth Engine uses. |
| Earth Engine error | With **My account** (in **1 · Analyse → Satellite data**): check the identifier in **Your Google Cloud project** and click **Sign in with Google** and **Test connection** again. With the **Shared account**: try again later or use your project. |
| "Has gastado las horas de cálculo de este mes" (you have spent this month's compute hours) | The MonitorEO shared account hours have run out. Use your own project (see [Getting started](Getting-started)) or wait until the 1st. |
| It is very slow | Use Earth Engine instead of Planetary Computer. |
| In Results, the radar appears as "not read" | It is only read with Earth Engine. With Planetary Computer, the app uses the version of the model without radar by itself. |
| Homogeneity appears as "—" | It needs Earth Engine. |
| "The Shapefile is missing .dbf and .shx" | Select all its files at once (`.shp`, `.dbf`, `.shx` and `.prj`) or upload it as a `.zip`. |
| When uploading the field points, all of them come out as alpine wet meadow | The file has no label column. Add a `presence` column (1 = alpine wet meadow, 0 = no). See [Field points](Field-points). |
| "The table has changed since this model was trained" | You verified, added or removed points, or changed the variables. Read the new samples under **2 · Training table** and train again under **3 · Model**. |
| The model does poorly in my area | It was trained only in Sierra Nevada. Review points, mark them as verified and, under **Use your points to train the model?**, choose **Yes, add my points to the model's (fine-tune)** (or, with many points, **Yes, make a new model with only my points**). Also check that you use the model recommended for your area (**Compare the models and which one to use**). |
| I only changed the type of a point and the model did not retrain | That is expected: the model only learns whether there is an alpine wet meadow. The reviewed type is learnt by the type map when you make the map. See [Reviewing points](Reviewing-points#the-type). |
| Outside Sierra Nevada almost all points come out wet (or dry) | Moisture uses a fixed NDMI threshold (0.100), set for Sierra Nevada. Review the moisture of a few points of both kinds. See [Reviewing points](Reviewing-points#outside-sierra-nevada). |

Still not working? Click **Suggestions and errors**, at the top right of the app: from there you
can open an [issue on GitHub](https://github.com/monitoreo-obsnev/borreguil-detector/issues/new/choose) or, without a
GitHub account, the [anonymous form](https://docs.google.com/forms/d/e/1FAIpQLScq7UehnDlaNaYsq9DZNhXc-CxRo57KgdT9e98U0q1xGglRPg/viewform).
For the team to see what happened, press there **→ Send the logs of this computer** (or **Send
the logs**, under the error): it shows the newest lines of what the app did, without your name,
email or folders, and sends them with the anonymous form. See
[Suggestions and errors](English#suggestions-and-errors).
