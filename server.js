const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = 3001;
const indexPath = path.join(__dirname, 'index.html');

const server = http.createServer((req, res) => {
  if (req.url === '/telemetry') {
    res.writeHead(200, {
      'Content-Type': 'application/json',
      'Access-Control-Allow-Origin': '*'
    });
    const now = Date.now();
    const flights = Array.from({ length: 20 }, (_, i) => ({
      id: `fl-${i}`,
      label: `FLT ${100 + i}`,
      lat: Math.sin(now / 8000 + i) * 55,
      lon: (((now / 400 + i * 18) % 360) + 540) % 360 - 180,
      alt: 0.04
    }));
    res.end(JSON.stringify({ updatedAt: now, flights }));
    return;
  }

  res.writeHead(200, { 'Content-Type': 'text/html' });
  fs.createReadStream(indexPath).pipe(res);
});

server.listen(PORT, () => {
  console.log(`Server running at http://localhost:${PORT}`);
});