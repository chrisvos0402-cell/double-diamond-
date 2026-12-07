#!/usr/bin/env python3
"""Linux systeemmonitor (CLI).

Een uitgebreide versie van het eerste prototype. Toont CPU-, RAM- en
schijfinformatie, geeft waarschuwingen bij hoge belasting en kan optioneel
meetwaarden loggen naar een CSV-bestand.
"""

from __future__ import annotations

import csv
import sys
import time
from datetime import datetime
from pathlib import Path

# psutil (Python System and Process Utilities) is een library om systeeminformatie op te vragen.
import psutil

# ============================================================
# INSTELLINGEN - PAS DIT AAN IN DE CODE
# ============================================================
# Hier kun je zelf kiezen hoe de monitor werkt.
# Verander de waarden hieronder en sla het bestand op.

# Welk pad/schijf gemeten wordt (standaard: je home-map).
PAD = str(Path.home())

# Hoeveel seconden de monitor wacht tussen elke meting.
INTERVAL = 2.0

# Vanaf welk percentage er "WAARSCHUWING" getoond wordt.
DREMPEL = 80.0

# Logging naar CSV aan of uit:
# True  = metingen opslaan in een CSV-bestand
# False = geen CSV-bestand maken
LOGGING_AAN = False

# Naam/bestand waar de metingen worden opgeslagen als LOGGING_AAN = True.
# Het bestand komt in de map waar je het commando uitvoert.
LOG_BESTAND = "metingen.csv"
# ============================================================


def formaat_bytes(aantal_bytes: float) -> str:
    """Zet bytes om naar een leesbare eenheid (GB)."""
    # 1 GB wordt hier berekend als 1024^3 bytes.
    gib = aantal_bytes / (1024 ** 3)
    return f"{gib:.2f} GB"


def lees_systeeminfo(pad: str) -> dict:
    """Leest CPU-, RAM-, schijf- en systeeminformatie uit en geeft alles terug als dictionary."""
    ram = psutil.virtual_memory()
    schijf = psutil.disk_usage(pad)

    # interval=None geeft meteen een waarde terug; de echte eerste meting wordt in main() geïnitialiseerd.
    cpu = psutil.cpu_percent(interval=None)

    cores_logisch = psutil.cpu_count(logical=True) or 0
    cores_fysiek = psutil.cpu_count(logical=False) or 0
    uptime_seconden = max(0, time.time() - psutil.boot_time())

    # Load average = gemiddelde systeembelasting over 1, 5 en 15 minuten (Linux/Unix).
    load1, load5, load15 = (0.0, 0.0, 0.0)
    try:
        load1, load5, load15 = psutil.getloadavg()
    except (AttributeError, OSError):
        # Niet elk systeem ondersteunt load average op dezelfde manier.
        pass

    return {
        "tijd": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cpu": cpu,
        "cores_fysiek": cores_fysiek,
        "cores_logisch": cores_logisch,
        "ram_percent": ram.percent,
        "ram_totaal": ram.total,
        "ram_gebruikt": ram.used,
        "ram_beschikbaar": ram.available,
        "schijf_pad": pad,
        "schijf_percent": schijf.percent,
        "schijf_totaal": schijf.total,
        "schijf_gebruikt": schijf.used,
        "schijf_vrij": schijf.free,
        "uptime_seconden": uptime_seconden,
        "load1": load1,
        "load5": load5,
        "load15": load15,
    }


def formaat_uptime(seconden: float) -> str:
    """Zet uptime in seconden om naar een korte tekst zoals '1u 2m'."""
    totaal = int(seconden)
    # divmod geeft (quotient, rest) terug, handig om seconden op te splitsen.
    dagen, rest = divmod(totaal, 86400)
    uren, rest = divmod(rest, 3600)
    minuten, _ = divmod(rest, 60)

    delen = []
    if dagen:
        delen.append(f"{dagen}d")
    delen.append(f"{uren}u")
    delen.append(f"{minuten}m")
    return " ".join(delen)


def status_label(percentage: float, drempel: float) -> str:
    """Geeft 'WAARSCHUWING' terug als een waarde boven de drempel zit, anders 'OK'."""
    if percentage >= drempel:
        return "WAARSCHUWING"
    return "OK"


