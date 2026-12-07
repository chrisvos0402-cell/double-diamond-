from pathlib import Path
import shutil

map_pad = Path.home() / "Desktop" / "BestandsTest"
categorieen = {
    ".jpg": "Afbeeldingen",
    ".png": "Afbeeldingen",
    ".jpeg": "Afbeeldingen",
    ".pdf": "Documenten",
    ".docx": "Documenten",
    ".txt": "Documenten",
    ".zip": "Archieven",
    ".py": "Code"
}

map_pad.mkdir(exist_ok=True)

for bestand in map_pad.iterdir():
    if bestand.is_file():
        extensie = bestand.suffix.lower()

        categorie = categorieen.get(extensie, "Overig")

        doel_map = map_pad / categorie
        doel_map.mkdir(exist_ok=True)

        doel_bestand = doel_map / bestand.name

        if not doel_bestand.exists():
            shutil.move(str(bestand), str(doel_bestand))
            print(bestand.name, "verplaatst naar", categorie)
        else:
            print(bestand.name, "bestaat al in", categorie)