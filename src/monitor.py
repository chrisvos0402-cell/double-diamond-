#!/usr/bin/env python3
"""Linux systeemmonitor (CLI).

Een uitgebreide versie van het eerste prototype. Toont CPU-, RAM- en
schijfinformatie, geeft waarschuwingen bij hoge belasting en kan optioneel
meetwaarden loggen naar een CSV-bestand.
"""

from __future__ import annotations

import argparse
import csv
import sys
import time
from datetime import datetime
from pathlib import Path

import psutil


def formaat_bytes(aantal_bytes: float) -> str:
    """Zet bytes om naar een leesbare eenheid (GB)."""
    gib = aantal_bytes / (1024 ** 3)
    return f"{gib:.2f} GB"


def lees_systeeminfo(pad: str) -> dict:
    """Verzamel systeeminformatie voor de monitor."""
    ram = psutil.virtual_memory()
    schijf = psutil.disk_usage(pad)
    cpu = psutil.cpu_percent(interval=None)
    cores_logisch = psutil.cpu_count(logical=True) or 0
    cores_fysiek = psutil.cpu_count(logical=False) or 0
    uptime_seconden = max(0, time.time() - psutil.boot_time())
    load1, load5, load15 = (0.0, 0.0, 0.0)
    try:
        load1, load5, load15 = psutil.getloadavg()
    except (AttributeError, OSError):
        # Niet elk platform ondersteunt load average op dezelfde manier.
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
    """Maak van seconden een korte uptime-tekst."""
    totaal = int(seconden)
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
    """Geef een waarschuwing als een waarde boven de drempel zit."""
    if percentage >= drempel:
        return "WAARSCHUWING"
    return "OK"


def maak_scherm(info: dict, drempel: float) -> str:
    """Bouw de tekstweergave voor de terminal."""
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
        "Druk op Ctrl+C om te stoppen.",
        "============================",
    ]
    return "\n".join(regels)


def schrijf_csv(info: dict, csv_pad: Path) -> None:
    """Schrijf een meetregel naar een CSV-bestand."""
    csv_pad.parent.mkdir(parents=True, exist_ok=True)
    bestand_bestaat = csv_pad.exists()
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
    with csv_pad.open("a", newline="", encoding="utf-8") as bestand:
        schrijver = csv.DictWriter(bestand, fieldnames=velden)
        if not bestand_bestaat:
            schrijver.writeheader()
        schrijver.writerow({veld: info[veld] for veld in velden})


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Toon een live Linux-systeemmonitor in de terminal."
    )
    parser.add_argument(
        "--pad",
        default=str(Path.home()),
        help="Pad waarvan schijfgebruik wordt gemeten (standaard: je home-map).",
    )
    parser.add_argument(
        "--interval",
        type=float,
        default=2.0,
        help="Aantal seconden tussen metingen (standaard: 2).",
    )
    parser.add_argument(
        "--drempel",
        type=float,
        default=80.0,
        help="Percentage waarbij een waarschuwing wordt getoond (standaard: 80).",
    )
    parser.add_argument(
        "--aantal",
        type=int,
        default=0,
        help="Aantal metingen (0 = oneindig doorlopen, standaard: 0).",
    )
    parser.add_argument(
        "--log",
        default="",
        help="Optioneel CSV-bestand om metingen in op te slaan, bijv. logs/meting.csv.",
    )
    parser.add_argument(
        "--eenmalig",
        action="store_true",
        help="Voer één meting uit en stop (handig voor testen).",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if args.interval <= 0:
        print("Fout: --interval moet groter zijn dan 0.", file=sys.stderr)
        return 2
    if not 0 <= args.drempel <= 100:
        print("Fout: --drempel moet tussen 0 en 100 liggen.", file=sys.stderr)
        return 2
    if args.aantal < 0:
        print("Fout: --aantal mag niet negatief zijn.", file=sys.stderr)
        return 2

    meetpad = str(Path(args.pad).expanduser())
    if not Path(meetpad).exists():
        print(f"Fout: pad bestaat niet: {meetpad}", file=sys.stderr)
        return 2

    log_pad = Path(args.log).expanduser() if args.log else None

    # Eerste aanroep initialiseert psutil's CPU-meting.
    psutil.cpu_percent(interval=None)

    metingen = 0
    try:
        while True:
            if args.eenmalig:
                # Korte meetperiode voor een representatieve CPU-waarde.
                time.sleep(min(args.interval, 1.0))
            else:
                time.sleep(args.interval)

            info = lees_systeeminfo(meetpad)
            scherm = maak_scherm(info, args.drempel)

            # Scherm wissen en opnieuw tekenen (ANSI).
            sys.stdout.write("\033[H\033[J")
            sys.stdout.write(scherm + "\n")
            sys.stdout.flush()

            if log_pad is not None:
                schrijf_csv(info, log_pad)

            metingen += 1
            if args.eenmalig:
                return 0
            if args.aantal and metingen >= args.aantal:
                return 0
    except KeyboardInterrupt:
        print("\nMonitor gestopt door gebruiker.")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
