# 08 — Tests de qualité du générateur (étape 7)

**Verdict :** aucun défaut du générateur n'est établi. Un test sur 45 a franchi le seuil corrigé ; le test de réplication, fixé d'avance sur des données indépendantes, ne l'a pas reproduit.

**Réserve importante :** avec quelques centaines de tirages, ces tests ne voient que des défauts grossiers. Ils ne certifient pas la qualité du générateur.

## Méthode (`src/loto/generateur.py`)
- Les numéros sont connus triés ; l'ordre de sortie est perdu. Chaque tirage est converti en son rang parmi les 13 983 816 combinaisons, puis en 20 bits.
- **7 tests sur les bits**, adaptés de NIST SP 800-22 : fréquence, fréquence par blocs, suites, plus longue suite, entropie approchée, sommes cumulées, spectre.
- **8 tests sur les tirages** : rang (Kolmogorov-Smirnov, autocorrélation), paires de tirages presque identiques, tirages de même date du calendrier, mercredi contre samedi, mois, parité, numéro complémentaire.
- Les tests NIST qui demandent environ un million de bits (rang de matrices, complexité linéaire, test universel, excursions) sont **exclus** : nous n'avons que 15 780 à 37 400 bits.
- 15 tests × 3 jeux de données (tous, avant, depuis le 2019-05-14) = **45 tests**. p par 3 000 simulations de loteries honnêtes, bilatérales.
- Reproduire : `PYTHONPATH=src python3 -m loto.generateur --csv data/tirages.csv --sims 3000 --split 2019-05-14`

## Résultats depuis le 2019-05-14 (789 tirages, période du générateur)
| Test | Observé | Médiane si honnête | p | p corrigé (×45) |
|---|---|---|---|---|
| Bits : fréquence | 0,621 | 0,000 | 0,52 | 1,00 |
| Bits : fréquence par blocs | 109,8 | 121,8 | 0,43 | 1,00 |
| Bits : nombre de suites | 7 729 | 7 890 | 0,009 | 0,39 |
| Bits : plus longue suite | 4,94 | 4,39 | 0,84 | 1,00 |
| Bits : entropie approchée | 16,5 | 15,5 | 0,87 | 1,00 |
| Bits : sommes cumulées | 1,00 | 1,12 | 0,77 | 1,00 |
| Bits : spectre | 0,952 | 0,950 | 0,32 | 1,00 |
| Rang : Kolmogorov-Smirnov | 0,933 | 0,815 | 0,65 | 1,00 |
| Rang : autocorrélation | 0,003 | −0,001 | 0,93 | 1,00 |
| Paires avec 5 ou 6 numéros communs | 3 | 6 | 0,34 | 1,00 |
| **Numéros communs, même jour-mois** | **0,615** | **0,734** | **0,001** | **0,030** |
| Mercredi contre samedi | 57,2 | 42,3 | 0,13 | 1,00 |
| Par mois | 470,6 | 471,6 | 0,97 | 1,00 |
| Parité | 7,12 | 5,34 | 0,63 | 1,00 |
| Complémentaire : uniformité | 47,2 | 47,2 | 1,00 | 1,00 |

Sur l'ensemble des tirages et avant 2019, aucun test ne passe le seuil corrigé (plus petit p brut : 0,021). Le numéro complémentaire, non testé jusqu'ici, est uniforme dans les trois jeux (p = 0,52 / 0,77 / 1,00).

## L'anomalie « même date du calendrier »
Depuis 2019, deux tirages tombant le même jour du même mois, à des années différentes, ont en moyenne **0,615 numéro commun au lieu de 0,735**.
- 546 paires, z = −3,66, p = 0,00028 sur 200 000 simulations ; p corrigé sur les 45 tests : 0,012 ; sur les 75 tests du projet : 0,021.
- Présente dans chaque tranche examinée après coup : écarts de 2, 3, 5 et 6 ans (0,60 à 0,64), première et seconde moitié de la période (0,57 et 0,65).
- Avant 2019 : 0,764 sur 1 136 paires, sans écart notable.
- Le sens est inattendu : un truquage par date, comme dans l'affaire Tipton, donnerait **plus** de numéros communs, pas moins.

## Test de réplication (pré-enregistré dans `docs/07`, avant de récupérer les données)
Si l'effet venait du générateur mis en service en mai 2019, il devrait aussi toucher le Lotto Max.
| | |
|---|---|
| Données | 790 tirages du Lotto Max, 2019-05-14 → 2026-12-04 (`data/lottomax_2019_2026.csv`), aucun manquant |
| Paires de même jour-mois | 549 |
| Observé / attendu | 0,942 / 0,973 |
| z, p unilatérale | −0,85, **p = 0,19** |

**Non reproduit.** Selon la règle fixée d'avance, l'écart du 6/49 est attribué au hasard des tests multiples. Un effet de la même taille relative (−16 %) aurait donné environ 0,82 ici, soit z ≈ −4 ; le test avait donc la puissance de le voir.

Un écart au pré-enregistrement : celui-ci supposait une grille de 50 numéros. Or des numéros 51 et 52 apparaissent à partir du 2026-04-14 (68 tirages). La simulation utilise 50 numéros avant cette date et 52 après ; la date exacte du changement de grille n'a pas été vérifiée.

## Ce que cette batterie sait détecter (10 essais par cas, 1 870 tirages, seuil corrigé)
| Générateur simulé | Détecté |
|---|---|
| Honnête (témoin) | 0 / 10 |
| Truquage à 10 dates du calendrier | 10 / 10 |
| Truquage à 3 dates du calendrier | 4 / 10 |
| Petits numéros favorisés de 15 % | 2 / 10 |
| Générateur congruentiel à état de 16 bits | 2 / 10 |
| Générateur congruentiel à état de 24 bits | 1 / 10 |
| Générateur congruentiel à état de 32 bits | 0 / 10 |

Lecture : un truquage grossier lié au calendrier serait vu. **Un générateur médiocre mais d'apparence normale passerait inaperçu.** L'absence de défaut détecté ne prouve donc pas que le générateur est bon ; elle montre seulement qu'il n'a pas de défaut grossier parmi ceux testés.

## Limites
- Séquences très courtes par rapport aux recommandations de NIST.
- Ordre de sortie des boules inconnu : toute faiblesse visible seulement dans cet ordre est hors de portée.
- Source des données non officielle ; le Lotto Max n'a pas été recoupé avec une seconde source.
- Le passage au générateur en mai 2019 repose sur Wikipédia et un article de presse.
- Une suite possible, sans coût : refaire le test « même date » dans un an sur les nouveaux tirages du 6/49 (environ 260 paires de plus).
