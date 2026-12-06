# 04 — Tests d'indépendance (étape 3)

**Question :** un tirage dépend-il des tirages précédents ? Si oui, une prédiction serait possible ; sinon, non.

**Verdict :** aucune dépendance détectée. Sur 21 tests, aucun ne passe le seuil de 5 % après correction de Bonferroni.

## Méthode
- Données : `data/tirages.csv`, 1 870 tirages (2009-01-03 → 2026-12-02), source tierce recoupée.
- Sept statistiques (`src/loto/independence.py`), calculées sur l'ensemble, puis séparément avant et depuis le 2019-05-14 (date du passage présumé à un générateur aléatoire, **non confirmée par une source officielle**) : 21 tests.
- p-valeurs par **Monte-Carlo** : chaque statistique est comparée à 5 000 loteries honnêtes simulées de même longueur. Aucune approximation asymptotique.
- Reproduire : `PYTHONPATH=src python3 -m loto.independence --csv data/tirages.csv --sims 5000 --split 2019-05-14`

## Résultats — tous les tirages (1 870)
| Test | Observé | Attendu (hasard) | p | p corrigé |
|---|---|---|---|---|
| Répétitions d'un tirage au suivant (moyenne de numéros communs) | 0,723 | 0,734 | 0,52 | 1,00 |
| Répétitions, décalages 1 à 10 | 9,11 | 10,01 | 0,85 | 1,00 |
| Autocorrélation de la somme (Ljung-Box) | 22,25 | 10,05 | **0,016** | 0,33 |
| Test des suites sur la somme | 918 | 924,3 | 0,79 | 1,00 |
| Paires (1 176 co-occurrences) | 1 117,9 | 1 161,2 | 0,46 | 1,00 |
| Écarts entre deux sorties d'un numéro | 24,10 | 23,41 | 0,92 | 1,00 |
| Autocorrélation max par numéro | 0,069 | 0,058 | 0,23 | 1,00 |

## Résultats par période (p brutes)
| Test | Avant 2019-05-14 (1 081) | Depuis (789) |
|---|---|---|
| Répétitions, décalage 1 | 0,61 | 0,69 |
| Répétitions, décalages 1 à 10 | 0,96 | 0,11 |
| Ljung-Box sur la somme | 0,28 | 0,040 |
| Test des suites | 0,43 | 0,86 |
| Paires | 0,85 | 0,22 |
| Écarts | 0,29 | 0,77 |
| Autocorrélation max par numéro | **0,005** | 0,90 |

## Les deux p-valeurs basses, examinées
Avec 21 tests, voir une ou deux p brutes sous 0,05 est attendu par pur hasard ; aucune ne survit à la correction (0,33 et 0,10). Vérification supplémentaire (exploratoire, faite après coup) :
- **Ljung-Box sur la somme (p = 0,016)** : les autocorrélations individuelles sont minuscules (au plus ±0,05) et **ne tombent pas sur les mêmes décalages** dans les deux périodes (décalage 6 : −0,022 avant, −0,095 depuis ; décalage 8 : +0,067 avant, 0,000 depuis). Pas de motif stable.
- **Autocorrélation max avant 2019 (p = 0,005)** : portée par le numéro 31 (r = +0,122). Depuis 2019, le même numéro donne r = −0,018. L'effet **ne se reproduit pas**.
- Même réelle, une autocorrélation de 0,05 sur la *somme* ne dirait presque rien sur *quels* numéros sortiront.

Conclusion : bruit de tests multiples, pas un signal.

## Ce que ces tests auraient pu voir (puissance)
Contrôle positif : loteries simulées où les numéros du tirage précédent ont un poids multiplié par *b* (1 870 tirages, 20 essais chacun, seuil corrigé) :
| Poids *b* | Détection par le test de répétitions |
|---|---|
| 1,1 (+10 %) | 14 / 20 |
| 1,2 (+20 %) | 20 / 20 |
| 1,3 et plus | 20 / 20 |

Une mémoire de +20 % d'un tirage au suivant aurait donc été détectée à coup sûr ; +10 %, le plus souvent. Un effet plus faible reste possible en théorie, mais il serait trop petit pour avoir une valeur pratique.

## Limites
- La puissance n'a été mesurée que pour un type de dépendance (mémoire d'un tirage au suivant). Une dépendance d'une autre forme, par exemple une faille propre à un générateur, pourrait échapper à ces sept tests.
- Données depuis 2009 seulement, de source non officielle.
- Le numéro complémentaire n'est pas testé.
