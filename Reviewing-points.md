*[Versión en español](Revisar-puntos)*

# Reviewing points

When the analysis finishes, the results appear under the **📍 Ground truth** tab. The
**🧭 Model used and accuracy on your field points** section says which model gave the
probability and, if there are field points, how many borreguiles and absences it gets right.

## Who is reviewing

Above the results tabs you can type **who is reviewing** and choose their **profile**
(student, manager or researcher). They are recorded in every point you verify or add on the
map, together with the **certainty** you give. It is all optional and goes into the downloads
(`observer`, `expertise`, `certainty`).

## The six tabs

| Tab | What for |
|---|---|
| **Points map** | All the points, coloured by decision. With **➕ Add points by clicking on the map** you add places you know. |
| **Review points** | The table of points. Selecting one shows its card, and you can verify it, remove it or review its type. |
| **Probabilities** | How the probabilities are spread: two separate groups mean the model tells them apart well. |
| **Variable weights** | Which variables weigh most in the model. |
| **Types and distributions** | The borreguil types (environment, moisture and purity) and the variables that weigh most in the model, with their weight: as boxes, distribution curves, differences at a glance or two at once, comparing borreguil with the rest or by moisture or environment. |
| **Downloads** | Excel, CSV, `puntos.geojson` (to load your work again) and the map as HTML. |

## The card of a point

When you select a row under **Review points**:

- **What weighs most in the model**: the value of the point in the variables that weigh most.
- **📈 This point vs the real borreguiles**: for each variable, where the point falls among
  the borreguiles the model learnt from (from 0 to 100). The green band is the middle half of
  them; the **grey diamond**, the typical non-borreguil. If the point is closer to the diamond
  than to the band, it looks more like a non-borreguil.
- The **orthophoto** with the 10 m pixel of the point (yellow square).

## Verifying

With one or more points selected:

- **✓ Mark as verified borreguil** or **✗ Mark as verified non-borreguil**. Next to them you
  can give the **certainty**: **high** (no doubt), **medium** (some doubt) or **low** (the most
  likely answer, but with quite a lot of doubt). If you cannot tell whether it is a borreguil,
  do not verify it.
- **🗑 Remove from the analysis**: removes it from the map, the table and the downloads.

Verified points count to measure how well the model does. Under **🧭 Model used…**, the
**Accuracy by the certainty and profile of the reviewer** section splits the hits: if the model
fails mostly on low-certainty points, the error may be in the label rather than in the model.

## Reviewing the type

If the point is a borreguil, **🌿 Review the borreguil type** appears. The app proposes:

- **Environment**: stream, lake or slope, from the closeness to lakes and to the rivers and
  streams of OpenStreetMap.
- **Moisture**: wet or dry, from the NDMI.
- **Purity**: how much green there is in the 10 m pixel, from its early-summer NDVI. It is
  **pure** from 75 %; otherwise **mixed-water** if the pixel is or touches water, and
  **mixed-rock** if not. It needs Earth Engine.

Confirm or correct it looking at the orthophoto and click **✓ Save reviewed type**. Only
reviewed types are used to train the type map.

## Adding points by clicking on the map

Under **Points map**, turn on **➕ Add points by clicking on the map**, click where you know
whether there is a borreguil and answer **✓ There is a borreguil**, **✗ There is none** or
**? Not sure** (with the certainty, if you want). The app reads only that point and says what
the model thought before knowing your answer. It is useful in a workshop with people who know
the ground.

## Retraining the model with your points

In the side panel, **Starting model**, tick **Add my points to the model's and retrain it**.
The app retrains the model with the 769 Sierra Nevada points and all your labelled points,
right away and without running again. While it is ticked, it retrains every time you verify or
add a point, and **🧭 Model used…** compares the accuracy on your points with and without them.
To use it another day: **💾 Save the retrained model**, below the tabs.

**Next step:** [Borreguil map](Borreguil-map).
