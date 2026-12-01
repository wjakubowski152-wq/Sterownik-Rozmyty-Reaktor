
import sys
import subprocess
import importlib.util
from pathlib import Path


def instaluj_biblioteki():

    wymagane = {
        "numpy": "numpy",
        "matplotlib": "matplotlib"
    }

    brakujace = []

    for nazwa, modul in wymagane.items():

        if importlib.util.find_spec(modul) is None:
            brakujace.append(nazwa)

    if brakujace:

        print("Brakuje bibliotek:", brakujace)
        print("Rozpoczynam instalację...")

        plik = Path(__file__).parent / "requirements.txt"

        subprocess.check_call([
            sys.executable,
            "-m",
            "pip",
            "install",
            "-r",
            str(plik)
        ])

        print("Biblioteki zostały zainstalowane!")

    else:
        print("Wszystkie biblioteki są dostępne!")
