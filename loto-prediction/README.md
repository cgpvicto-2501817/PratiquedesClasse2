# Projet loto-prediction — étude de faisabilité et banc d'essai

**Question du projet :** peut-on prédire les numéros du Lotto 6/49 mieux que le hasard ?

**Réponse de départ (à confirmer ou infirmer avec des données réelles) :** très probablement non.
Un tirage honnête est aléatoire et sans mémoire. Ce projet ne promet donc pas un « système gagnant ».
Il fournit :

1. une **étude de faisabilité** et un **état de l'art** (`docs/`) ;
2. un **plan de projet** par étapes, avec des critères d'arrêt (`docs/03-plan-projet.md`) ;
3. un **banc d'essai** (`src/loto/`) qui teste toute stratégie sans se tromper soi-même
   (walk-forward, aucune fuite du futur, correction pour tests multiples, contrôle négatif et positif).

## Démarrage rapide
```bash
cd loto-prediction
export PYTHONPATH=src
python3 -m unittest discover -s tests          # 5 tests
python3 -m loto.cli --simulate 3000            # contrôle négatif : loterie honnête
python3 -m loto.cli --simulate-biased 3000     # contrôle positif : loterie truquée
python3 -m loto.cli --csv data/tirages.csv     # vrais tirages (format dans src/loto/data.py)
```
Aucune dépendance externe (Python 3 standard).

## Ce que le banc d'essai a déjà montré (données simulées)
| Scénario | Résultat |
|---|---|
| Loterie honnête, 3000 tirages | Aucune stratégie ne bat le hasard (p Bonferroni ≥ 0,7) |
| Loterie truquée (3 numéros favorisés) | « Fréquence totale » détectée (z = 9,4), les autres non |

Le contrôle positif prouve que l'outil **sait** voir un signal quand il existe. Son silence sur la loterie honnête a donc du poids.

## Limite actuelle
`data/` est vide : il manque les **vrais tirages historiques**. C'est l'étape 1 du plan.
