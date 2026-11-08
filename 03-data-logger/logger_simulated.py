import csv
import os
import random
from datetime import datetime
from time import sleep

OUTPUT_FILE = "temperature_log.csv"

# Check if the file already exists and has content
file_exists = os.path.exists(OUTPUT_FILE) and os.path.getsize(OUTPUT_FILE) > 0

try:
    with open(OUTPUT_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        # Write the header only once, when the file is new or empty
        if not file_exists:
            writer.writerow(["timestamp", "temperature_c", "source"])
            file.flush()

        print(f"Logging data to {OUTPUT_FILE}. Press Ctrl+C to stop.\n")

        while True:
            timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
            temperature = round(random.uniform(20.0, 30.0), 2)

            writer.writerow([timestamp, temperature, "SIMULATED"])
            file.flush()

            print(f"{timestamp} | {temperature} °C (simulated)")
            sleep(5)

except KeyboardInterrupt:
    print("\nLogger stopped cleanly.")
