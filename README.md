# Toledo air quality workshop

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/alqamahsayeed12/AQ_Toledo_Ohio/blob/main/Incident_Data_Acquisition_2hr.ipynb) [![View presentation](.github/badges/view-presentation.svg)](https://alqamahsayeed12.github.io/AQ_Toledo_Ohio/)

**Run in your browser:** Select **Open in Colab**, sign in to Google if prompted, then select **Run all**. The notebook downloads its workshop data automatically. No local Python installation or GitHub account is needed.

Explore an October chemical release in Toledo and a July wildfire-smoke episode over the Great Lakes in one Jupyter notebook. The guided exercises take **115 minutes**. The notebook compares preliminary EPA AirNow station readings with NASA and NOAA satellite observations, a GOES-based surface PM₂.₅ estimate, and NOAA smoke forecasts. All plotted times are local to Toledo.

## Presentation: Reading the Air Over Toledo

[Download for offline use (ZIP, 38 MB)](https://github.com/alqamahsayeed12/AQ_Toledo_Ohio/releases/download/presentation-v2/Reading_the_Air_Over_Toledo.zip)

Open the 15-minute presentation in your browser to explore both Toledo cases, the satellite animations, and the 3-D smoke plume. No sign-in is needed. For offline viewing, extract the ZIP and open `Reading_the_Air_Over_Toledo.html`.

## Before the workshop: download and set up

1. **[Download the entire workshop ZIP](https://github.com/alqamahsayeed12/AQ_Toledo_Ohio/archive/refs/heads/main.zip)** (about 83 MB) and extract it. Do not download just the notebook: it needs the adjacent `assets` folder. No GitHub account or Git software is required.
2. Install **Python 3.11** if needed. Open Terminal (macOS/Linux) or Command Prompt (Windows) **in the extracted folder that contains `requirements.txt`**. Account setup and software installation are outside the 115-minute session.
3. Run the commands for your machine below. The first installation needs internet. Keep the Jupyter window and its terminal open while you work.

**macOS or Linux**

```sh
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyterlab
```

**Windows (Command Prompt or PowerShell)**

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab
```

## During the workshop

In the JupyterLab browser window, open **[Incident_Data_Acquisition_2hr.ipynb](Incident_Data_Acquisition_2hr.ipynb)**. Use the Python 3 kernel and run each cell in order with **Shift+Enter**. To run the complete exercise at once, choose **Run → Run All Cells**. The preview on github.com is for reading only.

| To do this | Choose this setting in Step 1 |
| --- | --- |
| Practice downloading the July AirNow, GOES and HRRR data | Leave `WORKSHOP_DATA_MODE = "auto"`. The notebook tries each archive and identifies any fallback to the bundled data. |
| Run entirely offline after installation | Change it to `WORKSHOP_DATA_MODE = "offline"`. Leave the October `LIVE` and authentication switches set to `False`. |

**No API keys are needed for either path.** The optional authenticated NASA granule download and original NOAA GRIB extension have extra requirements: install `earthaccess` for Earthdata or `cfgrib` and `eccodes` for GRIB in the same environment if doing those extensions. Leave them off for the timed session.

The notebook saves figures, tables and a source manifest in `workshop_outputs/`, plus `incident_workshop_results.zip` beside the notebook. For the July case, `workshop_outputs/july_download_audit.json` records which providers supplied originals and which used bundled subsets.

## What the two cases show

- **October 20–22, 2026:** a tank at MC Tank Terminal released glycidyl methacrylate (GMA) on October 20. Compare hourly PM₂.₅ at Erie with NOAA’s forecast for the same averaging interval. Erie is about 8 km south-southwest of the facility address. Its particle monitor does not measure GMA vapor. The exercise also examines airport winds, GOES thermal imagery, VIIRS night lights and next-day TEMPO observations.
- **July 16–18, 2026:** compare GOES aerosol optical depth, a retrospective run of the GOES-DNN surface PM₂.₅ model, and one fresh 24-hour HRRR smoke forecast per day with Erie PM₂.₅. Keep station quality flags and missing satellite retrievals visible. A column aerosol measurement, smoke-only forecast and point observation of total PM₂.₅ are different quantities.

The `assets/` folder includes offline geography, source catalogs, teaching subsets and selected model outputs. Source URLs and attribution are retained in the notebook and in `assets/july_sources.json` and `assets/atlas_sources.json`. The workshop does not include model weights, credentials, or access to restricted operational services. It is an educational analysis, not exposure or emergency-response guidance.
