# Linux Systeemmonitor (Double Diamond)

Een eenvoudige maar uitgebreide **Linux systeemmonitor** in Python.  
Dit project is mijn gekozen hoofdproject voor fase 3 en 4 van de Double Diamond-opdracht, omdat ik deze code het beste begrijp en goed kan uitleggen/uitbreiden.

De monitor toont live informatie over je systeem in de terminal en kan metingen optioneel opslaan naar een CSV-bestand.

## Wat de applicatie doet

- Toont **CPU-gebruik** (met aantal fysieke/logische cores)
- Toont **RAM-gebruik** (totaal, gebruikt, beschikbaar)
- Toont **schijfgebruik** van een gekozen pad (totaal, gebruikt, vrij)
- Toont **uptime** en **load average** (1/5/15 minuten)
- Geeft een **waarschuwing** wanneer CPU/RAM/schijf boven een instelbare drempel komt
- Verversing op een instelbaar interval
- Kan metingen **loggen naar CSV** (handig voor testen/bewijslast in fase 3)
- Kan éénmalig draaien (`--eenmalig`) of een vast aantal metingen uitvoeren

## Projectstructuur

```text
DD/
├── README.md
├── requirements.txt
├── src/
│   └── monitor.py          # Uitgebreide/eindversie (hoofdscripts)
├── systeemmonitor/
│   └── main.py             # Eerste prototype (fase 3 experiment)
└── sorteer/
    └── main.py             # Ander experiment/prototype (fase 3)
```

## Vereisten

- Linux (getest op Linux Mint)
- Python 3.10+ (of nieuwer)
- Python-package: `psutil`

## Installatie (lokaal op Linux)

Open een terminal in de projectmap:

```bash
cd /home/christian/projecten/dubble-dimond/DD
python3 -m pip install -r requirements.txt
```

## Gebruik

### Live monitor starten (standaard)

```bash
python3 src/monitor.py
```

Standaard:
- meet het schijfgebruik van je home-map (`~`)
- ververst elke 2 seconden
- waarschuwt vanaf 80%

Stoppen met `Ctrl+C`.

### Handige voorbeelden

Eenmalige meting (handig om snel te testen):

```bash
python3 src/monitor.py --eenmalig
```

Andere map meten (bijvoorbeeld de root-schijf):

```bash
python3 src/monitor.py --pad /
```

Sneller verversen en lagere waarschuwingsdrempel:

```bash
python3 src/monitor.py --interval 1 --drempel 70
```

Metingen loggen naar CSV:

```bash
python3 src/monitor.py --interval 5 --log logs/meting.csv
```

Exact 10 metingen uitvoeren en daarna stoppen:

```bash
python3 src/monitor.py --interval 2 --aantal 10 --log logs/test.csv
```

## Opties

- `--pad` : pad waarvan schijfgebruik wordt gemeten (standaard: je home-map)
- `--interval` : seconden tussen metingen (standaard: `2`)
- `--drempel` : waarschuwingsdrempel in procenten (standaard: `80`)
- `--aantal` : aantal metingen (`0` = oneindig, standaard: `0`)
- `--log` : CSV-bestand om metingen op te slaan
- `--eenmalig` : voer één meting uit en stop

## Double Diamond (korte onderbouwing)

### Fase 3 - Develop (wat ik heb uitgeprobeerd)
- Eerste prototype gebouwd (`systeemmonitor/main.py`) om CPU/RAM/schijf live te tonen.
- Een apart experiment gemaakt (`sorteer/main.py`) om met Python bestanden automatisch te sorteren.
- De systeemmonitor gekozen als hoofdproject omdat ik die logica beter begrijp.
- De monitor uitgebreid met:
  - configureerbare instellingen (pad/interval/drempel)
  - waarschuwingen bij hoge belasting
  - extra info (uptime, load average, cores)
  - CSV-logging voor testresultaten/bewijs
  - foutafhandeling bij ongeldige invoer of een niet-bestaand pad

### Fase 4 - Deliver (wat opgeleverd wordt)
- Een werkende, stabiele CLI-applicatie (`src/monitor.py`)
- Duidelijke installatie- en gebruiksinstructies (deze README)
- Bewijs van iteratie door prototypes en de verbeterde eindversie
- Eenvoudig te testen met `--eenmalig` en met CSV-logging

## Bekende beperkingen

- De monitor is een **CLI-app** (geen grafische interface).
- CPU/RAM/schijf zijn de kernmetingen; temperaturen of netwerkgebruik worden (nog) niet gemeten.
- Voor logging naar CSV wordt het bestand lokaal aangemaakt in de projectmap (of het opgegeven pad).

## Mogelijke verbeteringen (als er meer tijd is)

- Netwerkgebruik (upload/download per seconde) tonen
- Proceslijst/top 5 processen op CPU- of RAM-gebruik
- Kleuren in de terminal voor waarschuwingen
- Export naar JSON naast CSV
- Eenvoudige GUI-versie (bijv. met Tkinter)
