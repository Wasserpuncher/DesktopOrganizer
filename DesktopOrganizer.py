import os
import shutil
from pathlib import Path

def create_desktop_organize_folder():
    desktop_path = Path.home() / "Desktop"
    organize_folder_path = desktop_path / "DesktopOrganizer"

    # Überprüfen, ob der Ordner bereits existiert, andernfalls erstellen
    if not organize_folder_path.is_dir():
        organize_folder_path.mkdir()
        print(f"Der Ordner '{organize_folder_path}' wurde erstellt.")

    return organize_folder_path

def organize_desktop(desktop_folder, organize_folder):
    for file in list(desktop_folder.iterdir()):
        if file.name.lower() in ("desktoporganizer.py", "desktoporganizer"):
            continue
        if file.is_symlink() or not file.is_file():
            continue

        destination_folder = organize_folder / (file.suffix[1:].lower() or "Alles")
        try:
            if organize_folder.is_symlink() or destination_folder.is_symlink():
                print(f"Zielordner ist eine Verknüpfung. '{file.name}' bleibt auf dem Desktop.")
                continue
            destination_folder.mkdir(exist_ok=True)
            destination = destination_folder / file.name
            if os.path.lexists(destination):
                print(f"'{destination}' existiert bereits. '{file.name}' wurde nicht verschoben.")
                continue
            shutil.move(file, destination_folder)
            print(f"Die Datei '{file.name}' wurde in '{destination_folder}' verschoben.")
        except (OSError, shutil.Error) as e:
            print(f"Fehler beim Verschieben der Datei '{file.name}': {e}")

    print(f"Desktop wurde organisiert! Dateien befinden sich in '{organize_folder}'.")

def main():
    # Desktop-Ordner
    desktop_folder = Path.home() / "Desktop"

    # Ordner für die Desktop-Organisation erstellen oder abrufen
    organize_folder = create_desktop_organize_folder()

    # Desktop organisieren
    organize_desktop(desktop_folder, organize_folder)

if __name__ == "__main__":
    main()
