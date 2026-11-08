# Raspberry Pi Projects

Four small projects from my first steps with a Raspberry Pi: GPIO output, GPIO input, data logging and a local web dashboard.

![Breadboard setup: Raspberry Pi 4, LED, push button and DHT11 sensor](docs/hardware-setup.jpg)

## Hardware

- Raspberry Pi 4 Model B
- Breadboard and jumper wires
- Red LED and 330 Ω resistor
- Push button
- DHT11 temperature and humidity sensor (3-pin module)

## Projects

| # | Folder | What it does |
|---|--------|--------------|
| 1 | `01-led-blink` | Blinks an LED on and off once per second |
| 2 | `02-button-led` | Lights the LED while a push button is pressed |
| 3 | `03-data-logger` | Logs timestamped temperature readings to a CSV file, simulated or from the DHT11 |
| 4 | `04-flask-dashboard` | Stores readings in SQLite and shows them in a browser, with a JSON API |

## Wiring (BCM GPIO numbers)

| Part | Connection |
|------|------------|
| LED | GPIO17 (pin 11) → 330 Ω resistor → LED long leg; LED short leg → GND (pin 6) |
| Push button | One side → GPIO27 (pin 13); other side → GND (pin 14). Uses the internal pull-up |
| DHT11 | Data → GPIO4 (pin 7); VCC → 3.3 V (pin 1); GND → GND (pin 9) |

Always put the resistor in series with the LED and check LED polarity before powering the board. Power the DHT11 from 3.3 V so its data line stays at 3.3 V, which the Pi's GPIO pins require.

## Setup

```bash
python3 -m venv .venv --system-site-packages
source .venv/bin/activate
pip install -r requirements.txt
```

On Raspberry Pi OS the DHT library may also need: `sudo apt install libgpiod2`.

## Run

```bash
python3 01-led-blink/blink.py
python3 02-button-led/button_led.py
python3 03-data-logger/logger_simulated.py   # no sensor needed
python3 03-data-logger/logger_dht11.py       # real DHT11 readings
python3 04-flask-dashboard/app.py            # then open http://127.0.0.1:5000
```

Stop any of them with Ctrl+C. The scripts switch the LED off and release the pins when they exit.

## Notes

- The DHT11 sometimes fails a read. `logger_dht11.py` treats that as normal, skips the reading and tries again.
- The dashboard uses simulated values. It is bound to `127.0.0.1`, so only the Pi itself can open it. Don't expose Flask's development server to the public internet.
- The CSV and database files are created when you run the scripts and are not committed.
