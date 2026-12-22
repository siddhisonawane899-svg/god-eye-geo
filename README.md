# God-Eye 3D Geospatial Telemetry

An interactive, full-stack 3D geospatial telemetry dashboard built with `globe.gl`, vanilla HTML/CSS/JavaScript, and a lightweight Python (`http.server`) backend.

## Features
- **3D Globe & Animated Arc Trails:** Renders aviation (amber), maritime (cyan), and orbital station (pink) entities with atmospheric glow and animated arcs.
- **Hybrid Telemetry Backend (`server.py`):** Exposes `/telemetry` on port `3001`, fetching live flight states from the **OpenSky Network API** with a 15-second cache and automatic simulated fallback if rate-limited or offline.
- **Live Orbital Data:** Pulls satellite station elements directly from **CelesTrak** with a simulated fallback. Ship positions are currently simulated for demonstration.
- **Glassmorphism Command HUD:** Includes layer toggles, live entity counters, search-and-zoom by callsign or station name, **Pause/Resume**, **Auto-Spin**, and **Reset** controls.
- **Entity Inspector:** Click any marker to inspect its domain, data source, coordinates, and altitude factor, with a one-click **Zoom Here** action.
- **Voice Controls:** Uses the browser Web Speech API (`SpeechRecognition` and `speechSynthesis`) for hands-free navigation and spoken confirmations.

## Voice Commands
- `"Zoom to India"` / `"Europe"` / `"Reset"`
- `"Flights only"` / `"Ships only"`
- `"Hide satellites"` / `"Show satellites"`
- `"Pause"` / `"Resume"`

## Tech Stack
- **Frontend:** HTML5, CSS3, JavaScript, `globe.gl` (Three.js), Web Speech API
- **Backend:** Python 3 (standard library only — `http.server`, `urllib.request`, `json`, `math`, `time`)

## Run Locally
```bash
python server.py
'''
