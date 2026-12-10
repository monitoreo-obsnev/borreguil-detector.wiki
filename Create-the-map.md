*[Versión en español](Hacer-el-mapa)*

# Create the map

In **3 · Create the map**, a model is trained with **your reviewed points** and the
**map of your area** is made, pixel by pixel (10 m). It needs Earth Engine.

At the top you choose **What to map:**

| Option | Categories |
|---|---|
| **Alpine wet meadow yes or no** (the default) | alpine wet meadow · not an alpine wet meadow |
| **By topography** | stream · lake · slope, with the yes-or-no model: the topography of each pixel comes from its closeness to lakes and streams |
| **By moisture** | wet · dry |
| **By topography and moisture** | stream, lake or slope and, within each one, wet or dry |

A status line says where each step stands. The steps go in order, each in its own tab.

## 1 · Data

- **Samples**: which points are used and with which category. Under **alpine wet meadow yes or no**,
  every point verified as alpine wet meadow or not counts (from the field, verified in the app or added
  on the map). In the type levels, only the alpine wet meadows with that level reviewed. Doubtful
  points and what the app only proposes do not count.
- **Is it all set for making my map?** The answer (yes, yes but unreliable, or not yet)
  and a summary of your points.
- **Are there enough points?** Where your samples are on the Sierra Nevada curve (see below) and
  how many you still need for the minimum.
- **Select predictor variables for mapping**: those that exist as a continuous map (34: Sentinel-2 and relief).
  They all come selected. The Sentinel-2 ones are from early summer (15 Jun – 24 Jul), late
  summer (1 Aug – 29 Sep) and June–September statistics (1 Jun – 29 Sep) of each year; the
  "variability" is the standard deviation. Clouds are removed from the images first: in early
  and late summer, also their shadows, cirrus and dark or saturated pixels (not snow); in the
  June–September ones, also snow (not cloud shadows).
- **Correlated variables**: an option to remove the variables that say almost the same, with
  the VIF or with a PCA. See below.

## 2 · Training table

**Read the variables of N samples from Earth Engine** reads the value of each variable in the 10 m pixel
of each sample: the same pixel that is classified afterwards. If you verify or add points
later, the app tells you which samples still have to be read.

## 3 · Model

**Train and validate** validates the Random Forest **by zones** (each basin, or cell of
about 5 km, is predicted by a model that has seen no point from it) and then trains the final
model with all the samples. The threshold is, by default, the one with the highest F1 in the
validation; the highest-TSS one or a manual value can also be used. If the samples or the variables change, the app warns that the model belongs to a
previous table.

## 4 · Map and 5 · Weights

**4 · Map** classifies every pixel of the area and adds the pixel homogeneity. Under
"By topography" and "By topography and moisture", the map sets the topography from the closeness
to lakes and streams. Click a pixel of the map: a pop-up opens with its category, its
probability, its homogeneity and its topography. The layers are chosen in the **▤** box at the
top right, which comes folded (hover over it or click it to open it); below it is the opacity of
the layers. **5 · Weights** says how much each variable weighs in the model and, below, what
the ones that weigh most look like in each category the model learns (boxes, curves, standardized
median difference or two variables at once), each with its map colour.

## How many points do I need?

This same procedure, with the VIF (threshold 10), was repeated with the 948 reviewed points of Sierra Nevada (315
alpine wet meadows), training with 20, 30… up to 682 points at random and measuring the accuracy in
areas the model had not seen (10 repetitions):

| Reviewed points | Alpine wet meadows | AUC in new areas | |
|---|---|---|---|
| 20 | 7 | 0.896 | below 50, it changes a lot depending on which points they are |
| 50 | 17 | 0.930 | |
| **100** | **33** | **0.951** | **minimum** |
| **250** | **83** | **0.961** | **recommended** |
| 682 (all) | 226 | 0.969 | |

It is a reference: a more varied mountain may need more, and points spread over the whole area
teach more than points concentrated in a few valleys.

### The curve with your points

In your area, what counts is the curve with **your** points. Under **3 · Model**, after
training, **Would more points help?** → **Compute the performance curve** repeats the model's validation by zones, with
the same folds. In each fold, the model learns from only 25, 50 or 75 % of the points of the
other zones, with 3 draws of each share; 100 % is the model's own validation.

It then looks at what happens from half of the points to all of them, that is, with twice as
many:

- If the AUC rises by **0.010 or more**: **it is still rising**. With twice as many points as
  now, expect it to rise by about as much, or a little less.
- If it rises less: **it has almost stopped rising**. More similar points will hardly change
  the map.

With the 948 Sierra Nevada points, from half to all the AUC rises by 0.004 (from 0.964 to
0.968). With about a thousand points, the curve takes half a minute.

## Correlated variables (VIF or PCA)

Many variables say almost the same (the greenness indices, for instance). Under **1 · Data**,
**Remove correlated variables** offers two ways of keeping fewer:

- **With the VIF**: it removes one by one the variable best guessed from the others, while any
  is above the threshold (10 by default).
- **With a PCA**: one variable is kept from each important axis of the PCA (eigenvalue above
  1): among those strongly tied to it (correlation of 0.65 or more), the one that best
  separates the categories on its own.

By default none is removed. In both, elevation always stays. They are computed from the
values of the samples, which are read under **2 · Training table**.

The **Apply the VIF** (or **Apply the PCA**) button shows under **1 · Data** which variables
stay and why, and leaves **only those selected** under **Select predictor variables for mapping**.
**Select the previous ones again** brings back the previous ones, for instance to train with all of them
and compare.

The Random Forest does not need them to be right, but with fewer variables the model is simpler
and its weights are easier to read. In Sierra Nevada:

| Variables | How many | F1 | Alpine wet meadow area |
|---|---|---|---|
| All | 34 | 0.858 | 1226 ha |
| VIF ≤ 10 | 14 | 0.865 | 1014 ha |
| PCA + elevation | 4 | 0.861 | 1392 ha |

At the end of **3 · Model**, a table compares the models trained with different variables.
