# 06 — Rapport final (étape 8)

Date : 2026-12-06

## Décision
**Arrêt (no-go) pour la prédiction des numéros.** Les deux critères d'arrêt fixés dans `docs/01-faisabilite.md` sont atteints sur les vrais tirages : l'uniformité n'est pas rejetée, et aucune stratégie ne bat le hasard après correction pour tests multiples.

**Maintien, comme outil accessoire, du générateur « faible partage »** : il ne change pas la probabilité de gagner, mais augmente de façon mesurée le montant des lots 4/6 et 5/6.

## Question posée
Peut-on prédire les numéros du Lotto 6/49 mieux que le hasard ?

## Réponse
Non, d'après toutes les vérifications faites. Rien dans 1 870 tirages ne distingue le 6/49 d'un tirage aléatoire sans mémoire.

## Les preuves
| # | Vérification | Données | Résultat | Détail |
|---|---|---|---|---|
| 1 | Les 49 numéros sortent-ils aussi souvent ? | 1 870 tirages, 2009–2026 | Oui : khi carré 41,7 pour 48 ddl, p = 0,73 | README |
| 2 | Même chose avant / depuis le 2019-05-14 | 1 081 / 789 tirages | Oui : p = 0,92 / 0,98 | README |
| 3 | Cinq stratégies battent-elles le hasard ? (chauds, en retard, fréquence, impopulaires, hasard) | 1 820 tirages évalués | Non : 0,71 à 0,74 bon numéro par ligne contre 0,735 attendu ; p corrigé ≥ 0,97 | README |
| 4 | Un tirage dépend-il des précédents ? | 21 tests, 5 000 simulations chacun | Non : plus petit p corrigé = 0,10 | `docs/04` |
| 5 | Apprendre sur des tirages simulés aide-t-il ? | 5 millions d'apprentissage, 5 millions de test | Non : 0,7350 contre 0,7347 | `simuler.py` |

Correction du 2026-12-28 : les lignes 1 et 2 utilisaient un khi carré non corrigé pour le tirage sans remise (test trop indulgent). Valeurs corrigées sur 1 877 tirages : 46,1 pour 48 ddl, p = 0,55 ; avant / depuis le 2019-05-14 : p = 0,82 / 0,96. La réponse reste « oui ». Détail : `docs/09-optimisation-chances.md`, section 6.1.

Les outils de mesure ont été validés sur des loteries truquées simulées : un biais de fréquence est détecté (z = 9,4), et une mémoire de +20 % d'un tirage au suivant est détectée 20 fois sur 20. Leur silence sur les vrais tirages a donc du poids.

## Ce qui est mesurable : le montant, pas les numéros
| Constat (197 tirages, 2025–2026) | Valeur |
|---|---|
| Part des variations du nombre de gagnants expliquée par la popularité des numéros, hors échantillon | 56 % |
| Lot du 4/6 selon que les numéros tirés sont peu / très joués | 106 $ / 63 $ |
| Lot du 5/6, idem | 1 431 $ / 878 $ |
| Gain espéré des lignes générées | ≈ +5 cents par ligne de 3 $ (estimation probablement optimiste) |
| Effet sur le partage du gros lot | **non démontré** (27 gagnants contre 18, dans le sens inverse de l'attendu, échantillon trop petit) |

## Ce que donnent 8 lignes par mois (simulation de 10 millions de mois)
| Résultat | Fréquence |
|---|---|
| Gros lot 6/6 | 1 mois sur 1 666 667 (attendu : 1 sur 1 747 977) |
| 5/6 | 1 mois sur 6 812 |
| 4/6 | 1 mois sur 129 |
| 3/6 (10 $) | 1 mois sur 7 |

## Limites de cette étude
- **Source des données non officielle** (LotteryExtreme, recoupée sur 201 tirages avec LotteryGuru). Aucun export officiel gratuit n'a été trouvé.
- **Rien avant 2009**, alors que le jeu existe depuis 1982.
- **Numéro complémentaire** testé à l'étape 7 seulement pour l'uniformité (rien d'anormal).
- **Date du passage à un générateur aléatoire (2019-05-14)** confirmée par Wikipédia et un article de presse de 2019, sans déclaration officielle trouvée.
- **Puissance mesurée pour deux formes de biais seulement** (fréquence inégale, mémoire d'un tirage au suivant). Un défaut d'une autre nature pourrait échapper aux tests.
- **Modèle de popularité** : 197 tirages, popularité par numéro et non par motif ; 4 tirages de la période illisibles.

## État du plan
| # | Étape | Statut |
|---|---|---|
| 0 | Banc d'essai et contrôles | Fait |
| 1 | Collecte des tirages | Fait (source tierce) |
| 2 | Vérification des références de `docs/02` | Fait après ce rapport, sur résumés et notices ; 4 points non vérifiés |
| 3 | Tests d'indépendance | Fait |
| 4 | Évaluation des stratégies | Fait |
| 5 | Stratégies nouvelles | Non fait : sans objet, aucun signal à exploiter |
| 6 | Optimiseur « faible partage » | Fait |
| 7 | Tests de qualité du générateur (type NIST) | Fait après ce rapport (`docs/08`) : aucun défaut établi ; une anomalie sur 45 tests, non reproduite sur le Lotto Max |
| 8 | Rapport final | Fait (ce document) |

## Recommandations
1. **Ne pas investir davantage dans la prédiction.** Aucun résultat ne le justifie.
2. Toutes les étapes sont traitées. Suite facultative : refaire dans un an le test « même date du calendrier » (`docs/08`).
3. Pour jouer quand même : budget fixe, considéré comme un divertissement ; les lignes du générateur ne coûtent rien de plus et paient un peu mieux au 4/6 et au 5/6.
4. Réestimer la popularité des numéros avec des tirages récents avant de réutiliser le générateur dans plusieurs mois.

## Reproduire
```bash
cd loto-prediction && export PYTHONPATH=src
python3 -m unittest discover -s tests                                  # 11 tests
python3 -m loto.cli --csv data/tirages.csv                             # preuves 1 et 3
python3 -m loto.independence --csv data/tirages.csv --sims 5000 --split 2019-05-14   # preuve 4
python3 -m loto.popularite                                             # modèle de popularité
python3 -m loto.generer --lignes 1                                     # lignes à faible partage
python3 -m loto.simuler --mois 10000000                                # simulation (demande numpy)
```
