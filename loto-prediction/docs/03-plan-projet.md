# 03 — Plan de projet

| # | Étape | Livrable | Critère de réussite | Statut |
|---|---|---|---|---|
| 0 | Banc d'essai et contrôles | `src/loto/`, 5 tests | Contrôle négatif silencieux, positif détecté | **Fait** |
| 1 | Collecter les vrais tirages | `data/tirages.csv` (1 870 tirages, 2009–2026) | Format validé, recoupement 2 sources | **Fait** (source tierce, pas officielle) |
| 2 | Recherche documentaire | `docs/02` vérifié, références et liens | Chaque affirmation liée à une source | **Fait** sur résumés et notices (textes intégraux non lus) ; 4 points non vérifiés |
| 3 | Tests d'indépendance sur données réelles | `docs/04-tests-independance.md`, `src/loto/independence.py` | 21 tests, p Monte-Carlo, Bonferroni | **Fait** : aucune dépendance détectée |
| 4 | Évaluer les stratégies existantes | Tableau walk-forward des 5 stratégies actuelles | p corrigé de Bonferroni | **Fait** : aucune ne bat le hasard (voir README) |
| 5 | Idées nouvelles (optionnel) | Nouvelles stratégies dans `strategies.py` | **Fixées avant** de voir l'échantillon test | Conditionnel |
| 6 | Optimiseur « faible partage » (niveau C) | `docs/05-faible-partage.md`, `popularite.py`, `generer.py` | Validation hors échantillon | **Fait** : ≈ +5 cents par ligne, rien de prouvé pour le gros lot |
| 7 | Tests de qualité du générateur (niveau B) | `docs/08-tests-generateur.md`, `docs/07` (pré-enregistrement), `generateur.py` | 45 tests + 1 réplication | **Fait** : aucun défaut établi ; une anomalie non reproduite |
| 8 | Conclusion | `docs/06-rapport-final.md` | Critères d'arrêt de `docs/01` appliqués | **Fait** : arrêt pour la prédiction |
| 9 | Ce qui se choisit vraiment : jeu par dollar, répartition des lignes, numéros peu joués | `docs/09-optimisation-chances.md`, `modele.py`, `portefeuille.py`, `comparaison.py`, `lottomax.py`, `lignes/` | Règles vérifiées à la source officielle ; calculs identiques au tableau officiel ; simulation contrôlée | **Fait** : chance du gros lot inchangée ; « au moins un lot » plus fréquent avec des lignes réparties |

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
Toutes les étapes sont traitées. Suite facultative : refaire le test « même date » dans un an (`docs/08`).
