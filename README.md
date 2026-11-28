# 🏀 NBA Shot Chart Web App

An interactive **NBA shot-location visualization dashboard** built with **Python and Streamlit**. Explore where NBA teams and players attempted shots during the **2023–24 regular season** using a hexagonal shot-frequency map over an NBA basketball court.

## ✨ Features

- **Team selection:** Filter shot attempts by NBA team.
- **Player selection:** Narrow the visualization to a player on the selected team.
- **Interactive controls:** Streamlit dropdowns update the chart when selections change.
- **Shot-frequency visualization:** A Matplotlib `hexbin` plot highlights areas with more shot attempts.
- **NBA court layout:** `mplbasketball` draws the court beneath the chart.
- **Historical dataset:** Loads shot-location records from the included 2023–24 CSV file.

> **Note:** The color scale represents **shot frequency**, not shooting percentage or efficiency. The dashboard uses a local CSV rather than fetching live game data.

## 🛠️ Tech Stack

| Technology | Purpose |
| --- | --- |
| Python | Data processing and application logic |
| Streamlit | Web dashboard and selection controls |
| Pandas | Loading and filtering shot data |
| Matplotlib | Hexagonal shot-frequency plot and colorbar |
| mplbasketball | NBA court visualization |
| nba_api | NBA player metadata and shot-data extraction |

## 📁 Project Structure

```text
NBA_shot_chart_WebApp_With_streamlit/
├── nba_shot_chart.py             # Streamlit dashboard
├── nba_shot_data_extraction.py   # NBA API data collection script
├── all_shots_df_2023_24.csv      # Historical shot dataset
├── .gitignore
└── README.md
```

## 📊 How It Works

1. The app loads `all_shots_df_2023_24.csv` with Pandas.
2. Shot-location coordinates (`LOC_X`, `LOC_Y`) are transformed for the vertical court display.
3. Users select an NBA team and optionally a player.
4. The data is filtered to the selected team and player.
5. `mplbasketball` draws an NBA court and Matplotlib overlays a hexagonal frequency map.
6. Streamlit displays the resulting chart.

## 🔄 Data Extraction (Optional)

The included `nba_shot_data_extraction.py` script uses the [`nba_api`](https://github.com/swar/nba_api) `ShotChartDetail` endpoint to request **2023–24 regular-season field-goal attempts** for players returned by the active-player lookup. It combines the returned records and writes them to `all_shots_df_2023_24.csv`.

```bash
python nba_shot_data_extraction.py
```

**Important:** Running this script overwrites the CSV. It may take time and can encounter NBA API rate limits or unavailable responses. Because the player lookup uses currently active players, rerunning it later may not reproduce the original season's full player population. The included CSV is sufficient to run the dashboard without extraction.

## 💡 Potential Improvements

- Add a made-vs-missed shot toggle and shooting-percentage metrics.
- Support multiple seasons and season comparisons.
- Add shot-zone summaries and player comparison views.
- Cache dataset loading for improved performance.
- Add a deployed Streamlit Community Cloud demo and screenshots.
- Pin dependency versions in a `requirements.txt` file.

## 👤 Author

**JWulfran** — [GitHub](https://github.com/JWulfran)

[![Built with Coast2Coast14](https://img.shields.io/badge/Built_with_Coast2Coast14-1B30D1?style=for-the-badge)](https://github.com/Coast2Coast14/NBA-Shot-Chart)

## 📚 References

- [Streamlit documentation](https://docs.streamlit.io/)
- [nba_api repository](https://github.com/swar/nba_api)
- [Matplotlib documentation](https://matplotlib.org/stable/)
- [mplbasketball on PyPI](https://pypi.org/project/mplbasketball/)

---

*This is an independent data-visualization project and is not affiliated with or endorsed by the NBA.*
