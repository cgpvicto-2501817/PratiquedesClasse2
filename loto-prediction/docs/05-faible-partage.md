# 05 — Optimiseur « faible partage » (étape 6)

**Ce que c'est :** un choix de numéros que peu de joueurs jouent, pour toucher un lot plus élevé *si* on gagne.
**Ce que ce n'est pas :** une prédiction. Chaque combinaison garde 1 chance sur 13 983 816 au gros lot.

## Données
`data/lots.csv` : nombre de gagnants et lot par catégorie pour **197 tirages** (2025-01-01 → 2026-12-02), LotteryGuru (source tierce). 4 tirages de la période n'ont pas pu être lus et sont absents.

## Modèle (`src/loto/popularite.py`)
Si un numéro est très joué, les tirages qui le contiennent font plus de gagnants. Le rapport
« gagnants à 3 numéros / gagnants à 2 numéros » élimine le volume de ventes (inconnu) et isole
la popularité des 6 numéros tirés. 49 popularités estimées par régression ridge.

## Validation (sur des tirages non vus par le modèle)
| Vérification | Résultat |
|---|---|
| Variation du rapport de gagnants expliquée (validation croisée, 10 blocs) | **56 %** |
| Lot du 4/6, tiers de tirages le moins / moyennement / le plus populaire | **106 $ / 81 $ / 63 $** |
| Lot du 5/6, mêmes tiers | 1 431 $ / 1 116 $ / 878 $ |
| Lot du 5/6+C, mêmes tiers | 149 632 $ / 136 306 $ / 99 802 $ |

Numéros les plus joués : 3, 7, 9, 8, 5, 4, 13, 31. Les moins joués : 48, 41, 38, 40, 37, 34, 39, 46.
C'est cohérent avec la littérature (dates de naissance, chiffres « chanceux »).

## Ce que le modèle ne montre PAS : le gros lot
Sur ces 197 tirages, il y a eu 67 billets gagnants au 6/6. Par tiers de popularité :
27 gagnants (6 tirages avec partage) dans le tiers le **moins** populaire, 22 (2) au milieu, 18 (0) dans le plus populaire.
C'est le sens inverse de ce qu'on attendrait, sur un échantillon trop petit pour conclure.
**Aucune preuve, donc, que ces numéros réduisent le partage du gros lot.** Le gain mesuré porte sur le 4/6, le 5/6 et le 5/6+C seulement.

## Gain en dollars (estimation du modèle)
| | Lot 4/6 attendu | Lot 5/6 attendu | Valeur espérée par ligne de 3 $ (4/6 + 5/6) |
|---|---|---|---|
| Lignes générées | ≈ 122 $ | ≈ 1 860 $ | ≈ 0,15 $ |
| Lignes au hasard | ≈ 82 $ | ≈ 1 100 $ | ≈ 0,10 $ |

Soit environ **5 cents de plus par ligne de 3 $**. Les valeurs « lignes générées » extrapolent un peu au-delà des tirages observés (lot 4/6 maximal observé : 139 $) ; elles sont probablement optimistes. L'espérance totale du billet reste largement négative.

## Générateur (`src/loto/generer.py`)
- tire au hasard parmi les 2 % de combinaisons les moins populaires ;
- écarte les numéros consécutifs et les suites régulières (hypothèse tirée de la littérature, **non mesurée ici**) ;
- limite les numéros communs entre lignes ;
- utilise le hasard du système : deux exécutions donnent des lignes différentes, pour que les utilisateurs de l'outil ne partagent pas entre eux.

```bash
PYTHONPATH=src python3 -m loto.generer --depuis 2026-12-06 --jours 30 --lignes 1
```

## Lignes produites le 2026-12-06 pour les 8 tirages des 30 jours suivants
| Tirage | Combinaison |
|---|---|
| mer. 2026-12-09 | 28 32 38 41 43 48 |
| sam. 2026-12-12 | 16 25 29 40 46 48 |
| mer. 2026-12-16 | 28 34 41 44 47 49 |
| sam. 2026-12-19 | 10 30 33 37 43 48 |
| mer. 2026-12-23 | 10 23 34 36 41 48 |
| sam. 2026-12-26 | 16 32 37 40 43 49 |
| mer. 2026-12-30 | 14 30 36 40 42 48 |
| sam. 2027-01-02 | 10 29 37 39 41 47 |

8 lignes, 24 $. Chance de gros lot sur l'ensemble : 1 sur 1 747 977. La date associée à chaque ligne est arbitraire : aucune ligne n'est « meilleure » pour un tirage donné.

## Limites
- 197 tirages seulement ; chaque numéro n'y apparaît qu'environ 24 fois.
- Modèle au premier ordre : popularité par numéro, pas par motif (dates complètes, dessins sur la grille).
- La popularité peut changer ; à réestimer avec des tirages récents.
- Si beaucoup de joueurs suivent la même logique, l'avantage disparaît.
