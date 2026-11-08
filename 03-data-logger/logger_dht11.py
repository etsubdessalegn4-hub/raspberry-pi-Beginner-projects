"""Log real temperature readings from a DHT11 sensor to a CSV file.

Wiring (3-pin DHT11 breakout module):
    S / DATA  -> GPIO4  (physical pin 7)   <- change DHT_PIN below if you use another pin
    middle    -> 3.3 V  (physical pin 1)
    -         -> GND    (physical pin 9)
Power the module from 3.3 V so the data line stays at a safe 3.3 V logic level.
"""
import csv
import os
from datetime import datetime
from time import sleep

import adafruit_dht
import board

OUTPUT_FILE = "temperature_log.csv"
DHT_PIN = board.D4  # BCM GPIO4 (physical pin 7)

dht = adafruit_dht.DHT11(DHT_PIN)


def read_temperature_c() -> float:
    """Read the DHT11 temperature in °C.

    DHT11 reads fail now and then (timing glitches). The library raises
    RuntimeError for those, which is normal: the caller just tries again.
    """
    temperature = dht.temperature
    if temperature is None:
        raise RuntimeError("sensor returned no value")
    return float(temperature)


file_exists = os.path.exists(OUTPUT_FILE) and os.path.getsize(OUTPUT_FILE) > 0

try:
    with open(OUTPUT_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["timestamp", "temperature_c", "source"])
            file.flush()

        print(f"Logging DHT11 data to {OUTPUT_FILE}. Press Ctrl+C to stop.\n")

        while True:
            timestamp = datetime.now().astimezone().isoformat(timespec="seconds")

            try:
                temperature = round(read_temperature_c(), 1)
                writer.writerow([timestamp, temperature, "DHT11"])
                file.flush()
                print(f"{timestamp} | {temperature} °C (DHT11)")
            except RuntimeError as error:
                # Expected from time to time with a DHT11: skip and retry
                print(f"{timestamp} | read failed, retrying: {error}")

            sleep(5)

except KeyboardInterrupt:
    print("\nLogger stopped cleanly.")

finally:
    dht.exit()  # release the GPIO pin
