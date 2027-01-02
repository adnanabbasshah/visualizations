# Where floods could reach people in Italy

![Map of people living in flood zones in Italy](map.png)

**6.8 million people, 11.5% of Italy's population, live where a flood could reach them.** Each column is one square kilometre. The taller and darker it is, the more people live there inside an official flood zone.

Cartography: Adnan Abbas Shah

## What it shows

- The flood zone is the official medium hazard one (P2), a flood expected about once in 100 to 200 years. It does not mean a flood is coming.
- About 40% of the people at risk live in one region, Emilia-Romagna, where 62% of residents are inside a mapped zone.
- The tallest column is in Genoa, with about 10,150 people.

## Data

| File in `data` | What it is | Source |
|---|---|---|
| `pop.tif` | People per square kilometre, 2026 | [WorldPop R2025A](https://www.worldpop.org) |
| `F50.npy` | Share of each square kilometre inside the P2 flood zone | [ISPRA IdroGEO](https://idrogeo.isprambiente.it) |
| `bulk.json`, `pir_comuni.json`, `com_risk.json` | Official people at risk in each municipality, 2021 population | [ISPRA IdroGEO](https://idrogeo.isprambiente.it) |
| `dem.npy` | Height of the land | [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) |
| `grid.npz`, `reg.npy` | Population, municipality and region on a 1 km grid | WorldPop, ISTAT boundaries from [openpolis](https://github.com/openpolis/geojson-italy) |
| `risk.npz` | The result: people at risk in each square kilometre | Calculated here |

The data belongs to these providers. Please check their terms before you reuse it.

## How it was made

1. Put population and municipality boundaries on one 1 km grid.
2. Measure how much of each square kilometre is inside the flood zone.
3. Take the official number of people at risk for each municipality.
4. Share that number between the squares of the municipality, using where people live and how much of the square is in the zone.
5. Draw every square as a column, with sunlight and shadows.

## Run it

```
pip install numpy scipy opencv-python numba pillow rasterio
cd data
python ../code/1_population_grid.py
python ../code/2_flood_zone.py
python ../code/3_people_at_risk.py
python ../code/4_elevation.py
python ../code/5_people_per_km2.py
python ../code/6_render.py 2 render.png 10
python ../code/7_soften_sea.py
python ../code/8_labels.py render_soft.png map.png
```

The results of steps 1 to 5 are already in `data`, so you can start at step 6. The labels use the Palatino Linotype font from Windows.

## Limits

- Town totals are official. Where people sit inside each town is an estimate.
- Each basin authority maps its own zones, so regions are not fully comparable.
- 589 people in seven very small municipalities could not be placed on the grid.
