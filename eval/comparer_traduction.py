"""Compare opus-mt-fr-en et NLLB-200 : temps de calcul et longueur des phrases.
Responsable : Khadidiatou
Lit eval/phrases_test.txt, écrit sorties/comparaison_traduction.csv.
"""
import csv
import statistics
import sys
import time

import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

MODELES = {
    "opus-mt": {"nom": "Helsinki-NLP/opus-mt-fr-en", "src": None, "cible": None},
    "nllb": {"nom": "facebook/nllb-200-distilled-600M",
             "src": "fra_Latn", "cible": "eng_Latn"},
}
APPAREIL = "cuda" if torch.cuda.is_available() else "cpu"


def traduire(cle, phrases):
    """Traduit toutes les phrases avec un modèle.
    Renvoie (traductions, temps_moyen_par_phrase_en_secondes)."""
    cfg = MODELES[cle]
    if cfg["src"]:
        tok = AutoTokenizer.from_pretrained(cfg["nom"], src_lang=cfg["src"])
    else:
        tok = AutoTokenizer.from_pretrained(cfg["nom"])
    model = AutoModelForSeq2SeqLM.from_pretrained(cfg["nom"]).to(APPAREIL).eval()

    options = {"num_beams": 4, "max_new_tokens": 256}
    if cfg["cible"]:
        options["forced_bos_token_id"] = tok.convert_tokens_to_ids(cfg["cible"])

    def une_phrase(texte):
        entree = tok([texte], return_tensors="pt").to(APPAREIL)
        with torch.no_grad():
            sortie = model.generate(**entree, **options)
        return tok.batch_decode(sortie, skip_special_tokens=True)[0]

    une_phrase(phrases[0])  # échauffement, pas compté dans le temps

    traductions, temps = [], []
    for p in phrases:
        debut = time.perf_counter()
        traductions.append(une_phrase(p))
        temps.append(time.perf_counter() - debut)
    return traductions, statistics.mean(temps)


def main(chemin_phrases="eval/phrases_test.txt",
         chemin_csv="sorties/comparaison_traduction.csv"):
    with open(chemin_phrases, encoding="utf-8") as f:
        phrases = [l.strip() for l in f if l.strip()]

    resultats = {}
    for cle in MODELES:
        print(f"Traduction avec {cle}...")
        resultats[cle] = traduire(cle, phrases)

    print(f"\nPhrases : {len(phrases)}  (appareil : {APPAREIL})")
    for cle, (trads, t_moyen) in resultats.items():
        ratio = [len(t) / len(p) for t, p in zip(trads, phrases)]
        print(f"{cle:8s} temps moyen : {t_moyen:.3f} s/phrase | "
              f"longueur EN/FR (caractères) : {statistics.mean(ratio):.2f}")

    with open(chemin_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["phrase_fr", "opus_mt", "nllb", "meilleur (a remplir)"])
        for i, p in enumerate(phrases):
            w.writerow([p, resultats["opus-mt"][0][i], resultats["nllb"][0][i], ""])
    print(f"\nDétail écrit dans {chemin_csv}")


if __name__ == "__main__":
    main(*sys.argv[1:3])