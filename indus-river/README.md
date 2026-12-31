# Indus: One River, From Mountains to Sea

**Hunza, Sindh and the delta**

<p align="center"><a href="https://adnanabbasshah.netlify.app/films/indus-river-hunza-to-delta-satellite/"><img src="preview.webp" width="400" alt="Indus: One River, From Mountains to Sea, a short part of the film"></a></p>

[Watch the full film with sound](https://adnanabbasshah.netlify.app/films/indus-river-hunza-to-delta-satellite/) · [Download a small copy](film.mp4) · 47 seconds · Python

## What it shows

Three places along the Indus, all seen by satellite: a glacier in Hunza, the 2022 flood in Sindh, and the mangroves of the delta.

The Shispare glacier pushed about 1.5 km down its valley by July 2019, and its ice held back a lake. In 2022 radar followed the flood water around Lake Manchar from June to October. In the delta, the mangroves are growing back.

| | | |
|---|---|---|
| ![Still 1](still-1.jpg) | ![Still 2](still-2.jpg) | ![Still 3](still-3.jpg) |

## How it was made, step by step

1. Hunza: take Sentinel-2 images of the glacier for 2018 and 2019, trace the ice edge from the image of each date, and lay them over the Copernicus height model.
2. Sindh: map the flood water from Sentinel-1 radar, one image every 12 days from June to October 2022.
3. Delta: compare Landsat images of about 1990, 2000, 2010 and 2023 and mark the mangroves with a vegetation threshold inside the tidal zone.
4. Fill in the movement between two dates so the film runs smoothly.
5. Join the three chapters and add the words.

## Data

- Copernicus Sentinel-1 and Sentinel-2
- Copernicus DEM GLO-30
- Landsat Collection 2, U.S. Geological Survey
- Glacier facts: [Lovell and Muhammad 2024](https://doi.org/10.1017/jog.2024.80)

## Keep in mind

- The glacier is tinted blue and the mangroves green so they are easy to find.
- The movement between two dates is filled in, not measured.
- The mangrove map shows the pattern of change, not an official area.

<sub>Contains modified Copernicus Sentinel data 2018, 2019 and 2022. Produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.</sub>

The code and the data files are not public. For questions, [write to me through my portfolio](https://adnanabbasshah.netlify.app).

[Back to all visualizations](../README.md)
