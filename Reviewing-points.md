*[Versión en español](Revisar-puntos)*

# Reviewing points

When the analysis finishes, the app opens **Results**. At the top, some cards say how many
points the model sees as alpine wet meadow and how many not, how accurate it is on your field
points and which **model** was used. The **Model used and accuracy on your field points**
section gives the details: which model gave the probability and, if there are field points, how
many alpine wet meadows and absences it gets right. Then each point is reviewed in
**2 · Review**.

## Who is reviewing

Above the results views you can type **Who is reviewing (optional)** and choose their
**Profile (optional)** (student, manager or researcher). They are recorded in every point you
review or add on the map, together with the **certainty** you give. It is all optional and goes
into the downloads (`observer`, `expertise`, `certainty`).

## The results

The results are shown in five views, chosen with the cards at the top:

| View | What for |
|---|---|
| **Map** | The points on the orthophoto, coloured by their result (green, alpine wet meadow; red, not). Click one to see its pop-up. With **Add points by clicking on the map** you add places you know. |
| **Table** | Each point with its figures: the probability and the 3 variables that weigh most in the model. Hover over the name of a column to see what it is. Select rows and press **Review** to review them in **2 · Review**. |
| **Types** | What the app has found: how the probabilities are spread (two separate groups mean the model tells them apart well); how many points there are of each result, and the alpine wet meadow types (topography, moisture and pixel homogeneity), each category with its colour, the same throughout the app: stream green, lake blue, slope yellow-green. |
| **The model** | What the model looks at: the weight of each variable and, below, **The ones that weigh most, group by group**, as **Boxes**, **Distribution curves**, **Standardised median difference** or **Two variables at once**: alpine wet meadow versus not, or by moisture or topography. Hovering over the name of a variable, or over its box, curve or dot, shows a pop-up with what it measures. |
| **Downloads** | Excel, CSV, `puntos.geojson` (to load your work again), the map as HTML and the study area (GeoJSON); and **Save trained model**. |

On the Results map and on the map of all the points in **2 · Review**, the layers are chosen in
the **▤** box at the top right, which comes folded: hover over it or click it to open it.

## The 2 · Review screen

- **On the left**, how many points you have reviewed ("Points reviewed: N of M") and the list of
  points, with their probability and result. Above the list you choose which points are shown
  and in what order: *Not reviewed*, *Doubtful first*, *All*, *Probability, low to high* and
  *Probability, high to low*.
- **At the top, the map of all the points.** Click a point to open it and review it; the white
  ring marks the one you have open.
- **Below, the card of the point** and its review.
- **At the end, the "All the points" table.** Click a column name to sort (click again to
  reverse) and a row to review that point. With the box on the left of each row you can tick
  several and review them together.

**Selecting and deselecting.** With points ticked in the table, clicking one of them on the map
removes it from the selection, and clicking another adds it (selected points have a white ring).
Inside the map, at the top right, **Deselect points (N)** clears them all and keeps open the point
you were looking at; the same button also appears next to the review, where it says "N points
selected". With a single point
open, the button is **Deselect the point**: it closes it and, until you open another from the map
or the list, the card says "No point is open".

## The card of a point

- **What weighs most in the model**: the value of the point in the 3 variables that weigh most,
  next to that of the real alpine wet meadows.
- **This point vs the real alpine wet meadows**: for each variable, where the point falls among
  the alpine wet meadows the model learnt from (from 0 to 100). The green band is the middle half
  of them and the line, their median. If almost all the coloured dots fall in the band, the
  point looks like them; the orange ones are the variables in which it is outside the usual
  range. Hovering over the name of a variable shows a pop-up with what it measures. Below, **How
  to interpret this chart**.
- The **orthophoto** with the 10 m pixel of the point (yellow square).

## Reviewing: yes or no, and the type

With one or more points selected, the review appears next to the map of the point, in two
steps:

1. **Is it an alpine wet meadow?** **Yes**, **No** or **Not sure** (it stays as doubtful: it does
   not train). You can give **How sure are you?**: **High** (no doubt), **Medium** (some doubt)
   or **Low** (the most likely answer, but with quite a lot of doubt).
2. **Type**, only if yes (see below).

**Look at the pixel, not only the point.** Decide by what is inside the yellow square (the
10 m pixel the map learns from); the point detector also averages about 50 m around it. If the
pixel is almost all rock or water, mark it as heterogeneous or choose **Not sure**. The map of the
point shows the OpenStreetMap rivers and streams in blue and, below, how many metres away the
nearest one is (for "stream", 30 m or less).

