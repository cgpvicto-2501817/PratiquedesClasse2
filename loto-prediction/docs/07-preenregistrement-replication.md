# 07 — Pré-enregistrement d'un test de réplication (écrit AVANT de récupérer les données du Lotto Max)

Date : 2026-12-06

## Ce qui a été observé (Lotto 6/49)
Depuis le 2019-05-14, les paires de tirages tombant à la même date du calendrier (même jour et même mois,
années différentes) ont en moyenne 0,615 numéro commun au lieu de 0,735 attendu
(546 paires, z = −3,66, p bilatérale = 0,00028 sur 200 000 simulations).
Avant 2019 : 0,764 (1 136 paires), sans écart notable.

## Hypothèse à tester
Si l'effet vient du générateur mis en service le 2019-05-14, il devrait apparaître aussi dans le
**Lotto Max** (7 numéros sur 50), qui d'après Wikipédia est passé au même mode de tirage à la même date.

## Test fixé d'avance
- Données : tirages principaux du Lotto Max du 2019-05-14 au plus récent (sans les tirages Maxmillions).
- Statistique : moyenne de numéros communs entre toutes les paires de tirages de même jour-mois. Attendu : 49/50 = 0,98.
- Test **unilatéral** : moyenne plus basse qu'attendu. p par simulation de loteries honnêtes 7/50 aux mêmes dates.
- Seuil : p < 0,05. Un seul test, pas de variante.
- Lecture : p < 0,05 → l'anomalie est reproduite et mérite une suite. p ≥ 0,05 → non reproduite ; l'écart du 6/49 est attribué au hasard des tests multiples (75 tests dans le projet).
