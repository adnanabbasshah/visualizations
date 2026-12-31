# The Bowl

**How winter air is trapped below the Alps**

[![The Bowl](cover.jpg)](https://adnanabbasshah.netlify.app/films/po-valley-air-pollution-december-2026/)

[Watch the film](https://adnanabbasshah.netlify.app/films/po-valley-air-pollution-december-2026/) · 17 seconds · Python

## What it shows

Five days of air in the Po Valley, hour by hour, 14 to 18 December 2026. In Milan PM2.5 went from 139 to 13 µg/m³ in 31 hours, once the weather broke.

The valley has mountains on three sides. On still winter days dirty air stays there and builds up until the weather changes.

| | | |
|---|---|---|
| ![Still 1](still-1.jpg) | ![Still 2](still-2.jpg) | ![Still 3](still-3.jpg) |

## How to make it

1. Get hourly PM2.5 from the CAMS European model.
2. Build the terrain from open height tiles and colour the ground with a VIIRS image.
3. Fill the valley with haze. Its place and strength come from the model.
4. Add the values for Milan, Turin, Verona and Bologna.

## Data

- CAMS European air quality model through Open-Meteo
- NASA VIIRS, Worldview Snapshots
- Terrain Tiles on AWS

## Keep in mind

- The numbers come from a model, not from street sensors.
- Heights are stretched 3.4 times and the thickness of the haze is drawn for effect.

[Back to all visualizations](../README.md)
