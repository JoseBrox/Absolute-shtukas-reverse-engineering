# RESULT — Défaut d'orientation d'un changement de signes (29 déc. 2026)

- Pré-enregistrement : `PREREG_SIGNRESET.md` (sha256 9bd953bf…), plus deux addenda datés écrits avant tout résultat.
- Producteur : Claude (Fable 5.2). **Tour non aveugle** : les énoncés étaient démontrés à la main avant le test. Aucun palier ; vérificateur d'une autre famille dû.
- Script : `signreset_test.py`. Sortie : `RESULT_SIGNRESET.json`. Durée du lancement final : 9 s.

## Verdicts

| Prédiction figée | Verdict | Détail |
|---|---|---|
| **S1** Smith([A \| DA]) = (1^m, 2·Smith(P̄)) | tenue | 400 réseaux primitifs, 18 952 choix de signes, 0 contradiction. 17 018 défauts non triviaux ; le plus grand facteur s vaut 2 193 360 |
| **S2** DL = L ⟺ P̄ = 0 ⟺ réunion de composantes du matroïde | tenue | 0 contradiction ; 1 934 changements inoffensifs |
| **S3** aveuglements (Gram, Smith, mod 2, projections unimodulaires) | tenue | 0 contradiction ; projections contrôlées sur un échantillon de 6 parties par choix de signes (addendum 1) |
| **S4** rangées circuit, n = 3 à 6 | tenue | projections sur n−1 bras toutes unimodulaires, matroïde connexe, Smith jointe (1^{n−1}, 2) pour tout D ≠ ±1 |
| **S5** longueurs sur Z/2^d | tenue | 8 952 comptages par énumération brute, d = 1, 2, 3, 0 écart |

Validation de l'outil : FLINT contre sympy sur 200 matrices, 0 écart.

## Ce que le test a appris en plus

Le défaut n'est pas toujours une puissance de 2 : il vaut 2·s, et s peut porter n'importe quel premier (jusqu'à 2 193 360 ici). Dans l'exemple amont et dans les rangées circuit, s = 1, donc le défaut est purement 2-adique. Sur une rangée générale, un changement de signes peut donc se voir aussi à des premiers impairs, avec multiplicité.

## Contrôles négatifs (réseau non primitif)

- L = ⟨(1,1), (1,−1)⟩ : DL = L alors que PL ⊄ L. L'équivalence « DL = L ⟺ P̄ = 0 » est fausse sans l'hypothèse primitive.
- L = ⟨(1,1), (0,4)⟩ : la coordonnée changée est une composante du matroïde, et pourtant DL ≠ L (Smith jointe (1, 2) contre (1, 4)). Le critère du matroïde est faux sans l'hypothèse primitive.

Ces deux contrôles explicites ont été ajoutés **après** le lancement : le contrôle codé au départ n'enregistrait que DL = L pour le premier réseau, ce qui ne suffisait pas à dire quelle équivalence échoue.

## Incidents, consignés tels quels

1. Trois lancements arrêtés sans sortie (20 min, 9 min, 9 min).
2. Premier diagnostic faux : j'ai attribué la lenteur au contrôle S3 (addendum 1).
3. Vraie cause, trouvée par une trace d'exécution : ma routine de Smith en Python pur bouclait sans fin sur certaines matrices. Sa validation sur 200 petites matrices ne l'avait pas vu. Remplacée par FLINT (addendum 2).
4. Leçon : valider un outil maison sur des entrées de la taille et de la forme réellement utilisées, et prendre l'outil compilé existant d'abord.
