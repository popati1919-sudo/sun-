"""Usage : python outils.py pots_save.json dossier/pots_save.json"""
import argparse
import json
from pathlib import Path


def activer(outils):
    if outils.get("version") != 4:
        raise ValueError("Ce script prend en charge les sauvegardes de version 4.")
    for joueur in outils["players"]:
        if len(joueur["tanks"]) != 12:
            raise ValueError("Nombre d'emplacements inattendu.")
        # Le bit zéro reste tel quel. Les armes occupent les indices suivants.
        joueur["guns"] |= sum(1 << index for index in range(1, 12))
        for champ in ("iceBoots", "sling", "pee"):
            joueur[champ] = True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Créer une copie avec les outils activés.")
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    partie = json.loads(args.source.read_text(encoding="utf-8-sig"))
    activer(partie)
    with args.destination.open("x", encoding="utf-8") as sortie:
        json.dump(partie, sortie, ensure_ascii=False, indent=2)
        sortie.write("\n")
