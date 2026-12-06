# 03 — Plan de projet

| # | Étape | Livrable | Critère de réussite | Statut |
|---|---|---|---|---|
| 0 | Banc d'essai et contrôles | `src/loto/`, 5 tests | Contrôle négatif silencieux, positif détecté | **Fait** |
| 1 | Collecter les vrais tirages | `data/tirages.csv` (1 870 tirages, 2009–2026) | Format validé, recoupement 2 sources | **Fait** (source tierce, pas officielle) |
| 2 | Recherche documentaire | `docs/02` vérifié, références exactes, liens | Chaque affirmation liée à une source | À faire |
| 3 | Test de l'hypothèse nulle sur données réelles | Rapport : khi carré, autocorrélation, runs test, paires | Verdict chiffré sur l'aléa | À faire |
| 4 | Évaluer les stratégies existantes | Tableau walk-forward des 5 stratégies actuelles | p corrigé de Bonferroni | **Fait** : aucune ne bat le hasard (voir README) |
| 5 | Idées nouvelles (optionnel) | Nouvelles stratégies dans `strategies.py` | **Fixées avant** de voir l'échantillon test | Conditionnel |
| 6 | Optimiseur « faible partage » (niveau C) | Générateur + modèle de popularité des combinaisons | Données ou hypothèses explicites sur la popularité | Optionnel |
| 7 | Test de qualité du générateur (niveau B) | Batterie de tests sur les tirages (séquences de bits, etc.) | Rapport, sans prétention d'exploitation | Optionnel |
| 8 | Conclusion | Rapport final avec décision go / no-go | Critères d'arrêt de `docs/01` appliqués | À faire |

## Règles de discipline (anti auto-illusion)
1. **Découpage temporel strict** : les 70 % anciens servent à concevoir, les 30 % récents ne servent qu'**une fois**, à la fin.
2. **Hypothèses écrites avant les tests** ; tout test supplémentaire augmente le nombre k de la correction de Bonferroni.
3. **Reproduction** : une stratégie « gagnante » doit être refaite sur des données jamais vues, ou sur une autre loterie, avant d'être crue.
4. **Taille d'échantillon** : avec ~1 000 tirages, on ne détecte qu'un biais assez fort (de l'ordre de +10 % sur un numéro). Un effet plus petit est invisible *et* sans valeur pratique.
5. **Aucune promesse de gain** dans toute communication du projet.

## Contrainte légale et éthique
- Seules des **données publiques** sont utilisées. Aucune tentative d'accès à un système de loterie.
- Le jeu a une espérance négative : toute utilisation se fait comme un divertissement à budget borné.

## Estimation d'effort (indicative)
Étapes 1–4 : de 1 à 2 journées. Étape 3 est la plus informative. Étapes 5–7 : selon l'intérêt, après la conclusion de l'étape 4.

## Prochaine action immédiate
Étape 3 : tests d'indépendance entre tirages consécutifs (runs test, autocorrélation, paires), puis décision go / no-go (étape 8).
