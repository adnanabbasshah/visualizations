# A Sea in Sindh

**The 2022 flood seen by radar**

<p align="center"><a href="https://adnanabbasshah.netlify.app/films/sindh-flood-2022-radar-map/"><img src="preview.webp" width="400" alt="A Sea in Sindh, a short part of the film"></a></p>

[Watch the full film with sound](https://adnanabbasshah.netlify.app/films/sindh-flood-2022-radar-map/) · [Download a small copy](film.mp4) · 35 seconds · Python

## What it shows

In twelve days in August 2022, this part of Sindh turned into a sea. Radar found about 13,500 km² of flood water in one strip.

Cloud hid most of the flood from ordinary satellite photos, so I used radar, which works through cloud.

| | | |
|---|---|---|
| ![Still 1](still-1.jpg) | ![Still 2](still-2.jpg) | ![Still 3](still-3.jpg) |

## How it was made, step by step

1. Get Sentinel-1 RTC images (VV) of one orbit from the Microsoft Planetary Computer.
2. Make a dry reference from the median of three passes between April and June 2022.
3. Call a place flooded when its echo is below -13 dB and at least 2 dB weaker than the dry reference.
4. Remove groups smaller than 8 cells, and take out the river, Lake Manchar and the water of a normal year, 2021.
5. Check the map against clear Sentinel-2 photos taken one day apart.

### How good is the map

| Radar pass | Sentinel-2 photo | Shown as flooded and really water | Share of the water found | Kappa |
|---|---|---|---|---|
| 30 August 2022 | 31 August | 91% | 69% | 0.70 |
| 11 September 2022 | 10 September | 92% | 62% | 0.66 |

## Data

- Copernicus Sentinel-1 and Sentinel-2
- NASA MODIS, where Sentinel-2 had no photo
- Terrain Tiles on AWS

## Keep in mind

- The map misses about a third of the water, so the true flood was larger.
- Early in the season some of the water may be rice fields.
- The areas are for this radar strip, not for all of Sindh.

<sub>Contains modified Copernicus Sentinel data 2021, 2022 and 2023.</sub>

The code and the data files are not public. For questions, [write to me through my portfolio](https://adnanabbasshah.netlify.app).

[Back to all visualizations](../README.md)
