# Toledo air quality workshop

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/alqamahsayeed12/AQ_Toledo_Ohio/blob/main/Incident_Data_Acquisition_2hr.ipynb) [![View presentation](.github/badges/view-presentation.svg)](https://alqamahsayeed12.github.io/AQ_Toledo_Ohio/)

**Run in your browser:** Select **Open in Colab**, sign in to Google if prompted, then select **Run all**. The notebook downloads its workshop data automatically. No local Python installation or GitHub account is needed.

Explore an October chemical release in Toledo and a July wildfire-smoke episode over the Great Lakes in one Jupyter notebook. Allow **115 minutes** for the guided exercises, after setup. The notebook compares preliminary EPA AirNow station readings with NASA and NOAA satellite observations, a GOES-based surface PM₂.₅ estimate, and NOAA smoke forecasts. The figures use Toledo time (EDT for these cases); some slide controls, forecast cycle labels and source tables also show UTC.

## Presentation: Reading the Air Over Toledo

[Download the corrected presentation for offline use (ZIP)](https://github.com/alqamahsayeed12/AQ_Toledo_Ohio/releases/download/presentation-v3/Reading_the_Air_Over_Toledo.zip)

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

To execute on **GitHub’s own runner**, maintainers (or participants in their own fork with Actions enabled) can open [Run workshop notebook](https://github.com/alqamahsayeed12/AQ_Toledo_Ohio/actions/workflows/run-notebook.yml), select **Run workflow**, and choose `auto` or `offline`. After it finishes, open the run and download **toledo-workshop-results** under **Artifacts** while signed in. Extract it and open `Workshop_Executed.html` to read the output, or `Workshop_Executed.ipynb` to inspect the cells. The artifact is kept for 30 days.

| To do this | Choose this setting in Step 1 |
| --- | --- |
| Practice downloading the July AirNow, GOES and HRRR data | Leave `WORKSHOP_DATA_MODE = "auto"`. The notebook tries each archive and identifies any fallback to the bundled data. |
| Search NASA’s catalog live rather than replay the saved October searches | Set the separate October `LIVE=True` switch and run the setup and search cells. No login is required to search. In offline mode, a different collection version, area or date will not return the saved October result. |
| Run entirely offline after installation | Change it to `WORKSHOP_DATA_MODE = "offline"`. Leave the October `LIVE` and authentication switches set to `False`. |

**No API keys are needed for either path.** The optional authenticated NASA granule download and original NOAA GRIB extension have extra requirements: install `earthaccess` for Earthdata or `cfgrib` and `eccodes` for GRIB in the same environment if doing those extensions. Leave them off for the timed session.

The notebook saves figures, tables and a source manifest in `workshop_outputs/`, plus `incident_workshop_results.zip` beside the notebook. For the July case, `workshop_outputs/july_download_audit.json` records which providers supplied originals and which used bundled subsets.

## What the two cases show

- **October 20 chemical release:** a tank at MC Tank Terminal released glycidyl methacrylate (GMA). Erie’s hourly plot spans October 19 at 9 a.m. through the hour ending October 21 at 9 p.m. EDT. The monitor is about 8 km south-southwest of the facility address. It measured a particle peak, not GMA vapor. The exercise also examines airport winds, GOES thermal imagery, VIIRS night lights and next-day TEMPO. In the slides, surface ozone is a UAH research-model estimate, not an independent TEMPO retrieval.
- **July 16–18, 2026:** compare GOES aerosol optical depth, a retrospective run of the GOES-DNN surface PM₂.₅ model, and one fresh 24-hour HRRR smoke forecast per day with Erie PM₂.₅. Keep station quality flags and missing satellite retrievals visible. A column aerosol measurement, smoke-only forecast and point observation of total PM₂.₅ are different quantities.

The `assets/` folder includes offline geography, source catalogs, teaching subsets and selected model outputs. Source URLs and attribution are retained in the notebook and in `assets/july_sources.json` and `assets/atlas_sources.json`. The workshop does not include model weights, credentials, or access to restricted operational services. It is an educational analysis, not exposure or emergency-response guidance.

**How to read the July comparisons:** GOES labels are nominal product hours. Monitor symbols represent the hour **ending** at that label. A filled circle is a good preliminary reading, a triangle is suspect, and an open marker on the regional maps means unavailable or incomplete. Three-hour monitor means require three usable hours; HRRR shows the mean of three instantaneous forecasts. You can check the figures against the [hourly records with flags and original EPA links](assets/atlas_airnow_intervals.csv) and [three-hour station means](assets/atlas_airnow_three_hour.csv). Of 72 local hourly labels at Erie, only 19 had paired GOES-DNN estimates and monitor readings, including 4 with good flags. This case illustrates differences between the regional aerosol pattern and surface concentrations; it is not a model validation.
