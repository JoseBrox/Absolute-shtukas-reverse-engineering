# PREREG — Défaut d'orientation d'un changement de signes sur un réseau primitif (29 déc. 2026)

Producteur : Claude (Fable 5.2). Contexte : rétro-PR candidate pour JoseBrox/Absolute-shtukas-reverse-engineering,
généralisation de la section « sign-reset controls » de
`research/intrinsic-comparison/sixteen-letter-controlled-cycle-obstruction.md` (commit amont lu le 29 déc.).
**Tour non aveugle** : les énoncés ci-dessous ont été démontrés à la main avant ce gel ; le test numérique
est un contrôle de la démonstration, pas une découverte. Aucun palier. Littérature amont consultée par grep
(« matroid », « sign reset », « two-orientations ») : pas d'énoncé général trouvé ; recherche courte.

## Cadre
L ⊂ Z^n réseau primitif (saturé) de rang m, image d'une matrice A (n×m). D = diag(±1) = 1 − 2P, où P est la
projection sur les coordonnées de signe −1 (ensemble N). Z^n/L est libre ; P induit P̄ : L → Z^n/L.

## Prédictions figées
- **S1 (invariant complet).** Smith([A | DA]) = (1^m, 2 s_1, …, 2 s_k), où (s_1 | … | s_k) est la forme de
  Smith de P̄ et k son rang. En particulier rang(L + DL) = m + k.
- **S2 (changements inoffensifs).** DL = L ⟺ P̄ = 0 ⟺ N est une réunion de composantes connexes du matroïde
  des lignes de A (sur Q). Le groupe des D inoffensifs est (Z/2)^c, c = nombre de composantes ; le groupe des
  classes d'orientation est (Z/2)^{n−c}.
- **S3 (aveuglements).** Pour tout D : AᵀA = (DA)ᵀ(DA) ; Smith(A) = Smith(DA) ; A ≡ DA (mod 2) ; et pour toute
  partie S telle que π_S(L) = Z^S, π_S(L) = π_S(DL).
- **S4 (rangée circuit).** Pour L_n = {(x_1,…,x_{n−1}, x_1+…+x_{n−1})}, n = 3…6 : toute projection sur n−1
  coordonnées vaut Z^{n−1} ; c = 1 ; pour tout D ≠ ±1, Smith([A | DA]) = (1^{n−1}, 2). Pour n = 3 on retrouve
  le (1^{2r}, 2^r) amont avec r = 1.
- **S5 (longueurs).** Sur Z/2^d, |im [A | DA]| = 2^ℓ avec ℓ = (m+k)d − Σ_i min(d, 1 + v_2(s_i)) ; vérifié par
  énumération brute pour d ∈ {1,2,3} sur les petits cas (2m ≤ 6).

## Test
400 réseaux primitifs aléatoires, n ∈ {3,…,7}, graine 20261229 : 200 « denses » (m premières colonnes d'une
matrice unimodulaire aléatoire) et 200 « à blocs » (sommes directes de 2 ou 3 réseaux primitifs, coordonnées
permutées, parfois une coordonnée nulle) ; tous les 2^n choix de D. P̄ calculé par une réduction entière
maison (U unimodulaire, UA = [H ; 0]), indépendante de la routine de Smith utilisée pour [A | DA].
Composantes du matroïde calculées par circuits fondamentaux sur Q.
**Une seule contradiction réfute l'énoncé concerné.** Contrôle négatif : pour un L non primitif
(L = ⟨(1,1),(1,−1)⟩), S2 doit échouer (DL = L sans scission) — sinon le test ne voit rien.
