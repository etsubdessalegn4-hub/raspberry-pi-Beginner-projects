import random
import sqlite3
from datetime import datetime
from pathlib import Path
from flask import Flask, g, jsonify, render_template_string

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "readings.db"

app = Flask(__name__)

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="refresh" content="10">
  <title>Pi Monitoring Dashboard</title>
  <style>
    body { font: 16px system-ui, sans-serif; max-width: 900px; margin: 2rem auto; padding: 0 1rem; background: #f1f5f9; color: #172033; }
    header, section { background: white; padding: 1.2rem; border-radius: 12px; margin-bottom: 1rem; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }
    h1 { color: #16436b; margin-top: 0; }
    .note { color: #64748b; font-size: 0.9rem; }
    table { width: 100%; border-collapse: collapse; margin-top: 0.5rem; }
    th, td { text-align: left; padding: 0.7rem; border-bottom: 1px solid #e2e8f0; }
    th { background: #eaf2f8; font-weight: 600; }
  </style>
</head>
<body>
  <header>
    <h1>Raspberry Pi Monitoring Dashboard</h1>
    <p>Local demonstration — readings are simulated.</p>
    <p class="note">Refreshes every 10 seconds · API: <a href="/api/readings">/api/readings</a></p>
  </header>
  <section>
    <h2>Recent Readings</h2>
    <table>
      <thead>
        <tr>
          <th>Timestamp</th>
          <th>Temperature (°C)</th>
          <th>Source</th>
        </tr>
      </thead>
      <tbody>
        {% for row in rows %}
        <tr>
          <td>{{ row["timestamp"] }}</td>
          <td>{{ "%.2f"|format(row["temperature_c"]) }}</td>
          <td>{{ row["source"] }}</td>
        </tr>
        {% else %}
        <tr>
          <td colspan="3">No readings yet.</td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
  </section>
</body>
</html>
"""

def get_db():
    """Get or create a database connection for the current request context."""
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH, timeout=5)
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(error=None):
    """Ensure the database connection is closed when the request finishes."""
    db = g.pop("db", None)
    if db is not None:
        db.close()

def init_db():
    """Initializes the database schema if it doesn't already exist."""
    conn = sqlite3.connect(DB_PATH, timeout=5)
    with conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                temperature_c REAL NOT NULL,
                source TEXT NOT NULL
            )
        """)
    conn.close()

def add_demo_reading():
    """Generates and stores a simulated reading."""
    timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
    temperature = round(random.uniform(20.0, 30.0), 2)
    db = get_db()
    with db:
        db.execute(
            "INSERT INTO readings (timestamp, temperature_c, source) VALUES (?, ?, ?)",
            (timestamp, temperature, "SIMULATED")
        )

@app.route("/")
def index():
    add_demo_reading()
    db = get_db()
    rows = db.execute(
        "SELECT timestamp, temperature_c, source FROM readings ORDER BY id DESC LIMIT 20"
    ).fetchall()
    return render_template_string(PAGE, rows=rows)

@app.route("/api/readings")
def api_readings():
    db = get_db()
    rows = db.execute(
        "SELECT id, timestamp, temperature_c, source FROM readings ORDER BY id DESC LIMIT 100"
    ).fetchall()
    return jsonify([dict(row) for row in rows])

if __name__ == "__main__":
    init_db()
    # Bound to 127.0.0.1 (local only). Change to host="0.0.0.0" to allow LAN access.
    app.run(host="127.0.0.1", port=5000, debug=False)
