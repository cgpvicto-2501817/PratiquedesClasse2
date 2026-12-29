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
python3 -m unittest discover -s tests          # 25 tests
python3 -m loto.cli --simulate 3000            # contrôle négatif : loterie honnête
python3 -m loto.cli --simulate-biased 3000     # contrôle positif : loterie truquée
python3 -m loto.cli --csv data/tirages.csv     # vrais tirages (format dans src/loto/data.py)
```
Aucune dépendance externe (Python 3 standard), sauf `loto.simuler`, `loto.generateur`, `loto.modele` et `loto.portefeuille` qui demandent numpy.

**Pour reprendre le travail : `REPRISE.md`.** Lignes produites pour un tirage donné : dossier `lignes/`.

**Conclusion du projet : `docs/06-rapport-final.md`** — arrêt pour la prédiction, aucun signal dans 1 870 tirages.

**Ce qui se choisit vraiment (jeu par dollar, répartition des lignes, numéros peu joués) : `docs/09-optimisation-chances.md`.**

## Ce que le banc d'essai a déjà montré (données simulées)
| Scénario | Résultat |
|---|---|
| Loterie honnête, 3000 tirages | Aucune stratégie ne bat le hasard (p Bonferroni ≥ 0,7) |
| Loterie truquée (3 numéros favorisés) | « Fréquence totale » détectée (z = 9,4), les autres non |

Le contrôle positif prouve que l'outil **sait** voir un signal quand il existe. Son silence sur la loterie honnête a donc du poids.

## Données réelles (étape 1 faite)
`data/tirages.csv` : **1 870 tirages** du Lotto 6/49, du 2009-01-03 au 2026-12-02 (6 numéros + complémentaire).
- Source : archives mensuelles de LotteryExtreme (**tierce, non officielle** ; aucun export officiel gratuit trouvé), récupérées par `src/loto/scrape.py`.
- Contrôles : 935 mercredis + 935 samedis, aucun tirage manquant ni doublon ; 201 tirages (2025-2026) recoupés avec LotteryGuru, **0 différence**.
- Limite : avant 2009, rien (la source ne remonte pas plus loin) ; le jeu existe depuis 1982.

## Premier résultat sur les vrais tirages
| Test | Résultat |
|---|---|
| Uniformité des 49 numéros (khi carré corrigé, 1 877 tirages) | 46,1 pour 48 ddl, p = 0,55 → compatible avec le hasard |
| 5 stratégies, walk-forward, p corrigé (Bonferroni) | aucune ne bat le hasard (p corrigé ≥ 0,97) |
| Avant / depuis 2019-05-14 | khi carré corrigé p = 0,82 / 0,96 → aucun biais détectable dans l'une ou l'autre période |
| Indépendance entre tirages (21 tests, `docs/04`) | aucun ne passe le seuil après correction (plus petit p corrigé : 0,10) |

| Qualité du générateur (45 tests, `docs/08`) | aucun défaut établi ; une anomalie (p corrigé 0,03) non reproduite sur le Lotto Max (p = 0,19) |
| Popularité des numéros (`docs/05`, `docs/09`) | prédit le montant des lots 4/6 et 5/6 (105 $ contre 61 $ au 4/6), pas les numéros gagnants |
| Lotto Max, 722 tirages à 50 numéros (`docs/09`) | khi carré corrigé p = 0,87 ; aucune stratégie ne bat le hasard |
| Répartition des lignes (`docs/09`) | 16 lignes bien réparties au Lotto Max : au moins un lot dans 56,7 % des tirages, contre 50,4 % au hasard ; chance du gros lot inchangée |

Correction (2026-12-28) : les valeurs de khi carré publiées avant cette date (41,7 et p = 0,73 ; p = 0,92 / 0,98) étaient calculées sans tenir compte du tirage sans remise, ce qui rendait le test trop indulgent. Le test est corrigé dans `stats.uniformity` ; la conclusion ne change pas.

Lecture : **aucun signal prédictif** n'apparaît. C'est le résultat attendu pour une loterie honnête.
