# Burning Season

**Lahore's smog from space**

<p align="center"><a href="https://adnanabbasshah.netlify.app/films/lahore-smog-2026-satellite/"><img src="preview.webp" width="400" alt="Burning Season, a short part of the film"></a></p>

[Watch the full film with sound](https://adnanabbasshah.netlify.app/films/lahore-smog-2026-satellite/) · [Download a small copy](film.mp4) · 34 seconds · Python

## What it shows

28 days, 28 satellite photos. Orange dots are fires found that day on both sides of the border. White lines are the wind.

On 2 November 2026 Lahore's sensors averaged 275 µg/m³ of PM2.5. The WHO daily guideline is 15.

| | | |
|---|---|---|
| ![Still 1](still-1.jpg) | ![Still 2](still-2.jpg) | ![Still 3](still-3.jpg) |

## How it was made, step by step

1. Take one VIIRS photo and the VIIRS fire detections for each day from NASA Worldview.
2. Draw the wind from ERA5, smoothed over a day.
3. Take the hourly median of the ground sensors, then average it over the day.
4. Play the days in order, with the sensor value next to the map.

## Data

- NASA VIIRS (NOAA-20), Worldview Snapshots
- ERA5 through Open-Meteo
- OpenAQ and AirGradient

## Keep in mind

- The film cannot say how much each source adds. Cars, factories and brick kilns matter too.
- Low-cost sensors often read too high in heavy smog.

The code and the data files are not public. For questions, [write to me through my portfolio](https://adnanabbasshah.netlify.app).

[Back to all visualizations](../README.md)
