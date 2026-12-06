# 01 — Faisabilité

## Le problème en chiffres (Lotto 6/49)
- Combinaisons possibles : C(49,6) = **13 983 816** → probabilité du gros lot = 1 / 13 983 816.
- Bons numéros attendus par combinaison : 6×6/49 ≈ **0,735** (loi hypergéométrique).
- Chaque combinaison a **exactement** la même probabilité, que ce soit 1-2-3-4-5-6 ou une combinaison « statistique ».

## Trois niveaux de « prédiction » possibles
| Niveau | Hypothèse requise | Faisabilité |
|---|---|---|
| A. Prédire un tirage honnête | Le tirage a une mémoire ou un biais physique | **Pratiquement nulle** : tirage mécanique ou RNG certifié, audité |
| B. Exploiter un défaut du système | Générateur faible, machine biaisée, jeu mal conçu | **Possible mais rare**, historiquement documenté, corrigé après découverte |
| C. Optimiser le *gain espéré* sans prédire | Loterie à partage (pari-mutuel) | **Réelle mais modeste** : choisir des combinaisons que peu de joueurs jouent |

## Pourquoi A échoue (arguments)
1. **Indépendance** : les tirages successifs sont indépendants. « Chaud », « en retard », « paires fréquentes » n'ont aucun pouvoir prédictif. Croire l'inverse est la *faute du joueur* (gambler's fallacy) ou la *main chaude*.
2. **Les écarts observés sont du bruit** : sur 6 ans, des écarts de fréquence existent toujours par pur hasard. Un khi carré sous le seuil (49 pour 48 ddl, seuil ≈ 65) le confirme (analyse précédente de cette session, non reproduite ici faute de données dans le dépôt).
3. **Le surapprentissage est garanti** : avec 49 numéros et quelques centaines de tirages, on peut toujours trouver une « régularité » après coup. Seule une évaluation hors échantillon (walk-forward) compte.
4. **Apprentissage automatique** : un réseau de neurones entraîné sur du bruit apprend… du bruit. Si l'entropie de la cible est maximale, aucun modèle ne peut dépasser le hasard en espérance.

## Pourquoi B est le seul angle « technique » sérieux
Cas connus dans la littérature et la presse (**à vérifier, voir le plan, étape 2**) :
- Générateurs pseudo-aléatoires prévisibles (graine faible) ; un employé d'une association de loteries américaines a été condamné pour avoir truqué un tel générateur (affaire Tipton, années 2010).
- Jeux à gratter dont la conception laissait fuiter l'information (cas Srivastava, Ontario, 2003).
- Équipements physiques biaisés : cas surtout documentés en casino (roulettes), aucun cas public crédible pour le 6/49.
Ces cas ont tous été **corrigés** une fois connus, et exploiter un défaut non public relève de l'**illégal** s'il suppose un accès interne. Le Lotto 6/49 canadien utilise des tirages physiques audités : aucun défaut public n'est connu à notre connaissance.

## Pourquoi C est faisable (mais pas « prédictif »)
- Le Lotto 6/49 est **pari-mutuel** pour les lots supérieurs : le gros lot est *partagé* entre les gagnants. Si la combinaison sort, un joueur est mieux servi si peu d'autres l'ont jouée.
- Les joueurs surchoisissent les dates (1–31), les suites, les motifs visuels sur le billet. Éviter ces biais **ne change pas la probabilité de gagner**, seulement la part du gain si on gagne.
- L'espérance de gain reste **négative** (une grande partie des mises ne retourne pas aux joueurs).
- Une exception théorique : les gros reports de cagnotte peuvent rendre le gain espéré brut positif avant partage, mais les taxes éventuelles, le partage probable et la variance extrême rendent l'avantage douteux à petite échelle. À modéliser, pas à présumer.

## Verdict
| Objectif | Verdict |
|---|---|
| Système qui prédit les numéros gagnants | **Non faisable** pour un tirage honnête |
| Système qui *démontre rigoureusement* si une stratégie bat le hasard | **Faisable, livré** (banc d'essai) |
| Outil qui génère des combinaisons à faible partage de gain | **Faisable**, utilité modeste |
| Détection d'un défaut réel dans une loterie | **Faisable à tester**, probabilité de succès très faible |

## Critères d'arrêt (si l'un est atteint, on conclut)
- Sur les vrais tirages, aucune stratégie ne passe le seuil p < 0,05 après correction de Bonferroni, **et** le khi carré d'uniformité est non significatif → conclusion « aucune prédiction possible ».
- Toute stratégie « gagnante » doit être **reproduite sur un échantillon qu'elle n'a jamais vu** avant d'être crue.
