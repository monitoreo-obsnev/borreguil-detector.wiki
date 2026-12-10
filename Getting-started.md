*[Versión en español](Primeros-pasos)*

# Getting started

## 1. Download and open the app

On **Windows and Linux** there is nothing to install: download, unzip and run. On **Mac**,
an installer sets the app up in your account with one line in Terminal (see
[On Mac](#on-mac), below).

**Where to get it** (Windows and Linux):

- **If there is a published version** on the
  [Releases](https://github.com/monitoreo-obsnev/borreguil-detector/releases) page, download it
  from there. No account needed.
- **If Releases is empty**, download it from the latest build. You need
  a GitHub account (it is free) and to be signed in: open the
  [list of builds](https://github.com/monitoreo-obsnev/borreguil-detector/actions/workflows/build-standalone.yml?query=is%3Asuccess),
  open the first one (the most recent), scroll down to **Artifacts** and click the one for your
  system. The `.zip` you get has **another one inside**: unzip both. Each build can be
  downloaded for 30 days.

The file for your system:

| Your computer | File |
|---|---|
| Windows 10/11 | `Borreguil-windows.zip` |
| macOS (Apple Silicon or Intel) | Nothing: it is installed with one line in Terminal ([On Mac](#on-mac)) |
| Linux | `Borreguil-linux.tar.gz` |

- **Windows**: unzip and open `Borreguil.exe`. If "Windows protected your PC" appears, click
  **More info → Run anyway**.
- **Linux**: `tar -xzf Borreguil-linux.tar.gz`, `cd Borreguil` and `./Borreguil`.

### On Mac

Like the installers of MonitorEO and eHabitat+. It works on Apple Silicon (M1–M4) and Intel,
with **Safari 16.4 or later** (macOS 13.3 or later, or macOS 11 and 12 with Safari up to
date), because the app window uses its web engine. Your version: Safari → About Safari. If it
is older, update macOS first (System Settings → General → Software Update); the installer
checks it and, if needed, tells you before downloading anything.

If you cannot update it and will use the app in Chrome or Firefox, install it anyway with the
Terminal line, putting `BORREGUIL_SAFARI_ANTIGUO=1` and a space in front (it cannot be done
with the double click):

```bash
BORREGUIL_SAFARI_ANTIGUO=1 /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/monitoreo-obsnev/borreguil-detector/main/instalador/macos/instalar.command)"
```

When you open it, its window says at which address to see it in Chrome or Firefox (usually
http://localhost:8501); keep that window open while you use it.

1. Open the **Terminal** app (in *Applications → Utilities*; or press **Cmd + Space** and
   type "Terminal").
2. Copy this line, paste it into Terminal and press **Return**:

   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/monitoreo-obsnev/borreguil-detector/main/instalador/macos/instalar.command)"
   ```

3. Wait until it finishes. The first time it takes a few minutes: it downloads about 0.3 GB
   (Python and the scientific libraries) and takes 1.4 GB. If macOS asks whether Terminal may
   access the Desktop, click **Allow**.
4. When it ends, the app opens by itself and **Borreguil** stays on the Desktop. To open it
   another day: double-click it. There is no security warning, because your own Mac creates
   the app.

Everything goes into the `Borreguil` folder of your account (the one with your data), with no
administrator rights. To reinstall or repair it, paste the same line again: if Python and the
libraries are fine, it only updates the app (a few seconds). If you had the previous Mac
version (the `Borreguil` folder unzipped from `Borreguil-macos-arm64.zip`), you can delete that
folder: your saved models stay in the `Borreguil` folder of your account.

**Without Terminal**: the Releases (from the next version) have `Borreguil-macos.zip`. Unzip it
and double-click **`Instalar Borreguil.command`**. As it is not signed, the first time macOS
will not open it: click **OK**, go to **System Settings → Privacy & Security**, scroll to the
bottom, click **"Open Anyway"** and double-click it again. Terminal opens and it goes on as
above, from step 3.

### When it opens

A console window opens (do not close it; on Mac there is none: what it would show goes to the
file `salida.log` in the `Borreguil` folder) and, a few seconds later, **the app in its own
window**. To close the program, close that window. The first start takes 30–60 seconds. If the
window cannot open (on Windows, if the Edge engine, WebView2, is missing), the app opens in the
browser; if not even that, go to the address shown in the console, usually
http://localhost:8501. To always open it in the browser: `Borreguil --navegador`.

**The program updates itself.** When it opens, it checks GitHub for a new version of the
app. If there is one, it downloads it, checks it and starts with it; the console says "App
actualizada". Without internet, it opens with the one it already had. There is no need to
download it again.

When it opens, the app fetches new or updated models from GitHub. In **Help**, the
**This installation** card says whether they are up to date.

## 2. Earth Engine or Planetary Computer

The app computes the variables with one of these two free services. You choose it in
**1 · Analyse**, under **Satellite data**: **Shared account** and **My account** are Earth Engine;
the third option is **Microsoft Planetary Computer**.

| | Google Earth Engine | Microsoft Planetary Computer |
|---|---|---|
| Account | No: by default, the MonitorEO shared account; or yours | No |
| Speed | Seconds: it computes on Google's servers | Slower: it downloads the images |
| Radar (Sentinel-1) | Yes (AUC 0.847) | No: it uses a model without radar (AUC 0.833) |
| Pixel homogeneity and the map of your area | Yes | No |

**With the MonitorEO shared account there is nothing to do.** **Shared account** is the one
chosen by default: the app computes like the MonitorEO tools, it asks their service for a one-hour
permission, renewed by itself, with no sign-in. Each computer has some Earth Engine compute hours
a month, for non-commercial use; how many you have left is shown in **Help**, on the
**This installation** card.

**With your own account** (for large maps, or if those hours run out), once per computer:

1. Sign up at https://earthengine.google.com for non-commercial use and create or choose a
   Google Cloud project. Write down its identifier (for example, `ee-yourname`).
2. In the app, under **Satellite data**, choose **My account**, type the project under **Your
   Google Cloud project** and click **Sign in with Google**.
3. Choose your Google account in the browser and accept. Then, if you want, check that it works
   with **Test connection**.

The credentials stay on your computer and the app remembers the project. To go back to the shared
account, choose **Shared account**.

## 3. The first test: 20 example points

On the start screen, click **Try an example** (20 points from Sierra Nevada · one minute). The
app analyses 12 alpine wet meadows and 8 places without alpine wet meadow (with Earth Engine, about
a minute) and shows the results. It is the quickest way to see what it does. Below the button you
can download the table of those 20 points.

## 4. With your points

On the start screen, click **Analyse my points**: **1 · Analyse** opens. On the left there is
the panel with the options, from top to bottom; on the right, the **Your points and your area**
map, to check that everything falls where you expect.

- **Your area**: a protected area (by its OpenStreetMap name or by its WDPA code), a polygon you
  upload or draw, or the rectangle **around the points**.
- **Your points**, under **Point source**:
  - **Have points?** Choose **Upload a file** and upload them under **Points to be verified**
    (KML, GeoJSON, Shapefile or CSV). A Shapefile is uploaded by selecting all its files at once
    (`.shp`, `.dbf`, `.shx` and `.prj`) or as a `.zip`.
  - **No points?** Choose **Generate random points**, how many (**How many points**, from 30 to
    1000) and the **Sampling strategy**: **Random points**, **Random but separated by a minimum
    distance**, **Random but stratified by altitude** or, in 14 protected areas, **Random by
    probability class** (it appears if your area is one of them).
  - **Field data in a separate file?** Upload it under **Points already verified for external
    validation (optional)**. See [Field points](Field-points).
- **Models to get candidate training points**: the model (see
  [Which model to choose](English#which-model-to-choose)), whether you want to **use your points
  to train it** and the presence **threshold**.
- **Satellite data**: the account (see above) and the **years** of the images.
- **Aerial images**: which orthophoto the photo of each point comes from, **Worldwide** (ESRI) or
  **By country**.

Then click **Analyse the N points** (the button says how many), at the end of the panel. With 20
points it takes about a minute. The results come in five views: **Map**, **Table**, **Types**,
**The model** and **Downloads** (see [Reviewing points](Reviewing-points#the-results)).

**Next step:** [Reviewing points](Reviewing-points).
