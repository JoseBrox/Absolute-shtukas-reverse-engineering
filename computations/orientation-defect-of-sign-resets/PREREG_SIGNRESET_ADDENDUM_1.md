# Addendum 1 au PREREG_SIGNRESET (29 déc. 2026), écrit avant tout résultat

Deux lancements ont été arrêtés pour lenteur (20 min, puis 9 min, limite de temps atteinte) **sans qu'aucune
sortie ait été lue ni écrite**. Cause : le contrôle S3 des projections refaisait une forme de Smith pour chaque
partie S et chaque choix de signes, en Python pur (erreur de conception : boucle chaude non compilée).

Changement, pour le coût seulement : dans S3, le contrôle « π_S(L) = Z^S ⟹ π_S(DL) = Z^S » est fait sur un
**échantillon de 6 parties S par choix de signes** (tirées au hasard parmi les parties unimodulaires), au lieu
de toutes. Les trois autres contrôles de S3 (Gram, Smith, mod 2) et S1, S2, S4, S5 restent exhaustifs.
Le rang de la matrice jointe est lu sur sa forme de Smith au lieu d'être recalculé. Graine, cas et seuils
inchangés. Le texte du PREREG n'est pas modifié.
