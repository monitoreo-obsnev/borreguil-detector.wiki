*[Versión en español](Home)*

# Borreguil · Wet Meadow Finder

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24571286.svg)](https://doi.org/10.5281/zenodo.24571286)

*Find and map borreguiles (mountain wet meadows)*

**Borreguiles** are the wet meadows of high mountains (*mountain wet meadows*; in Spanish,
*cervunales higroturbosos*). This app helps you **find them in an area** and **map them** with
satellite imagery, relief and aerial imagery, and Random Forest models trained in Sierra
Nevada. Managers with no previous experience can use it, but the method is scientific: every
result comes with its validation.

## What it does

1. **It looks at your points.** For each point it computes variables from Sentinel-1 (radar),
   Sentinel-2, relief and the texture of the aerial image, and a Random Forest trained in
   Sierra Nevada estimates the probability that it is a borreguil, and of which type
   (topography, moisture and pixel homogeneity).
2. **It lets you review them.** You see each point on the orthophoto, verify it as borreguil or
   not (with who reviews, their profile and their certainty) and correct its type.
3. **It maps your area.** With the reviewed points it trains a model for your area, validates
   it by zones and classifies every 10 m pixel.

No points? The app generates them at random in your area.

## Where to start

| I want to... | Page |
|---|---|
| Install the app, connect Earth Engine and run the first test | [Getting started](Getting-started) |
| Prepare my field data (template, columns, absences) | [Field points](Field-points) |
| Understand the results and review the points | [Reviewing points](Reviewing-points) |
| Map borreguiles in my area and know how many points I need | [Borreguil map](Borreguil-map) |
| Solve a problem | [Troubleshooting](Troubleshooting) |

The [full manual](https://github.com/monitoreo-obsnev/borreguil-detector/blob/main/MANUAL.md) (in
Spanish) explains every option in detail.

## Which model to choose

The app comes with **six models**, numbered from highest to lowest accuracy. All of them use
terrain, Optical Sentinel-2 and an aerial photo of each point; they differ in three things:
which orthophoto the photo comes from (**ESRI**, worldwide, or **PNOA**, Spain only), whether
they use the **infrared orthophoto** and whether they use **Radar Sentinel-1**.

| Model | Uses | AUC (performance) | Processing time (100 points) | Usable in |
|---|---|---|---|---|
| **Model-1** | radar, optical, terrain, PNOA photo and infrared | 0.948 | about 2.0 min | Andalusia, Catalonia and the Canary Islands |
| **Model-2** | radar, optical, terrain, ESRI photo and infrared | 0.945 | about 2.0 min | Andalusia, Catalonia, the Canary Islands and Portugal |
| **Model-3** | optical, terrain, ESRI photo and infrared | 0.937 | about 1.3 min | Andalusia, Catalonia, the Canary Islands and Portugal |
| **Model-4** | radar, optical, terrain and PNOA photo | 0.858 | about 1.6 min | Spain |
| **Model-5** | radar, optical, terrain and ESRI photo | 0.847 | about 1.6 min | Anywhere |
| **Model-6** | optical, terrain and ESRI photo | 0.833 | about 0.9 min | Anywhere |

**Which one to use:** in Andalusia, Catalonia and the Canary Islands, **Model-1**; in the rest
of Spain, **Model-4**; in Portugal, **Model-2**; elsewhere in the world, **Model-5** (the one
chosen by default). When you analyse, the app checks that the model can be used in your area
and tells you which one is recommended. The same table is in the app, under **Compare the
models and which one to use**.

- The **AUC** tells how well the model separates an alpine wet meadow from what is not one
  (0.5 is like tossing a coin and 1 is always right), **measured in Sierra Nevada**, on areas
  the model had not seen while training.
- **Without radar**: with Microsoft Planetary Computer the Radar Sentinel-1 is not read and,
  with the ESRI models, the app uses their version trained without it on its own (that of
  Model-3 and that of Model-6). The PNOA models have no version without radar: use them with
  Earth Engine.
- **Time** was measured with Earth Engine; it depends on the network and on how spread out
  the points are.

All of them were trained with 769 points from Sierra Nevada. **In other mountains, review the
results before trusting them**: the app tells you how accurate it is on your verified points,
and with them you can **fine-tune** the model or **make a new one from scratch** (see
[Reviewing points](Reviewing-points#training-the-model-with-your-points)).

## Suggestions and errors

To suggest a change or report something that does not work, use the **💬 Suggest a change or
report an error** button of the app (side panel, at the bottom). There are two ways:

- **[An issue on GitHub](https://github.com/monitoreo-obsnev/borreguil-detector/issues/new/choose)**: public, with a GitHub account;
  you can paste screenshots and follow the answer.
- **[The anonymous form](https://docs.google.com/forms/d/e/1FAIpQLScq7UehnDlaNaYsq9DZNhXc-CxRo57KgdT9e98U0q1xGglRPg/viewform)**:
  no account, no name and no email, so nobody can answer you. It asks what you want to do, in which
  part of the app, the version, the computer and the description and, if you like, a link to
  screenshots and the text of the console. If you open it from the app's button, the version is
  already filled in.

**Send the logs** (since version 1.0.4, as in the MonitorEO assistant). The app writes what it does
and the errors it has in `registro.log`, in the **Borreguil** folder of your user (it keeps only the
newest part). If something fails, press **→ Send the logs of this computer**, inside **💬 Suggest a
change or report an error**, or **Send the logs**, under the error. A window opens with the newest
lines, **without your folders, user name, computer name, email addresses, keys or your Earth Engine
project**: read them, delete or change anything you prefer not to send, say if you like what you
were doing and in which part of the app, and press **Send** (or **Cancel**). They reach the team
with the anonymous form, in "Console text".
