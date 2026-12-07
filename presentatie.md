# Presentatie - Linux Systeemmonitor (Double Diamond)

> Doel van dit bestand: een eenvoudige presentatie die je kunt gebruiken voor de eindpresentatie.
> De inhoud klopt met wat er nu in de projectmap staat.
> Tip: kopieer elke "Slide" naar PowerPoint/Google Slides. De tekst onder "Wat ik zeg" kun je bijna letterlijk opnoemen.

---

## Slide 1 - Titel

**Titel:** Linux Systeemmonitor  
**Naam:** Christian Vos  
**Project:** Double Diamond  
**Technologie:** Python + psutil

### Wat ik zeg
"Voor dit project heb ik een Linux systeemmonitor gemaakt in Python. Ik heb gewerkt volgens de Double Diamond-methode: eerst onderzoeken en kiezen, daarna bouwen en opleveren."

---

## Slide 2 - Het probleem (waarom dit project?)

**Probleem:**  
Als je een computer gebruikt, zie je niet altijd meteen hoeveel CPU, geheugen (RAM) en schijfruimte er wordt gebruikt. Daardoor weet je soms niet waarom je laptop traag wordt of vol raakt.

**Mijn oplossing:**  
Een programma dat in de terminal live laat zien hoe mijn Linux-systeem presteert.

### Wat ik zeg
"Ik wilde iets maken dat nuttig is op mijn eigen Linux-laptop. Daarom heb ik een systeemmonitor gemaakt. Die laat live zien hoeveel CPU, RAM en schijfruimte gebruikt worden."

---

## Slide 3 - Fase 1: Discover (onderzoeken)

**Doel van fase 1:** breed kijken naar technologieën en ideeën.

### 3 technologieën die ik heb vergeleken (voorbeeld/aan te vullen met jouw eigen keuzes)
1. **Python + psutil**
   - Plus: makkelijk te leren, snelle prototype, psutil geeft makkelijk systeeminfo.
   - Min: niet de snelste taal, maar snel genoeg voor een monitor.

