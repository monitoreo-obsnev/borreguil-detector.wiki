*[Versión en español](Mapa-de-borreguil)*

# Borreguil map

Under the **🌿 RF model map** tab, a model is trained with **your reviewed points** and the
**map of your area** is made, pixel by pixel (10 m). It needs Earth Engine.

At the top you choose **what to map**:

| Option | Categories |
|---|---|
| **Borreguil yes or no** (the default) | borreguil · not a borreguil |
| Moisture | wet · dry |
| Environment and moisture | stream, lake or slope, and within each one wet or dry |

A status line says where each step stands. The steps go in order, each in its own tab.

## 1 · Data

- **Samples**: which points are used and with which category. Under **borreguil yes or no**,
  every point verified as borreguil or not counts (from the field, verified in the app or added
  on the map). In the type levels, only the borreguiles with that level reviewed. Doubtful
  points and what the app only proposes do not count.
- **Are they enough points?** Where your samples are on the Sierra Nevada curve (see below) and
  how many you still need for the minimum.
- **Predictor variables**: those that exist as a continuous map (34: Sentinel-2 and relief).
  They all come selected.
- **Repeated variables**: an option to remove the variables that say almost the same, with
  the VIF or with a PCA. See below.

## 2 · Training table

**📥 Read the variables… in Earth Engine** reads the value of each variable in the 10 m pixel
of each sample: the same pixel that is classified afterwards. If you verify or add points
later, the app tells you which samples still have to be read.

## 3 · Model

**🌲 Train and validate** validates the Random Forest **by zones** (each basin, or cell of
about 5 km, is predicted by a model that has seen no point from it) and then trains the final
model with all the samples. The borreguil threshold is chosen with the F1 or the TSS of the
validation. If the samples or the variables change, the app warns that the model belongs to a
previous table.

## 4 · Map and 5 · Weights

**4 · Map** classifies every pixel of the area and adds the purity within the pixel. Under
"Environment and moisture", the map sets the environment from the closeness to lakes and
streams. **5 · Weights** says how much each variable weighs in the model.

## How many points do I need?

This same procedure was repeated with the 948 reviewed points of Sierra Nevada (315
borreguiles), training with 20, 30… up to 682 points at random and measuring the accuracy in
areas the model had not seen (10 repetitions):

| Reviewed points | Borreguiles | AUC in new areas | |
|---|---|---|---|
| 20 | 7 | 0.896 | below 50, it changes a lot depending on which points they are |
| 50 | 17 | 0.930 | |
| **100** | **33** | **0.951** | **minimum** |
| **250** | **83** | **0.961** | **recommended** |
| 682 (all) | 226 | 0.969 | |

It is a reference: a more varied mountain may need more, and points spread over the whole area
teach more than points concentrated in a few valleys.

## Repeated variables (VIF or PCA)

Many variables say almost the same (the greenness indices, for instance). Under **1 · Data**,
**Remove repeated variables** offers two ways of keeping fewer:

- **With the VIF**: it removes one by one the variable best guessed from the others, while any
  is above the threshold (10 by default).
- **With a PCA**: one variable is kept from each important axis of the PCA (eigenvalue above
  1): among those strongly tied to it (correlation of 0.65 or more), the one that best
  separates the categories on its own.

In both, elevation always stays. They are computed when the values are read under
**2 · Table**, which shows which variables stay; **1 · Data** says how many.

The Random Forest does not need them to be right, but with fewer variables the model is simpler
and its weights are easier to read. In Sierra Nevada:

| Variables | How many | F1 | Borreguil area |
|---|---|---|---|
| All | 34 | 0.858 | 1226 ha |
| VIF ≤ 10 | 14 | 0.865 | 1014 ha |
| PCA + elevation | 4 | 0.861 | 1392 ha |

At the end of **3 · Model**, a table compares the models trained with different variables.