def maak_scherm(info: dict, drempel: float, log_pad: Path | None) -> str:
    """Maakt de volledige tekst die in de terminal getoond wordt."""
    regels = [
        "=== Linux Systeemmonitor ===",
        f"Tijd: {info['tijd']}",
        f"Uptime: {formaat_uptime(info['uptime_seconden'])}",
        f"Load average (1/5/15 min): {info['load1']:.2f} / {info['load5']:.2f} / {info['load15']:.2f}",
        "",
        f"CPU gebruik: {info['cpu']:.1f}% [{status_label(info['cpu'], drempel)}]",
        f"CPU cores: {info['cores_fysiek']} fysiek / {info['cores_logisch']} logisch",
        "",
        f"RAM gebruik: {info['ram_percent']:.1f}% [{status_label(info['ram_percent'], drempel)}]",
        f"RAM totaal: {formaat_bytes(info['ram_totaal'])}",
        f"RAM gebruikt: {formaat_bytes(info['ram_gebruikt'])}",
        f"RAM beschikbaar: {formaat_bytes(info['ram_beschikbaar'])}",
        "",
        f"Schijf pad: {info['schijf_pad']}",
        f"Schijf gebruik: {info['schijf_percent']:.1f}% [{status_label(info['schijf_percent'], drempel)}]",
        f"Schijf totaal: {formaat_bytes(info['schijf_totaal'])}",
        f"Schijf gebruikt: {formaat_bytes(info['schijf_gebruikt'])}",
        f"Schijf vrij: {formaat_bytes(info['schijf_vrij'])}",
        "",
        f"Drempel voor waarschuwing: {drempel:.0f}%",
        f"Logging naar CSV: {'aan (' + str(log_pad) + ')' if log_pad else 'uit'}",
        "Druk op Ctrl+C om te stoppen.",
        "============================",
    ]
    return "\n".join(regels)


def schrijf_csv(info: dict, csv_pad: Path) -> None:
    """Schrijft één meting weg naar een CSV-bestand en maakt de kopregel aan als het bestand nog niet bestaat."""
    # Maak de map aan als die nog niet bestaat (bijv. als je later een submap gebruikt).
    csv_pad.parent.mkdir(parents=True, exist_ok=True)

    # Als het bestand nog niet bestaat, moeten we straks eerst de kolomnamen schrijven.
    bestand_bestaat = csv_pad.exists()

    # Dit zijn de vaste kolommen die in het CSV-bestand komen.
    velden = [
        "tijd",
        "cpu",
        "ram_percent",
        "ram_gebruikt",
        "ram_beschikbaar",
        "schijf_pad",
        "schijf_percent",
        "schijf_gebruikt",
        "schijf_vrij",
        "load1",
        "load5",
        "load15",
    ]

    # 'a' = append: nieuwe metingen worden onderaan toegevoegd i.p.v. overschreven.
    # newline="" voorkomt lege regels tussen CSV-rijen op sommige systemen.
    with csv_pad.open("a", newline="", encoding="utf-8") as bestand:
        # DictWriter koppelt dictionary-keys aan CSV-kolommen.
        schrijver = csv.DictWriter(bestand, fieldnames=velden)
        if not bestand_bestaat:
            schrijver.writeheader()
        schrijver.writerow({veld: info[veld] for veld in velden})


def main() -> int:
    """Start de monitor, controleert de invoer en toont steeds opnieuw de metingen."""
    # Gebruik de instellingen die bovenaan in dit bestand staan.
    interval = INTERVAL
    drempel = DREMPEL
    meetpad = str(Path(PAD).expanduser())
    log_pad = Path(LOG_BESTAND) if LOGGING_AAN else None

    # Eenvoudige controles op de instellingen.
    if interval <= 0:
        print("Fout: INTERVAL moet groter zijn dan 0.", file=sys.stderr)
        return 2
    if not 0 <= drempel <= 100:
        print("Fout: DREMPEL moet tussen 0 en 100 liggen.", file=sys.stderr)
        return 2
    if not Path(meetpad).exists():
        print(f"Fout: pad bestaat niet: {meetpad}", file=sys.stderr)
        return 2

    # Eerste CPU-meting initialiseren; de volgende metingen zijn daardoor betrouwbaarder.
    psutil.cpu_percent(interval=None)

    try:
        while True:
            time.sleep(interval)

            info = lees_systeeminfo(meetpad)
            scherm = maak_scherm(info, drempel, log_pad)

            # ANSI-escape codes: cursor naar home (\033[H) en scherm wissen (\033[J).
            sys.stdout.write("\033[H\033[J")
            sys.stdout.write(scherm + "\n")
            sys.stdout.flush()  # Direct tonen op het scherm.

            if log_pad is not None:
                schrijf_csv(info, log_pad)
    except KeyboardInterrupt:
        # Ctrl+C stopt de while-loop netjes zonder lange foutmelding.
        print("\nMonitor gestopt door gebruiker.")
        return 0


if __name__ == "__main__":
    # SystemExit geeft de returnwaarde van main() door als exit-code.
    raise SystemExit(main())
