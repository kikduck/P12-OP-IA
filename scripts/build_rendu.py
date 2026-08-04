"""Assemble les livrables finaux nommés selon la consigne de dépôt.

Convention : Nom_Prénom_<n°>_<nom du livrable>_<mmaaaa de démarrage>

  - Matignon_Kilian_1_backlog_052026.xlsx
  - Matignon_Kilian_2_tableur_052026.xlsx
  - Matignon_Kilian_3_presentation_052026.html

Date de démarrage du projet : 2026-05-22  ->  mmaaaa = 052026
Le tout est destiné à un zip : FashionInsta_Matignon_Kilian.zip
"""

from __future__ import annotations

import shutil
from pathlib import Path

from generate_backlog_xlsx import build_workbook as build_backlog
from generate_livrable2_tableur import build_tableur

NOM = "Matignon"
PRENOM = "Kilian"
MMAAAA = "052026"  # date de démarrage du projet (mai 2026)


def main() -> None:
    here = Path(__file__).resolve().parent
    root = here.parent
    rendu = root / "livrables" / "rendu"
    rendu.mkdir(parents=True, exist_ok=True)

    base = f"{NOM}_{PRENOM}"

    # Livrable 1 — Backlog
    backlog = rendu / f"{base}_1_backlog_{MMAAAA}.xlsx"
    build_backlog(backlog)

    # Livrable 2 — Tableur unique (dimensionnement + registre RGPD + risques)
    tableur = rendu / f"{base}_2_tableur_{MMAAAA}.xlsx"
    build_tableur(tableur)

    # Livrable 3 — Présentation (slides reveal.js autoportantes)
    presentation = rendu / f"{base}_3_presentation_{MMAAAA}.html"
    shutil.copyfile(root / "slides" / "index.html", presentation)
    print(f"Présentation (livrable 3) copiée : {presentation}")

    print("\nLivrables prêts dans :", rendu)
    print(f"Zip attendu : FashionInsta_{base}.zip")


if __name__ == "__main__":
    main()
