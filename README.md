# Near-Earth Asteroid Mapper

An interactive full-stack data visualization web application for exploring NASA Near-Earth Object (NEO) orbital data, size distributions, and potential Earth-crossing hazards.

Built with **Python**, **Flask**, **PostgreSQL (`psycopg`)**, and **D3.js v7**.

---

## Preview

![Interactive Orbital Map Demo](docs/images/map-demo.gif)

| Orbital Map & Linked Filters | Threat Matrix (1.0 AU Cluster) |
| --- | --- |
| ![Orbital Map](docs/images/orbital-map.png) | ![Threat Matrix](docs/images/threat-matrix.png) |

---

## Key Features

* **Interactive Orbital Map (D3.js v7):** Plots asteroids around the Sun and Earth's `1.0 AU` orbit using `semi_major_axis` and `mean_anomaly`, with scroll-to-zoom, click-and-drag pan, and hover tooltips.
* **Linked Multi-Chart Filtering:** Adjusting the **Minimum Diameter** slider (`0–10 km`) or toggling **Show Hazardous Only** updates all three visualizations simultaneously:
  1. **Orbital Map** (polar projection around Sun & Earth)
  2. **Does Mass = Hazardous?** scatter plot (highlighting how hazardous NEOs cluster near Earth's `1.0 AU` orbital distance)
  3. **Velocity vs. Size** scatter plot (comparing relative velocity in `km/s` against diameter in `km`)
* **Parameterized PostgreSQL Queries:** Uses `psycopg` parameterized queries (`WHERE "Est Dia in KM(max)" > %s`) with `UNION ALL` to fetch hazardous and non-hazardous NEOs securely without SQL injection risk.
* **Offline Demo Mode (Mock Data):** Includes a deterministic synthetic dataset generator (`mock_data.py`) matching the `/api/asteroids` JSON schema so anyone can run and explore the app locally without needing access to the original university database server.
* **Project Report View (`/about`):** Dedicated data-story page explaining the orbital mechanics and visual findings.

---

## Tech Stack

* **Backend:** Python 3, Flask 3.0, `psycopg` 3
* **Database:** PostgreSQL (`asteroids_hazardous.nasa` schema)
* **Frontend:** D3.js v7, HTML5, CSS3, Vanilla JavaScript

---

## Quick Start

### Option A: Run Locally With Mock Data (Recommended for Demo)

If `DB_USR` and `PW` are not set, the app automatically runs in offline demo mode using synthetic Near-Earth Object data (`mock_data.py`).

1. Clone the repository and move into the project directory:
   ```bash
   git clone https://github.com/<your-username>/asteroid-mapper.git
   cd asteroid-mapper
   ```
2. Create a virtual environment and install dependencies:
   ```powershell
   # Windows PowerShell (calls venv Python directly—no script policy changes needed)
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```
   ```bash
   # macOS / Linux
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Start the app:
   ```powershell
   # Windows PowerShell
   $env:USE_MOCK_DATA="true"
   .\.venv\Scripts\python.exe app.py
   ```
   ```bash
   # macOS / Linux
   USE_MOCK_DATA=true python app.py
   ```
4. Open **`http://127.0.0.1:5000`** in your browser.

---

### Option B: Run With a Local PostgreSQL Database

1. Copy `.env.example` to `.env` (or export the environment variables) and set `USE_MOCK_DATA=false`, `DB_HOST=localhost`, `DB_PORT=5432`, `DB_NAME=space`, `DB_USR`, and `PW`.
2. Create the schema and seed sample data:
   ```bash
   python db/seed_mock.py
   ```
3. Start Flask:
   ```bash
   python app.py
   ```

---

## API Reference

| Endpoint | Method | Description |
| --- | --- | --- |
| `/` | `GET` | Main interactive orbital map and linked D3.js charts |
| `/about` | `GET` | Project report and data storytelling page |
| `/api/asteroids` | `GET` | Returns JSON array of asteroid records (`name`, `size_km`, `semi_major_axis`, `mean_anomaly`, `relative_velocity`, `hazardous`) |

---

## Project Structure

```text
.
├── app.py                  # Flask server, PostgreSQL query, and mock-data toggle
├── mock_data.py            # Deterministic synthetic NEO generator for offline demos
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
├── .gitignore              # Git ignore rules
├── db/
│   ├── schema.sql          # PostgreSQL table schema (asteroids_hazardous.nasa)
│   └── seed_mock.py        # Helper script to populate a local PostgreSQL DB
├── docs/
│   └── images/             # Demo GIF and UI screenshots for README
└── templates/
    ├── index.html          # D3.js orbital map, scatter plots, and linked filters
    └── about.html          # Data story & project report page
```