2. **Bash-script (Linux commando's zoals `top`, `free`, `df`)**
   - Plus: werkt direct op Linux, geen extra library nodig.
   - Min: lastiger om netjes uit te breiden en te structureren.

3. **Go (met een library zoals gopsutil)**
   - Plus: snel en moderne taal.
   - Min: nieuwe taal voor mij, meer leertijd voor dit korte project.

### Ideeën voor een applicatie
- Systeemmonitor in de terminal
- Bestandssorteerder
- Kleine dashboard/app voor systeeminfo

### Wat ik zeg
"In fase 1 heb ik verschillende technologieën en ideeën bekeken. Ik wilde een nieuwe technologie leren, maar ook iets bouwen dat realistisch was binnen de tijd. Uiteindelijk bleven Python en een paar andere opties over."

> LET OP: Als jij in jouw fase 1-presentatie andere 3 technologieën hebt genoemd, vervang deze lijst dan door jouw echte keuzes.

---

## Slide 4 - Fase 2: Define (keuze maken)

**Gekozen project:** Linux systeemmonitor (CLI/terminal)

**Gekozen technologie:** Python + `psutil`

### Waarom deze keuze?
- Ik begrijp Python beter dan de andere opties.
- Met `psutil` kan ik makkelijk CPU, RAM en schijfgegevens ophalen.
- Ik kan snel een werkend prototype maken en daarna uitbreiden.
- Het past goed bij mijn Linux-laptop.

### Probleemstelling
"Hoe kan ik op een eenvoudige manier live systeeminformatie (CPU, RAM, schijf) tonen op een Linux-laptop?"

### Scope (wat doet de app wel?)
- CPU-gebruik tonen
- RAM-gebruik tonen
- Schijfgebruik tonen
- Live verversen in de terminal
- Waarschuwing geven bij hoge belasting
- Metingen kunnen opslaan (CSV/log)

### Scope (wat doet de app niet?)
- Geen grafische interface (GUI)
- Geen netwerkgebruik meten
- Geen temperatuurmeting
- Geen procesbeheer (processen afsluiten)

### Functionele eisen
1. De gebruiker kan de monitor starten met een commando.
2. De monitor toont CPU-gebruik in procenten.
3. De monitor toont RAM-gebruik (procent + GB).
4. De monitor toont schijfgebruik (procent + vrij/totaal).
5. De monitor ververst automatisch.
6. De gebruiker kan een waarschuwingsdrempel instellen.
7. De gebruiker kan metingen opslaan naar een CSV-bestand.
8. De gebruiker kan de monitor stoppen met `Ctrl+C`.

### Wat ik zeg
"In fase 2 heb ik gekozen voor Python met psutil. Dat is de beste keuze voor mij omdat ik het begrijp en omdat het goed past bij het probleem. Ik heb ook de scope bepaald: ik focus op CPU, RAM en schijf, zodat het project haalbaar blijft."

---

## Slide 5 - Fase 3: Develop (bouwen en experimenteren)

**Doel van fase 3:** leren door te proberen, prototypes maken, fouten maken en verbeteren.

### Wat heb ik gedaan?
1. Ik heb een eerste prototype gemaakt van een systeemmonitor.
2. Ik heb ook een ander experiment gemaakt: een bestandssorteerder.
3. Ik heb getest wat werkte en wat niet.
4. Ik heb daarna de systeemmonitor uitgebreid naar een betere versie.

### Waarom systeemmonitor als hoofdproject?
- Ik snap de code beter.
- Ik kan het makkelijk demo'en.
- Ik kan het stap voor stap uitbreiden.

### Wat ik zeg
"In fase 3 ben ik gaan bouwen. Ik heb eerst kleine scripts gemaakt om te leren. Ik merkte dat ik de systeemmonitor beter begreep dan de bestandssorteerder. Daarom heb ik de systeemmonitor gekozen als hoofdproject."

---

## Slide 6 - Fase 3: Versies / experimenten (bewijs)

### Experiment 1: Bestandssorteerder (`sorteer/main.py`)
- **Wat doet het?** Bestanden in een map sorteren op type (afbeeldingen, documenten, code, etc.).
- **Wat leerde ik?** Werken met bestanden, mappen, extensies en `pathlib`.
- **Waarom niet als hoofdproject?** Ik snapte de systeemmonitor beter en vond die makkelijker uit te leggen.

### Experiment 2: Eerste systeemmonitor (`systeemmonitor/main.py`)
- **Wat doet het?** Toont CPU, RAM en schijfgebruik elke seconde.
- **Wat werkte?** Live meten met `psutil` en vernieuwen in de terminal.
- **Wat miste nog?** Instellingen, waarschuwingen, logging, betere structuur.

### Versie 3 (eindversie in ontwikkeling): `src/monitor.py`
- **Wat is verbeterd?**
  - meer informatie (uptime, load average, CPU-cores)
  - instelbaar pad/interval/drempel
  - waarschuwingen bij hoge belasting
  - CSV-logging
  - foutafhandeling
  - code opgesplitst in functies

### Wat ik zeg
"Je ziet hier mijn iteratie: ik ben begonnen met kleine prototypes en daarna heb ik de beste versie uitgebreid. Dat laat zien dat ik niet in één keer het eindproduct had, maar stap voor stap heb geleerd."

---

## Slide 7 - Fase 3: Technische uitdagingen

### Uitdagingen die ik tegenkwam
1. **CPU-meting was niet meteen betrouwbaar**
   - Oplossing: eerste meting initialiseren met `psutil.cpu_percent(interval=None)`.

2. **Het scherm moest live verversen**
   - Oplossing: ANSI-codes gebruiken om de terminal te wissen en opnieuw te tekenen.

3. **Het pad voor schijfmeting stond eerst vast in de code**
   - Oplossing: een `--pad` optie toegevoegd zodat de gebruiker zelf een map/schijf kiest.

4. **Ik wilde testbewijs kunnen laten zien**
   - Oplossing: CSV-logging toegevoegd (`--log`) en een `--eenmalig` modus voor snelle tests.

5. **Foute invoer van gebruiker**
   - Oplossing: controles toegevoegd (interval > 0, drempel tussen 0-100, pad moet bestaan).

### Wat ik zeg
"Tijdens het bouwen liep ik tegen problemen aan. Dat was juist het leerproces. Ik heb die problemen stap voor stap opgelost door de code aan te passen en opnieuw te testen."

---

## Slide 8 - Fase 4: Deliver (eindproduct)

**Eindproduct:** `src/monitor.py` (Linux Systeemmonitor in de terminal)

### Wat kan de eindversie?
- Live CPU-, RAM- en schijfmetingen tonen
- Uptime en load average tonen
- Waarschuwing tonen als een waarde boven de drempel komt
- Instellingen via command-line opties
- Metingen opslaan in CSV
- Eén keer meten voor test/demo

### Demo (voorbeeldcommando's)
```bash
python3 -m pip install -r requirements.txt
python3 src/monitor.py --eenmalig
python3 src/monitor.py --interval 2 --drempel 80
python3 src/monitor.py --interval 5 --log logs/meting.csv
```

### Wat ik zeg
"Dit is de uiteindelijke versie. De basis is hetzelfde als mijn eerste prototype, maar de eindversie is beter bruikbaar omdat je instellingen kunt aanpassen en resultaten kunt opslaan."

---

## Slide 9 - Fase 4: Testen en bewijs

### Hoe heb ik getest?
- **Syntax/controle:** `python3 -m py_compile src/monitor.py` (geen fouten)
- **Functionele test (eenmalig):** `python3 src/monitor.py --eenmalig --pad /home/christian --interval 0.2 --drempel 80`
- **Logging test:** `python3 src/monitor.py --eenmalig --log /tmp/opencode/dd-monitor-test.csv` en gecontroleerd of er een CSV-regel is weggeschreven.

### Resultaat van de test
- De monitor start zonder crash.
- CPU/RAM/schijf worden correct getoond.
- Waarschuwingen werken via drempel.
- CSV-bestand wordt aangemaakt met meetgegevens.

### Wat ik nog kan laten testen (door medestudent)
- Laat iemand anders de README volgen op een Linux-computer.
- Controleer of de installatie-instructies duidelijk zijn.
- Vraag of de output begrijpelijk is.

### Wat ik zeg
"Ik heb de applicatie getest op mijn eigen Linux-laptop. Ik heb gekeken of hij start, of de metingen kloppen en of de CSV-logging werkt. Als volgende test kan een medestudent de README volgen om te checken of de uitleg duidelijk genoeg is."

---

## Slide 10 - Wat heb ik geleerd?

### Wat heb ik geleerd (technisch)
- Hoe je met Python systeeminformatie ophaalt met `psutil`.
- Hoe je een terminalprogramma live laat verversen.
- Hoe je command-line opties maakt met `argparse`.
- Hoe je data opslaat in een CSV-bestand.
- Hoe je een prototype stap voor stap verbetert.

### Wat heb ik geleerd (werkwijze / Double Diamond)
- Eerst breed onderzoeken (Discover) helpt om betere keuzes te maken.
- Daarna klein beginnen met een prototype is handig.
- Het is normaal dat je fouten maakt tijdens Develop.
- Door te testen en verbeteren krijg je een beter eindproduct.

### Wat zou ik volgende keer anders doen?
- Eerder beginnen met een duidelijke mapstructuur.
- Eerder testen met een andere gebruiker.
- Misschien nog een eenvoudige GUI toevoegen.

### Wat ik zeg
"Het belangrijkste wat ik heb geleerd is dat je niet meteen een perfect eindproduct hoeft te maken. Door te experimenteren en steeds te verbeteren, begrijp je de technologie veel beter."

---

## Slide 11 - Conclusie

**Kort samengevat:**
- Ik heb een Linux systeemmonitor gebouwd in Python.
- Ik heb gewerkt volgens de Double Diamond-methode.
- Ik heb prototypes gemaakt, vergeleken en verbeterd.
- De eindversie werkt en is gedocumenteerd in de GitHub-repo.

**Eindresultaat:** een werkende systeemmonitor + README + code op GitHub.

### Wat ik zeg
"Mijn eindproduct is een werkende Linux systeemmonitor. Daarmee laat ik zien dat ik een nieuwe technologie heb onderzocht, een keuze heb gemaakt, heb geëxperimenteerd en uiteindelijk een werkende applicatie heb opgeleverd."

---

## Extra: korte demo-spiekbrief (voor jezelf)

Als je moet demo'en, doe dit:

1. Open terminal in de projectmap:
   ```bash
   cd /home/christian/projecten/dubble-dimond/DD
   ```
2. Laat zien dat het project er is:
   ```bash
   ls
   ```
3. Draai een eenmalige test:
   ```bash
   python3 src/monitor.py --eenmalig
   ```
4. Draai de live versie:
   ```bash
   python3 src/monitor.py --interval 2 --drempel 80
   ```
5. Stop met `Ctrl+C`.
6. (Optioneel) Laat CSV-log zien:
   ```bash
   python3 src/monitor.py --eenmalig --log logs/demo.csv
   ```

### Als iemand vraagt "wat is het verschil met je eerste versie?"
Antwoord:
"De eerste versie liet alleen basis CPU/RAM/schijf zien. De nieuwe versie heeft ook uptime, load average, waarschuwingen, instelbare opties en CSV-logging. Ook is de code netter opgesplitst in functies."
