# Where the water stayed: Pakistan, 2022

![Map of people living where flood water stood in Pakistan in 2022](map.png)

**21.8 million people lived where flood water stood between 25 and 31 August 2022.** Each column covers 4 by 4 km. Its height is the number of people who lived there, and its colour is how long the water stayed: gold where it was gone by September, deep blue where it was still seen in November.

Cartography: Adnan Abbas Shah

## What it shows

- 77% of these people lived in Sindh.
- About 69,000 square kilometres were under water in that week.
- 5.7 million people lived where water was still seen between 14 and 20 November, eleven weeks later.
- The tallest column is at Shahdadkot, with about 134,800 people.

## Data

| File in `data` | What it is | Source |
|---|---|---|
| `gr.npz`, `fr.npz` | Flood water in each period, July to November 2022, on a 1 km grid | [UNOSAT](https://unosat.org), from VIIRS satellite images |
| `pop22.tif` | People per square kilometre, 2022 | [WorldPop R2025A](https://www.worldpop.org) |
| `rivers.json` | The Indus | [Natural Earth](https://www.naturalearthdata.com) |
| `m.npz` | The result: people, flood share, last week with water, land height | Calculated here, with [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) for height |

Province boundaries are from [OCHA](https://data.humdata.org/dataset/cod-ab-pak). The data belongs to these providers. Please check their terms before you reuse it.

## How it was made

1. Put the weekly flood maps and the population on one 1 km grid.
2. Take the water of 25 to 31 August and count the people who lived under it.
3. Follow each flooded place through the later maps and note the last one where water was still seen.
4. Add the people up in squares of 4 by 4 km and draw each square as a column, with sunlight, shadows and the real shape of the land.

## Run it

```
pip install numpy opencv-python numba pillow rasterio
cd data
python ../code/4_render.py 2 render.png 7 .7 .0031 .555 905,850
python ../code/4_render.py 2 mask.png 1 .7 .0031 .555 905,850 mask
python ../code/5_shadow.py render.png mask.png render_shadow.png
python ../code/6_labels.py render_shadow.png map.png
```

The results of steps 1 to 3 are already in `data`. To repeat them, download the VIIRS shapefiles of the 2022 Pakistan flood from UNOSAT into `data/unosat` and the boundaries from OCHA into `data`. The labels use the Palatino Linotype font from Windows.

## Check

My flooded area for 25 to 31 August is 69,010 square kilometres. UNOSAT's own table says 68,964.

## Limits

- This is where people lived, not a count of people affected. Official counts use a different definition and are higher.
- The satellite sees water in pixels of about 375 m. It can miss water under cloud, trees or dense crops, and narrow flooded streets.
- No data is shown for Jammu and Kashmir, which is marked as disputed territory.
