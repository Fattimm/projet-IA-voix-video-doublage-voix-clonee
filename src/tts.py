"""Étape ⑤ : lire chaque phrase anglaise avec la voix clonée (XTTS-v2).
Responsable : Alassane (écrit par Fatoumata le 29/11)
"""
import os

os.environ["COQUI_TOS_AGREED"] = "1"  # accepte la licence non commerciale de XTTS

import torch
from TTS.api import TTS

from src.align import duree_audio

VOIX_NEUTRE = "Ana Florence"  # voix fournie par XTTS, utilisée sans consentement
_modele = None


def _charger():
    """Charge XTTS une seule fois (c'est long), puis le réutilise."""
    global _modele
    if _modele is None:
        appareil = "cuda" if torch.cuda.is_available() else "cpu"
        _modele = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(appareil)
    return _modele


def synthetiser(texte_en, chemin_voix_reference, duree_cible, chemin_sortie, nb_essais=3):
    """Lit texte_en avec la voix de la personne, ou avec la voix neutre si pas de référence.
    Génère nb_essais versions et garde celle dont la durée est la plus proche de duree_cible.

    Renvoie : le chemin du fichier .wav gardé.
    """
    modele = _charger()
    base = os.path.splitext(chemin_sortie)[0]
    meilleur, meilleur_ecart = None, None
    for k in range(nb_essais):
        essai = f"{base}_essai{k}.wav"
        if chemin_voix_reference:
            modele.tts_to_file(text=texte_en, speaker_wav=chemin_voix_reference,
                               language="en", file_path=essai)
        else:
            modele.tts_to_file(text=texte_en, speaker=VOIX_NEUTRE,
                               language="en", file_path=essai)
        ecart = abs(duree_audio(essai) - duree_cible)
        if meilleur is None or ecart < meilleur_ecart:
            meilleur, meilleur_ecart = essai, ecart
    os.replace(meilleur, chemin_sortie)
    return chemin_sortie