
import psutil
import time
import os
import sys

while True:
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    schijf = psutil.disk_usage("/home/christian")

    scherm = [
        "--- Linux Systeemmonitor ---",
        f"CPU gebruik: {cpu} %",
        f"RAM gebruik: {ram.percent} %",
        f"RAM beschikbaar: {ram.available / (1024 ** 3):.2f} GB",
        f"Schijf gebruikt: {schijf.percent} %",
        f"Schijf vrij: {schijf.free / (1024 ** 3):.2f} GB",
        "----------------------------"
    ]

    sys.stdout.write("\033[H\033[J")
    sys.stdout.write("\n".join(scherm) + "\n")
    sys.stdout.flush()

    time.sleep(1)
