"""Étape ⑦ : reconstruire la vidéo doublée.
Responsable : Alassane (écrit par Fatoumata le 29/11)
"""
import subprocess

MENTION = "Voix générée par IA"
VOLUME_FOND = 0.5  # le fond musical un peu plus bas que la voix


def assembler(chemin_video, segments, chemin_fond, chemin_sortie):
    """Place chaque phrase anglaise à son heure de début, ajoute le fond musical,
    remet le son sur l'image (ffmpeg) et affiche la mention « Voix générée par IA ».

    Renvoie : le chemin de la vidéo doublée.
    """
    commande = ["ffmpeg", "-y", "-loglevel", "error", "-i", chemin_video, "-i", chemin_fond]
    filtres = [f"[1:a]volume={VOLUME_FOND}[fond]"]
    pistes = ["[fond]"]
    for n, seg in enumerate(segments):
        commande += ["-i", seg["wav_en"]]
        retard = int(seg["debut"] * 1000)
        filtres.append(f"[{n + 2}:a]adelay={retard}:all=1[v{n}]")
        pistes.append(f"[v{n}]")
    filtres.append(f"{''.join(pistes)}amix=inputs={len(pistes)}:duration=first:normalize=0[son]")
    filtres.append(f"[0:v]drawtext=text='{MENTION}':fontcolor=white:fontsize=28"
                   f":box=1:boxcolor=black@0.5:x=20:y=h-60[image]")
    commande += ["-filter_complex", ";".join(filtres),
                 "-map", "[image]", "-map", "[son]",
                 "-c:v", "libx264", "-c:a", "aac", "-shortest", chemin_sortie]
    subprocess.run(commande, check=True)
    return chemin_sortie