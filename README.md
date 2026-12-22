<p align="center">
  <img src="GOD-EYE%203D%20Geospatial%20Telemetry.png" width="100%">
</p>

<p align="center">
  <a href="https://god-eye-geo.onrender.com">
    <img src="https://img.shields.io/badge/🚀_LIVE_DEMO-Launch_Project-00C853?style=for-the-badge" />
  </a>
</p>




 
 # 🌍 GOD-EYE 3D | Geospatial Telemetry


### An Interactive 3D Dashboard for Aviation, Maritime & Orbital Visualization

<p align="center">
  <b>Real-Time Flight Data · 3D Globe · Interactive Telemetry · Python Backend</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-Backend-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/JavaScript-Frontend-yellow?style=for-the-badge&logo=javascript" />
  <img src="https://img.shields.io/badge/Three.js-WebGL-black?style=for-the-badge&logo=threedotjs" />
  <img src="https://img.shields.io/badge/HTML5-Structure-orange?style=for-the-badge&logo=html5" />
  <img src="https://img.shields.io/badge/CSS3-Interface-blue?style=for-the-badge&logo=css3" />
</p>

---

## 🚀 Overview

**GOD-EYE 3D** is an interactive geospatial telemetry dashboard that visualizes aviation, maritime, and orbital activity through an immersive 3D globe interface.

Built with a lightweight Python backend and a JavaScript-powered visualization layer, the system combines external flight data, orbital information, and simulated telemetry into a unified interactive monitoring experience.

The project explores 3D geospatial visualization, API integration, data simulation, interactive dashboards, and full-stack development.

## ✨ Key Features

### 🌐 Interactive 3D Globe
- 3D Earth visualization powered by `globe.gl`
- Animated arc trails and atmospheric glow
- Aviation, maritime, and orbital entity visualization
- Distinct visual markers for different entity types

### ✈️ Aviation Telemetry
- Flight state retrieval using the OpenSky Network API
- Flight visualization with animated trails
- 15-second backend data caching
- Simulated fallback data when external data is unavailable or rate-limited

### 🛰️ Orbital Visualization
- Satellite station data integration using CelesTrak
- Orbital entity visualization
- Simulated fallback for demonstration purposes

### 🚢 Maritime Monitoring
- Ship entity visualization on the 3D globe
- Simulated maritime telemetry for demonstration

### 🎮 Interactive Command HUD
- Entity layer toggles
- Live entity counters
- Search and zoom functionality
- Pause and resume visualization
- Auto-spin and reset controls

### 🔍 Entity Inspector
- Interactive marker selection
- Entity information inspection
- Data source and coordinate details
- Zoom-to-entity functionality

### 🎙️ Voice Interface
- Browser-based speech recognition
- Voice-assisted dashboard navigation
- Speech synthesis for spoken confirmations

## 🛠️ Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| 3D Visualization | globe.gl, WebGL |
| Backend | Python 3 |
| HTTP Server | Python standard library |
| External Data | OpenSky Network API, CelesTrak |
| Browser Features | Web Speech API |

## 🏗️ Architecture

```text
        External Data Sources
        ┌───────────────────┐
        │ OpenSky Network  │
        │    CelesTrak     │
        └─────────┬─────────┘
                  │
                  ▼
        ┌───────────────────┐
        │   Python Backend  │
        │ Data Fetching     │
        │ Cache & Fallback  │
        │ Telemetry API     │
        └─────────┬─────────┘
                  │
                  ▼
        ┌───────────────────┐
        │ JavaScript Client │
        │ HTML / CSS / JS   │
        │ Telemetry HUD     │
        └─────────┬─────────┘
                  │
                  ▼
        ┌───────────────────┐
        │   3D Globe UI     │
        │ Flights / Ships   │
        │ Orbital Entities  │
        └───────────────────┘
```

## 💻 Run Locally

### Prerequisites
- Python 3
- A modern web browser
- Internet connection for external telemetry sources

### Installation

Clone the repository:

```bash
git clone https://github.com/siddhisonawane899-svg/god-eye-geo.git
```

Navigate into the project directory:

```bash
cd god-eye-geo
```

Start the backend:

```bash
python server.py
```

Open the application in your browser:

```text
http://localhost:3001
```

## 🎯 Project Goals

- Explore interactive 3D geospatial visualization
- Integrate external telemetry APIs
- Develop a full-stack dashboard
- Implement data caching and fallback simulation
- Build interactive user controls and voice navigation

## 👩‍💻 Developer

**Siddhi Sonawane**

Self-driven software development learner focused on programming, software engineering, and building practical technology projects.

---

<p align="center">
  <b>GOD-EYE 3D — Visualizing the World Through Data 🌍</b>
</p>

