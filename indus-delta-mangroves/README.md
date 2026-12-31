# The Rings of a Forest

**Mangroves of the Indus delta, 1988 to 2026**

<p align="center"><a href="https://adnanabbasshah.netlify.app/films/indus-delta-mangroves-1988-2026-landsat/"><img src="preview.webp" width="400" alt="The Rings of a Forest, a short part of the film"></a></p>

[Watch the full film with sound](https://adnanabbasshah.netlify.app/films/indus-delta-mangroves-1988-2026-landsat/) · [Download a small copy](film.mp4) · 36 seconds · Python, Blender

## What it shows

The mangroves of the western Indus delta are growing back. I found about 235 km² in 1988 and about 714 km² in 2026.

Each colour is the season the trees were first seen. Dark green is the old forest, yellow is the newest. It reads a bit like the rings of a tree.

| | | |
|---|---|---|
| ![Still 1](still-1.jpg) | ![Still 2](still-2.jpg) | ![Still 3](still-3.jpg) |

## How it was made, step by step

1. Collect Landsat Collection 2 Level 2 scenes for each dry season, 25 October to 10 March, with less than 15% cloud. I used the open Microsoft Planetary Computer catalogue.
2. Take the median of the scenes, so each season gives one clean image.
3. Mark mangrove with a threshold on NDVI, a water index and shortwave infrared, and keep only places near tidal water.
4. Remove noise with a three-season filter, then find the season in which each patch of trees was first seen.
5. Render the delta in Blender. Colour is the first season, height is the number of seasons.
6. Add the chart and the words in Python.

## Data

- Landsat Collection 2, courtesy of the U.S. Geological Survey

## Keep in mind

- This is my own estimate for the western part of the delta, not an official area.
- The height shows age. It is not the real height of the trees.
- The 2026 season was not finished when I made the film.

The code and the data files are not public. For questions, [write to me through my portfolio](https://adnanabbasshah.netlify.app).

[Back to all visualizations](../README.md)
