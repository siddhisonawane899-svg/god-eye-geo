import http.server
import json
import math
import time
import urllib.request

PORT = 3001
OPENSKY_URL = "https://opensky-network.org/api/states/all"
CACHE_SECONDS = 15

last_fetch = 0
cached_flights = []

def get_fallback_flights():
    now = time.time() * 1000
    return [
        {
            "id": f"sim-{i}",
            "label": f"FLT {100 + i}",
            "lat": math.sin(now / 8000 + i) * 55,
            "lon": (((now / 400 + i * 18) % 360) + 540) % 360 - 180,
            "alt": 0.04,
            "source": "simulated",
        }
        for i in range(40)
    ]

def get_flights():
    global last_fetch, cached_flights
    now = time.time()
    if cached_flights and (now - last_fetch < CACHE_SECONDS):
        return cached_flights

    try:
        req = urllib.request.Request(OPENSKY_URL, headers={"User-Agent": "GodEyeGeo/1.0"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            states = data.get("states") or []
            flights = []
            for s in states:
                lon, lat = s[5], s[6]
                if lon is None or lat is None:
                    continue
                callsign = (s[1] or s[0] or "FLT").strip()
                baro_alt = s[7] or 8000
                flights.append({
                    "id": s[0],
                    "label": callsign,
                    "lat": lat,
                    "lon": lon,
                    "alt": max(0.02, min(0.09, baro_alt / 200000)),
                    "source": "opensky",
                })
                if len(flights) >= 120:
                    break
            if flights:
                cached_flights = flights
                last_fetch = now
                return cached_flights
    except Exception:
        pass

    return get_fallback_flights()

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/telemetry":
            flights = get_flights()
            source = flights[0]["source"] if flights else "simulated"
            body = json.dumps({
                "updatedAt": time.time() * 1000,
                "source": source,
                "flights": flights,
            }).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

print(f"Server running at http://localhost:{PORT}")
http.server.HTTPServer(("", PORT), Handler).serve_forever()