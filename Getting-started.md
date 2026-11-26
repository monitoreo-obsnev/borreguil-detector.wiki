*[Versión en español](Primeros-pasos)*

# Getting started

## 1. Download and open the app

There is nothing to install: download, unzip and run.

**Where to get it:**

- **If there is a published version** on the
  [Releases](https://github.com/monitoreo-obsnev/borreguil-detector/releases) page, download it
  from there. No account needed.
- **If Releases is empty** (it still is for now), download it from the latest build. You need
  a GitHub account (it is free) and to be signed in: open the
  [list of builds](https://github.com/monitoreo-obsnev/borreguil-detector/actions/workflows/build-standalone.yml?query=is%3Asuccess),
  open the first one (the most recent), scroll down to **Artifacts** and click the one for your
  system. The `.zip` you get has **another one inside**: unzip both. Each build can be
  downloaded for 30 days.

The file for your system:

| Your computer | File |
|---|---|
| Windows 10/11 | `Borreguil-windows.zip` |
| macOS Apple Silicon (M1–M4), macOS 15 or later | `Borreguil-macos-arm64.zip` |
| macOS Intel | `Borreguil-macos-intel.zip` (only if it has been built separately) |
| Linux | `Borreguil-linux.tar.gz` |

- **Windows**: unzip and open `Borreguil.exe`. If "Windows protected your PC" appears, click
  **More info → Run anyway**.
- **macOS**: unzip the `.zip` (if there is another one inside, that one too). The first time,
  macOS blocks the program because it is not signed, and since macOS 15 "right-click → Open"
  no longer works. Unblock it in one of these two ways:
  - **In Terminal** (the most reliable: it unblocks the whole folder at once): type
    `xattr -dr com.apple.quarantine ` **with a space at the end**, drag the `Borreguil`
    folder onto the Terminal window and press **Return**. Then double-click `Borreguil`.
  - **Without Terminal**: double-click `Borreguil`; when it says it cannot be opened, click
    **OK**. Go to **System Settings → Privacy & Security**, scroll to the bottom, click
    **"Open Anyway"** and enter your password. If another similar warning appears when you
    continue, use the Terminal way.
- **Linux**: `tar -xzf Borreguil-linux.tar.gz`, `cd Borreguil` and `./Borreguil`.

A console window opens (do not close it) and, a few seconds later, **the app in its own
window**. To close the program, close that window. The first start takes 30–60 seconds. If the
window cannot open (on Windows, if the Edge engine, WebView2, is missing), the app opens in the
browser; if not even that, go to the address shown in the console, usually
http://localhost:8501. To always open it in the browser: `Borreguil --navegador`.

**The program updates itself.** When it opens, it checks GitHub for a new version of the
app. If there is one, it downloads it, checks it and starts with it; the console says "App
actualizada". Without internet, it opens with the one it already had. There is no need to
download it again.

When it opens, the app fetches new or updated models from GitHub; the last line of the side
panel says whether they are up to date.

## 2. Earth Engine or Planetary Computer

The app computes the variables with one of these two free services. You choose it in the side
panel, under **Satellite data source**.

| | Google Earth Engine | Microsoft Planetary Computer |
|---|---|---|
| Account | No: by default, the MonitorEO shared account; or yours | No |
| Speed | Seconds: it computes on Google's servers | Slower: it downloads the images |
| Radar (Sentinel-1) | Yes (AUC 0.847) | No: it uses a model without radar (AUC 0.833) |
| Borreguil purity and the map of your area | Yes | No |

**With the MonitorEO shared account there is nothing to do.** With the **Google Cloud
project** field empty, which is how it comes, the app computes like the MonitorEO tools: it
asks their service for a one-hour permission, renewed by itself, with no sign-in. Each
computer has some Earth Engine compute hours a month, for non-commercial use; below the
field, the app says how many you have left.

**With your own account** (for large maps, or if those hours run out), once per computer:

1. Sign up at https://earthengine.google.com for non-commercial use and create or choose a
   Google Cloud project. Write down its identifier (for example, `ee-yourname`).
2. In the app, type the project under **Google Cloud project** and click
   **🔑 Authenticate GEE**.
3. Choose your Google account in the browser and accept. Then, **✓ Test connection**.

The credentials stay on your computer. To go back to the shared account, leave the field
empty.

## 3. The first test: 20 example points

On the start screen, click **▶ Try with 20 example points from Sierra Nevada**. The app
analyses 12 borreguiles and 8 places without borreguil (with Earth Engine, about a minute) and
shows the results. It is the quickest way to see what it does.

## 4. With your points

In the side panel, **Inputs**:

- **Have points?** Choose **📁 Upload file** and upload them under **Your points** (KML,
  GeoJSON, Shapefile or CSV). A Shapefile is uploaded by selecting all its files at once
  (`.shp`, `.dbf`, `.shx` and `.prj`) or as a `.zip`.
- **No points?** Choose **🎲 Generate randomly within the area**, give the area and the
  strategy: **Spread across elevation** (five equal bands), **At random**, **At random, a
  minimum distance apart** or **By quartiles of a layer**.
- **Have a layer of probable areas?** With **By quartiles of a layer** you upload a polygon
  layer (GeoPackage or GeoJSON). If it has a `cuartil` column (1 to 4), the app uses it
  without asking; if not, you choose the numeric field to compute the quartiles from (1 is the
  25 % of the polygons with the highest values). 75 % of the points (adjustable) fall in the
  polygons of quartile 1 and the rest in the others, at random by area. The points carry no
  label: reviewing them gives borreguiles and absences, and each one keeps its quartile.
- **Field data in a separate file?** Upload it under **Optional: field points to check the
  model**. See [Field points](Field-points).

Then click **▶ Run pipeline**, at the very bottom of the side panel. With 20 points it takes
about a minute.

**Next step:** [Reviewing points](Reviewing-points).
