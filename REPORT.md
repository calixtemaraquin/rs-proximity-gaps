# Rapport : valeurs exactes de l'erreur MCA pour de petits codes de Reed–Solomon

Ce rapport donne, pour chaque résultat, son degré de certitude : quels programmes l'ont obtenu et ce qui l'a vérifié. Les travaux antérieurs sont dans [PRIOR_ART.md](PRIOR_ART.md). Règle suivie : une valeur n'est dite « exacte » que si deux programmes exhaustifs écrits séparément la donnent ; tout le reste est rangé à part, avec son statut.

Les chiffres viennent de `results/SUMMARY.md` et des fichiers de `results/runs/` : 49 cases (p, n, k, w), dont 27 exactes, 10 obtenues par un seul programme, 11 bornes inférieures et 1 non calculée.

**Ce dépôt ne résout pas la question du prix.** Ses nombres portent sur des longueurs 8 et 16 et des corps d'au plus 193 éléments. Ils ne disent rien de la longueur 2^18 ni des corps de taille cryptographique.

## La quantité calculée

Soit p premier, L le sous-groupe multiplicatif d'ordre n de F_p, et RS[n, k] le code des évaluations sur L des polynômes de degré < k ; on pose r = n − k. Pour deux mots u0, u1 de F_p^n et un budget d'erreurs w, un défi γ ∈ F_p est **mauvais** s'il existe S ⊆ L, |S| ≥ n − w, tel que u0 + γ·u1 coïncide sur S avec un mot de code, alors que u0 et u1 ne coïncident pas tous les deux sur S avec des mots de code. B(p, n, k, w) est le maximum, sur toutes les paires (u0, u1), du nombre de défis mauvais. L'erreur MCA du code au rayon w/n vaut B/p (définition 4.3 d'Arnon, Boneh et Fenzi, ePrint 2026/680).

Seuls les budgets 1 ≤ w ≤ r − 1 sont calculés : à partir de w = r − 1 la valeur ne bouge plus.

## Ce qui existait déjà

- **Des valeurs exactes de cette quantité existent déjà.** Le dépôt github.com/przchojecki/rs-mca les donne pour onze codes jouets avec n = q − 1 et q ≤ 23 (PRIOR_ART.md, section 5). Nos programmes retrouvent ses 21 valeurs avec 1 ≤ w ≤ n − k − 1 : les 21 par `functionals` et `lines`, les 16 avec w ≤ 2 par `incidence` (`tests/test_literature.py`). Ce dépôt reproduit donc ces valeurs et étend le calcul à d'autres codes.
- **Aucun des codes calculés ici n'est dans cette table** : RS[8,4] sur le sous-groupe d'ordre 8 de F_p pour les huit nombres premiers p ≡ 1 mod 8 jusqu'à 193 ; RS[8,2] et RS[8,1] sur F_17 ; RS[16,8] sur F_17 et F_97.
- **L'extrémité w ≥ r − 1 est encadrée par un théorème.** Le théorème 4.3 de Jo (ePrint 2026/1432) donne ⌈Mp/(p + M − 1)⌉ ≤ B ≤ min(M, p) avec M = C(n, k + 1), et B = M dès que p > C(M, 2). Pour RS[16,8] à w = 7, M = 11 440 dépasse (p − 1)² et les deux bornes coïncident : B = 17 sur F_17 et B = 97 sur F_97. Ces deux cases sont une conséquence du théorème, pas un résultat de ce dépôt.
- **Ce qui n'a pas été trouvé ailleurs**, dans les sources lues pour PRIOR_ART.md et en dehors des valeurs que fixe le théorème de Jo : un maximum exact pour un code sur un sous-groupe propre (n < q − 1), pour n = 8, ou pour un corps de plus de 23 éléments. Une exception : RS[8,4] sur F_17 à w = 3. Le recensement « sparse-layer census » du dépôt rs-mca, repris d'un dépôt externe, contient une paire de mots sur le sous-groupe d'ordre 8 de F_17, avec k = 4 et au rayon 3, dont les 17 défis sont mauvais (PRIOR_ART.md, section 5). Comme B ≤ p, cette paire donnait déjà B = 17 : cette case n'est pas nouvelle. Les sources non lues peuvent contenir d'autres valeurs.

## Résultats et certitude

La colonne « Programmes exhaustifs » dit lesquels ont donné la valeur. Les intervalles prouvés, case par case, sont dans les tables du [README](README.md) et dans `results/SUMMARY.md`.

Chaque case calculée a aussi une paire de mots témoin, revérifiée par `verify/check.py` ; aucune n'est rejetée.

| Cases | B | Programmes exhaustifs | Statut |
|---|---|---|---|
| RS[8,4], w = 1, p = 17 à 193 (8 cases) | 2 | `functionals` et `incidence` partout ; `lines` pour p ≤ 113 | `exact` |
| RS[8,4], w = 2, p = 17 | 7 | `lines`, `functionals`, `incidence` | `exact` |
| RS[8,4], w = 2, p = 41 à 193 (7 cases) | 6 | `functionals` et `incidence` partout ; `lines` pour p ≤ 113 | `exact` |
| RS[8,4], w = 3, p = 17 | 17 | `lines`, `functionals`, `incidence` | `exact` |
| RS[8,4], w = 3, p = 41, 73, 89, 97, 113 | 41, 54, 56, 56, 56 | `lines` et `functionals` | `exact` |
| RS[8,4], w = 3, p = 137, 193 | 56, 56 | `functionals` seul | `exact (1 program)` |
| RS[8,2], F_17, w = 1, 2, 3 | 2, 3, 8 | `lines`, `functionals`, `incidence` | `exact` |
| RS[8,2], F_17, w = 4, 5 | 13, 17 | `lines` et `functionals` | `exact` |
| RS[8,1], F_17, w = 1, 2, 3 | 2, 3, 4 | `incidence` seul | `exact (1 program)` |
| RS[8,1], F_17, w = 4 | non calculé | aucun (calcul différé) | `not computed` |
| RS[8,1], F_17, w = 5 | ≥ 10 | aucun ; recherche heuristique | `≥ B` |
| RS[8,1], F_17, w = 6 | ≥ 17, donc 17 | aucun ; recherche heuristique | `≥ B` |
| RS[16,8], F_17, w = 1, 2, 3 | 2, 3, 5 | `incidence` seul | `exact (1 program)` |
| RS[16,8], F_17, w = 4 | ≥ 7 | aucun ; recherche heuristique | `≥ B` |
| RS[16,8], F_17, w = 5, 6 | ≥ 17, donc 17 | aucun ; recherche heuristique | `≥ B` |
| RS[16,8], F_17, w = 7 | 17 (théorème de Jo) | aucun ; l'heuristique retrouve 17 | `≥ B` |
| RS[16,8], F_97, w = 1, 2 | 2, 3 | `incidence` seul | `exact (1 program)` |
| RS[16,8], F_97, w = 3, 4, 5, 6 | ≥ 4, ≥ 6, ≥ 12, ≥ 74 | aucun ; recherche heuristique | `≥ B` |
| RS[16,8], F_97, w = 7 | 97 (théorème de Jo) | aucun ; l'heuristique retrouve 97 | `≥ B` |

### Ce que « exact » veut dire ici

Une case est `exact` quand trois conditions sont réunies : au moins deux programmes exhaustifs écrits séparément donnent le même maximum ; chaque paire de mots enregistrée passe le vérificateur indépendant `verify/check.py` ; les contrôles passent, c'est-à-dire que la valeur est dans l'intervalle prouvé (`search/bounds.py`) et que B ne décroît pas quand w augmente.

Deux programmes ne veut pas toujours dire deux méthodes. `lines` et `functionals` sont deux programmes pour la même méthode : ils énumèrent la même famille de droites, réduite par les mêmes symétries (multiplication par un scalaire, rotation cyclique du domaine), et ne diffèrent que par la façon de compter les défis mauvais d'une droite. `incidence` est l'autre méthode : il énumère des paires d'ensembles de positions. Sur les 27 cases `exact`, 20 sont confirmées par les deux méthodes et 7 par les deux programmes de droites seulement : RS[8,4] à w = 3 pour p = 41, 73, 89, 97, 113, et RS[8,2] à w = 4 et 5.

Sur quoi repose chaque valeur :

- **Le vérificateur certifie une borne inférieure.** `verify/check.py` n'utilise que la bibliothèque standard et ne partage aucun code avec `search/`. Il applique la définition aux mots, pas aux syndromes. Il certifie que la paire enregistrée a exactement les défis mauvais annoncés, donc que B est au moins la valeur.
- **Quand la valeur est égale à la borne supérieure `hi` de son intervalle prouvé, la recherche exhaustive n'est pas nécessaire.** La paire vérifiée donne B ≥ valeur et le théorème cité donne B ≤ valeur, à condition que la borne citée soit vraie telle qu'elle est utilisée ici. C'est le cas de 25 des 37 cases qui ont une valeur exhaustive : 17 des 27 cases `exact` et 8 des 10 cases `exact (1 program)`. La borne est, selon la case :
  - hi = w + 1, les 16 cases avec 3w ≤ r : théorème 4.8 de la synthèse sous sa forme stricte. Sa source d'origine n'a pas été lue, et la synthèse l'imprime avec une condition qui échoue à l'égalité (voir plus bas) : la forme stricte est admise. Ces 16 valeurs sont aussi trouvées par la recherche exhaustive, et par les deux méthodes pour les 10 cases `exact`.
  - hi = p, 3 cases (RS[8,4] à w = 3 pour p = 17 et 41, RS[8,2] à w = 5) : trivial, un défi est un élément du corps.
  - hi = n, 1 case (RS[8,2] à w = 3) : théorème 4.9, point 1, de la synthèse (borne du décodage unique), que la synthèse reprend d'un article non lu.
  - hi = 56 = C(8, 5), 5 cases (RS[8,4] à w = 3 pour p = 89 à 193) : théorèmes 4.2 et 4.3 de Jo.
- **Quand la valeur est strictement sous `hi`, elle repose sur la recherche exhaustive.** Le vérificateur ne certifie pas qu'aucune paire ne fait mieux : cela repose sur les programmes. Il y a 12 cases de ce type :
  - RS[8,4] à w = 2 pour les huit nombres premiers (7 pour p = 17, puis 6, contre 8) : les deux méthodes, avec trois programmes pour p ≤ 113, et `functionals` avec `incidence` pour p = 137 et 193.
  - RS[8,4] à w = 3 pour p = 73 (54 contre 56) et RS[8,2] à w = 4 (13 contre 17) : `lines` et `functionals` seulement, donc une seule méthode. Leur accord ne contrôle pas l'énumération qu'ils partagent.
  - RS[8,1] à w = 3 (4 contre 7) et RS[16,8] sur F_17 à w = 3 (5 contre 13) : `incidence` seul, statut `exact (1 program)`.
- **En résumé.** Sur les sept cases confirmées par les deux programmes de droites seulement, cinq valent leur borne supérieure et deux reposent sur l'énumération commune. Sur les dix cases à un seul programme, huit valent leur borne supérieure et deux reposent sur ce seul programme.
- **Il n'y a pas d'objet de preuve formel.** Les programmes exhaustifs sont du code C, testé les uns contre les autres, contre l'énumération directe de toutes les paires sur quatre codes minuscules, et contre les 21 valeurs publiées.

### Confirmé une seule fois

Dix cases n'ont qu'un programme exhaustif (`exact (1 program)`). Elles ne sont pas annoncées comme exactes.

- RS[8,1] et RS[16,8] : seul `incidence` atteint ces codes. La méthode par droites doit énumérer environ p^(2r−3)/n droites, ce qui est hors de portée pour r = 7 et r = 8. Ces cases ne peuvent pas avoir de seconde confirmation dans cette version.
- RS[8,4] à w = 3 pour p = 137 et 193 : `functionals` seul. La confirmation par `lines` fait partie des calculs différés (voir « Limites »).

### Bornes inférieures

Onze cases n'ont qu'une recherche heuristique (`search/lower.py`) : elle construit des droites passant par des points de plusieurs V_T, puis perturbe la meilleure, pendant 600 s. Le nombre affiché est une borne inférieure, attestée par une paire vérifiée. Il ne dit rien de plus, sauf dans le cas suivant.

**Une borne inférieure qui atteint la borne supérieure prouvée donne la valeur.** Pour RS[8,1] sur F_17 à w = 6, l'heuristique trouve une paire dont les 17 défis sont mauvais. Comme B ≤ p, on a B = 17. Il en va de même pour RS[16,8] sur F_17 à w = 5 et w = 6. Ces cases gardent le statut `≥ B` : aucun programme exhaustif n'y a tourné, et la valeur repose sur la paire vérifiée et sur la borne B ≤ p. Elles ne sont pas « exactes » au sens de la certification ci-dessus.

## Dépendance en p pour RS[8,4]

| p | w = 1 | w = 2 | w = 3 | encadrement de Jo à w = 3 |
|---|---|---|---|---|
| 17 | 2 | 7 | 17 | 14 à 17 |
| 41 | 2 | 6 | 41 | 24 à 41 |
| 73 | 2 | 6 | 54 | 32 à 56 |
| 89 | 2 | 6 | 56 | 35 à 56 |
| 97 | 2 | 6 | 56 | 36 à 56 |
| 113 | 2 | 6 | 56 | 38 à 56 |
| 137 | 2 | 6 | 56 | 40 à 56 |
| 193 | 2 | 6 | 56 | 44 à 56 |

- **w = 1.** B = 2 pour tout p : c'est la borne prouvée w + 1.
- **w = 2.** B = 7 pour p = 17, puis B = 6 pour les sept nombres premiers de 41 à 193. La borne prouvée est n = 8 (décodage unique) ; elle n'est pas atteinte.
- **w = 3, ce qui est prouvé.** M = C(8, 5) = 56 est un plafond prouvé : B ≤ min(56, p). Le théorème de Jo ne donne la valeur 56 que pour p > C(56, 2) = 1540. Les huit nombres premiers calculés sont sous ce seuil : pour chacun, le théorème ne donne qu'un intervalle.
- **w = 3, ce qui est calculé.** B = p pour p = 17 et 41 ; pour p = 17, une paire publiée donnait déjà cette valeur (voir « Ce qui existait déjà »). B = 54 pour p = 73, soit deux de moins que le plafond. B = 56 pour les cinq nombres premiers de 89 à 193. Chaque valeur est dans l'intervalle de Jo, aucune n'en découle. Les valeurs pour p = 137 et 193 ne viennent que d'un programme.
- **Ce que cela ne dit pas.** Aucun nombre premier entre 193 et 1540 n'a été calculé. On n'affirme donc pas que B = 56 pour tout p ≥ 89, ni que B = 6 à w = 2 pour tout p ≥ 41 : ce sont des observations sur huit corps.

## Comparaison avec les bornes connues

Les bornes sont celles de PRIOR_ART.md, sections 2 à 4, reprises dans `search/bounds.py`. Aucune valeur calculée ne sort de son intervalle prouvé.

- **Petits budgets, 3w ≤ r : B ≤ w + 1.** Dans les 16 cases concernées, B = w + 1 : la borne est atteinte.
- **Décodage unique, 2w ≤ r : B ≤ n.** La borne est atteinte par RS[8,2] sur F_17 à w = 3 (B = 8). Elle ne l'est pas par RS[8,4] à w = 2 (7, puis 6, contre 8).
- **Entre le tiers et la moitié de la distance minimale, (r + 1)/3 ≤ w < r/2 : B ≤ max{⌊n(r − w)/(w(r − 2w))⌋, w + 1}** (théorème 4.9, point 2, et remarque 4.10 de la synthèse ; PRIOR_ART.md, section 2). Parmi les cases de la campagne, cette borne ne s'applique qu'à w = 3 pour RS[8,1], où elle donne 10 et reste au-dessus de la borne 7 de Jo, et pour RS[16,8], où elle donne 13 au lieu de 16. Pour RS[16,8] les valeurs obtenues sont en dessous : 5 sur F_17, et au moins 4 sur F_97.
- **Borne inférieure générale, B ≥ min(w, p)** (lemme 4.16 de la synthèse). Toutes les valeurs et toutes les bornes obtenues sont strictement au-dessus.
- **Extrémité w = r − 1** (théorème de Jo). Pour p = 17 et 41, toutes les cases d'extrémité valent p : RS[8,4] (17 et 41), RS[8,2] (17), RS[8,1] (17), RS[16,8] (17, par le théorème). Pour RS[8,4], la borne supérieure min(56, p) est atteinte partout sauf à p = 73.
- **Borne inférieure explicite du lemme C.1 de la synthèse** (PRIOR_ART.md, section 4). Elle donne 4 pour RS[8,4] à w = 2 ; à w = 3, elle donne 16 pour p = 17 et 40 pour p = 41, 73, 113. Les maxima calculés sont au-dessus : 7 ou 6, puis 17, 41, 54, 56.
- **Bornes asymptotiques** (jusqu'au rayon de Johnson et au-delà). Elles ne disent rien pour n ≤ 16 et p ≤ 193 (PRIOR_ART.md, section 2) : il n'y a rien à comparer.

### Remarque sur le théorème 4.8 de la synthèse

La synthèse d'Arnon, Boneh et Fenzi imprime la borne ε_mca ≤ (δn + 1)/|F| pour tout code linéaire, sous la condition δ ≤ δ_min/3 (théorème 4.8, repris d'Ames, Hazay, Ishai et Venkitasubramaniam). Pour un budget entier, cela se lit B ≤ w + 1 dès que 3w ≤ r + 1. À l'égalité 3w = r + 1, l'énoncé tel qu'il est imprimé ne tient pas :

- RS[4,2] sur F_5 a δ_min = 3/4 et, pour δ = 1/4, B = 4 > 2. Cela vient de l'énumération des 5^8 paires de mots, directement sur la définition (`verify/check.py`, `tests/test_bounds.py`).
- Trois lignes de la table de rs-mca montrent la même chose : B = 10, 12, 16 à w = 1 pour RS[10,8] sur F_11, RS[12,10] sur F_13 et RS[16,14] sur F_17.
- Dans cette campagne, RS[16,8] sur F_17 à w = 3 a r = 8 et δ = 3/16 = δ_min/3. Une paire enregistrée a 5 défis mauvais, 0, 1, 7, 14 et 15, au-dessus de w + 1 = 4. Elle passe le vérificateur indépendant (`results/runs/rs16-8_p17_w3_incidence.json`).

Avec la condition stricte 3w ≤ r, la borne s'accorde avec toutes les valeurs dont on dispose, et `search/bounds.py` ne l'utilise que sous cette forme.

C'est une remarque sur l'énoncé tel qu'il est imprimé dans la synthèse. L'article d'origine n'a pas été lu : on ne dit rien de son propre énoncé.

## Ce qui reste ouvert

- La question du prix, entière. Rien ici ne s'en approche.
- Les cases sans valeur : RS[8,1] sur F_17 à w = 4 (non calculée) et à w = 5 (≥ 10, intervalle prouvé de 5 à 14) ; RS[16,8] sur F_17 à w = 4 (≥ 7, au plus 16) ; RS[16,8] sur F_97 à w = 3, 4, 5, 6 (≥ 4, 6, 12, 74, contre au plus 13, 16, 97, 97).
- Les dix cases confirmées une seule fois.
- RS[8,4] à w = 3 pour les nombres premiers entre 193 et 1540 : la valeur 56 n'y est ni calculée ni prouvée.
- RS[8,4] à w = 2 : pourquoi 7 pour p = 17 et 6 ensuite, et si 6 est la valeur pour tout p ≥ 41. Aucune preuve ici.
- Le statut de l'énoncé d'origine du théorème 4.8 (source non lue).

## Limites

- **Petits corps, petites longueurs.** Corps premiers p ≤ 193, n ≤ 16, domaine égal au sous-groupe lui-même, droites u0 + γ·u1 seulement. Dans toutes les cases B ≤ p ≤ 193, alors qu'une erreur de 2^-128 demande un corps d'au moins 2^128 éléments : aucun de ces nombres ne se transporte à cette échelle.
- **Pas de preuve formelle.** L'exhaustivité repose sur du code C et sur l'accord de deux programmes.
- **Indépendance partielle de `lines` et `functionals`.** Ce sont deux programmes pour une même méthode : écrits séparément, ils comptent les défis mauvais d'une droite de deux façons différentes, mais ils énumèrent la même famille réduite de droites. Là où ils sont les deux seules confirmations (RS[8,4] à w = 3 pour p = 41 à 113, et RS[8,2] à w = 4 et 5), leur accord ne contrôle pas la réduction par symétries elle-même. Deux de ces sept cases en dépendent, celles dont la valeur est sous la borne supérieure prouvée : RS[8,4] à w = 3 pour p = 73, et RS[8,2] à w = 4. Cette réduction est contrôlée ailleurs : par `incidence`, qui énumère autrement, sur les cases où il tourne ; par la référence numpy avec la symétrie de rotation désactivée (RS[8,4] sur F_17) ; par l'énumération directe sur quatre codes minuscules.
- **Un seul programme exhaustif pour RS[8,1] et RS[16,8].**
- **Cinq calculs différés**, faute d'accès à la seconde machine : `lines` pour RS[8,4] à p = 137 (w = 1, 2, 3) et à p = 193 (w = 3), et `incidence` pour RS[8,1] sur F_17 à w = 4. Ils ne sont pas encore lancés ; leurs résultats seront ajoutés dans une prochaine mise à jour. En attendant, RS[8,4] à w = 3 reste `exact (1 program)` pour p = 137 et 193, et RS[8,1] à w = 4 est `not computed`. Pour p = 137 à w = 1 et 2, deux autres programmes concordent déjà ; il ne manque qu'une troisième confirmation.
- **Bornes inférieures faibles sur RS[16,8].** En 600 s l'heuristique n'y examine que 4000 à 95 000 droites environ (champ `lines` des fichiers). Ces bornes peuvent être loin de la vraie valeur.
- **Reproductibilité.** L'heuristique est limitée par le temps : une autre machine peut rendre une autre paire et une autre borne. Un programme exhaustif peut aussi enregistrer une paire différente d'une exécution à l'autre (les égalités entre droites sont départagées par l'ordonnancement des threads) ; le maximum ne change pas.
- **Sources non lues.** L'antériorité n'est vérifiée que dans les sources listées dans PRIOR_ART.md ; sa section « Not verified » dit ce qui n'a pas été lu.
- **Machine.** Tout a tourné sur un portable (Intel Core Ultra 5 125U, 16 Go, Debian 13, gcc 14.2 avec OpenMP, 12 threads). Les 91 exécutions totalisent environ 14 heures (somme des champs `seconds` des fichiers, 50 367 s) ; la plus longue, `incidence` pour RS[16,8] sur F_17 à w = 3, a pris 5382 s. Ces durées sont indicatives : le portable a été mis en veille pendant certaines exécutions.

## Pistes

- Lancer les cinq calculs différés.
- Écrire un second programme exhaustif pour RS[8,1] et RS[16,8] aux petits budgets.
- Chercher une preuve des valeurs observées pour RS[8,4] : 6 à w = 2 pour p ≥ 41, et 56 à w = 3 bien avant le seuil 1540. Un calcul algébrique des valeurs « grand corps » est l'extension naturelle.
- Calculer RS[8,4] à w = 3 pour des nombres premiers entre 193 et 1540.
- Réécrire en C le comptage de l'heuristique, pour resserrer les bornes inférieures sur RS[16,8].
- Lire l'article d'origine du théorème 4.8.
- Ajouter comme contrôle l'identité de comptage des orbites (lemme de Burnside) pour la famille de droites que partagent les deux programmes de droites.