**Save and next point** saves both at once and moves to the next one. **Undo** undoes the last
review and **Remove from the analysis** removes the points from the map, the table and the
downloads.

**Comment.** Below the type there is a **Comment (optional)** box to note anything about the point (what the orthophoto shows, why there is doubt). It is saved with the review and appears in the downloads: `notes` column of the GeoJSON and “Comment” in the Excel. With several points selected it applies to all of them; if left empty, each point keeps its own.

Verified points count to measure how well the model does. In Results, inside **Model used and
accuracy on your field points**, the **Accuracy by the certainty and profile of the reviewer**
section splits the hits: if the model fails mostly on low-certainty points, the error may be in
the label rather than in the model.

## The type

When you say **yes**, the type turns on, with what the app proposes already set. Each level has
its **?**, which explains how it is decided:

- **Topography**: stream, lake or slope, from the closeness to lakes and to the rivers and
  streams of OpenStreetMap.
- **Moisture**: **wet** if the mean NDMI of the point (the moisture of the vegetation) is
  above **0.100**; otherwise **dry**. It is a fixed value, set for Sierra Nevada.
- **Homogeneous or heterogeneous pixel** (pixel homogeneity): how much green there is in the 10 m pixel, from its early-summer NDVI. It is
  **homogeneous** from 75 %; otherwise **heterogeneous with water** if the pixel is or touches water, and
  **heterogeneous with rock** if not. It needs Earth Engine.

Keep it if it looks right on the orthophoto, correct it if not, or choose **I couldn't see
it** (that level does not count as reviewed). What you review is never overwritten, and it is
used in two places:

- **The type map** learns moisture only from the alpine wet meadows with reviewed moisture. It is
  trained when you make the map ([Create the map](Create-the-map)), not each time you save a
  review.
- **The homogeneity of the other points**: with 5 or more points reviewed as **homogeneous**, the app takes
  their greenness as "all green", so homogeneity is proposed with your own judgement.

### Outside Sierra Nevada

The type comes from rules designed in Sierra Nevada. In other mountains it is worth reviewing:

- **Moisture**: the 0.100 is fixed. In a wetter or drier area almost everything may come out
  wet, or dry. Review the moisture of a few points of both kinds: the type map learns it from
  what you review.
- **Topography**: the app's layers of lakes and of rivers and streams only cover Sierra
  Nevada. Elsewhere, a point is a lake one only if water is seen nearby, and the rivers are
  downloaded from OpenStreetMap during the analysis; if they cannot be downloaded, "stream"
  is decided by the slope alone.
- **Pixel homogeneity**: it looks at the green and the water of the pixel itself, so it works better
  elsewhere. With 5 or more points reviewed as **homogeneous**, it adjusts to your area.

## Adding points by clicking on the map

In Results → **Map**, tick **Add points by clicking on the map**, click where you know
whether there is an alpine wet meadow and answer **There is an alpine wet meadow here**, **There is none here** or
**Not sure** (with the certainty, if you want). The app reads only that point and says what
the model thought before knowing your answer. It is useful in a workshop with people who know
the ground.

## Training the model with your points

In the **1 · Analyse** panel, below the model, **Use your points to train the model?** has
three answers:

- **No, use the model as it is** (default): your points are only used to see how accurate it is.
- **Yes, add my points to the model's (fine-tune)**: the model learns again with its 769
  Sierra Nevada points and all your labelled points. It works even if you have few.
- **Yes, make a new model with only my points (from scratch)**: a new model that learns only
  from your points, with the variables of the chosen model (this is how you choose its type).
  It needs at least 15 alpine wet meadow and 15 without one; 100 or more is better.

With a "Yes" answer, the model is trained again right away, without analysing again, and every
time you verify or add a point; the **Model used** card in Results compares the accuracy on
your points. To use it another day: Results → **Downloads** → **Save trained model**. The saved model also keeps your points: if you choose it another day and
fine-tune it again, they are added to the new ones.

When you save a review, it only trains again if the **yes or no** changes. This model only
learns whether there is an alpine wet meadow; the type is proposed by the rules in
[The type](#the-type). If you only change the topography, the moisture or the homogeneity, it has
nothing new to learn.

**Next step:** [Create the map](Create-the-map).
