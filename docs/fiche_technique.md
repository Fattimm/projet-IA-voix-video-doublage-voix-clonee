\# Fiche technique : doublage avec voix clonée (FR → EN)

Groupe 1 · Projet P4 · École du Code Sonatel Academy (ODC)



\## 1. Pipeline

Vidéo → ffmpeg (extraction) → Demucs (voix / fond) → faster-whisper large-v3 + VAD

(transcription) → MarianMT opus-mt-fr-en (traduction) → XTTS-v2 (voix clonée)

→ recalage des durées (ffmpeg atempo) → assemblage + mention « Voix générée par IA ».



\## 2. Choix d'outils justifiés

\- \*\*faster-whisper + VAD\*\* : le VAD évite que Whisper invente du texte pendant la musique ou le silence.

\- \*\*Demucs\*\* : sépare la voix du fond, pour réutiliser la musique et obtenir une voix de référence propre.

\- \*\*MarianMT opus-mt-fr-en\*\* : comparé à NLLB-200 (600M) sur 12 phrases, sur CPU.

&#x20; opus-mt : 0,70 s/phrase, longueur EN/FR 0,94. NLLB : 5,71 s/phrase, longueur 0,97.

&#x20; Nous gardons opus-mt : environ 8 fois plus rapide et phrases légèrement plus courtes,

&#x20; ce qui facilite le recalage. Qualité jugée à la main : \[À COMPLÉTER : x phrases pour opus-mt, y pour NLLB, z égales].

\- \*\*XTTS-v2\*\* : clonage de voix avec peu d'audio de référence. Licence CPML : usage non commercial uniquement.

\- \*\*Recalage\*\* : accélération limitée à ×1,3 pour garder une voix naturelle, jamais de ralentissement.



\## 3. Mesures obtenues

\- Écart de durée par segment (avant / après recalage) : \[À COMPLÉTER : sorties de eval/durations.py].

\- CER de la voix synthétique retranscrite : \[À COMPLÉTER : valeur de Fatoumata].

\- Ressemblance de la voix, notée à l'aveugle par 5 auditeurs : \[À COMPLÉTER : valeur d'Alassane].

\- Temps de calcul par étape : \[À COMPLÉTER : temps.json].



\## 4. Limites constatées

\- Comparaison de traduction faite sur 12 phrases et sur CPU : indicative, pas statistique.

\- La traduction anglaise est souvent plus longue que la phrase d'origine : accélération plafonnée

&#x20; à ×1,3, donc certains segments dépassent encore leur fenêtre.

\- Nombres, sigles et monnaie (« UCAD », « F CFA ») : \[À COMPLÉTER : résultat observé].

\- Hésitations (« euh ») : \[À COMPLÉTER : comportement observé].

\- Aucune synchronisation des lèvres.



\## 5. Éthique et licences

\- Seule la voix d'une personne ayant signé un consentement est clonée.

\- Toute vidéo produite porte la mention « Voix générée par IA ».

\- XTTS-v2 (CPML) et NLLB-200 (CC-BY-NC) : usage non commercial uniquement.

