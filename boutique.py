"""Créer une copie de la partie avec un budget pour les achats en boutique."""
import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    partie = json.loads(args.source.read_text(encoding="utf-8-sig"))
    if partie.get("version") != 4 or type(partie.get("credits")) not in (float, int):
        parser.error("Sauvegarde v4 avec un solde numérique requise.")
    partie["credits"] = max(partie["credits"], 1_000_000_000)
    with args.destination.open("x", encoding="utf-8") as sortie:
        json.dump(partie, sortie, ensure_ascii=False, indent=2)
        sortie.write("\n")


if __name__ == "__main__":
    main()
