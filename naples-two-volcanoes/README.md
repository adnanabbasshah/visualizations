# Napoli: A City Between Two Volcanoes

**A flight from Capri to Vesuvius and Campi Flegrei**

<p align="center"><a href="https://adnanabbasshah.netlify.app/films/naples-vesuvius-campi-flegrei-map/"><img src="preview.webp" width="400" alt="Napoli: A City Between Two Volcanoes, a short part of the film"></a></p>

[Watch the full film with sound](https://adnanabbasshah.netlify.app/films/naples-vesuvius-campi-flegrei-map/) · [Download a small copy](film.mp4) · 52 seconds · Python, Blender

## What it shows

Naples has a volcano on each side. About 1.4 million people live within 10 km of one or the other.

Vesuvius last erupted in 1944. Campi Flegrei, west of the city, is a wide field of craters, part of it under the sea. The ground at Pozzuoli has risen by about 1.7 metres since 2005, according to INGV.

| | | |
|---|---|---|
| ![Still 1](still-1.jpg) | ![Still 2](still-2.jpg) | ![Still 3](still-3.jpg) |

## How it was made, step by step

1. Take the Copernicus height model for the land and EMODnet depths for the sea.
2. Lay a cloud-free Sentinel-2 image from 15 July 2026 over the terrain.
3. Add up the WorldPop 2026 cells within 10 km of the Vesuvius crater and of the Solfatara crater.
4. Fly a camera over the scene in Blender and save one picture for each frame. A free Google Colab GPU is enough.
5. Add the words with Python and join the frames with ffmpeg.

## Data

- Copernicus Sentinel-2 and Copernicus DEM
- EMODnet bathymetry
- WorldPop 2026
- INGV Osservatorio Vesuviano, bulletin for November 2026

## Keep in mind

- Heights are drawn 1.9 times taller than real.
- Sea colour follows measured depth. It is not what the satellite saw.
- WorldPop is a modelled estimate, not a census count.
- This is not a hazard map or a forecast.

<sub>Contains modified Copernicus Sentinel data 2026. Produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.</sub>

The code and the data files are not public. For questions, [write to me through my portfolio](https://adnanabbasshah.netlify.app).

[Back to all visualizations](../README.md)
