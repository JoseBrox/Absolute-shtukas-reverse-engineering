# Addendum 2 au PREREG_SIGNRESET (29 déc. 2026), écrit avant tout résultat

Le troisième lancement a aussi été arrêté sans sortie. La trace (faulthandler) montre la vraie cause : ma
routine de Smith en Python pur **boucle sans fin** sur certaines matrices jointes (défaut de mon code, non
vu par sa validation sur 200 petites matrices). Les lenteurs attribuées à S3 dans l'addendum 1 étaient un
mauvais diagnostic ; l'échantillonnage de l'addendum 1 est conservé quand même, puisqu'il est déjà écrit.

Changement : la forme de Smith est calculée par FLINT (`fmpz_mat.snf`, python-flint), validée contre sympy
sur 200 matrices. Le calcul de P̄ garde sa réduction entière maison (chemin indépendant de FLINT).
Énoncés, graine, cas et seuils inchangés. Aucune sortie de test n'a été lue à ce stade.
