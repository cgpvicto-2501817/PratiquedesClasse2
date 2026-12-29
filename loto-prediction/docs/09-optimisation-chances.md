# Étape 9 — Tout ce qui peut augmenter les chances, mesuré

Rédigé le 2026-12-28 pour les tirages du Lotto Max du mardi 29 décembre 2026 et du Lotto 6/49 du
mercredi 30 décembre 2026. Document de travail produit par l'IA ; les éléments marqués
**à valider** n'ont pas été vérifiés par une personne.

## 1. Résultat en une page

1. **Aucune hypothèse ne fait monter la chance du gros lot.** Avec N lignes différentes, la chance
   est N / 133 784 560 au Lotto Max et N / 13 983 816 au Lotto 6/49, quels que soient les numéros.
   Tous les tests de prédiction du projet (numéros chauds, froids, en retard, paires, calendrier,
   défaut du générateur) restent négatifs après correction pour le nombre de tests (section 6).
2. Trois choses se choisissent vraiment, et elles sont mesurées ici :
   - **le jeu, par dollar misé** (section 3) ;
   - **la répartition des lignes** : des lignes qui ne se recoupent pas gagnent « au moins un lot »
     plus souvent que des lignes au hasard (section 4) ;
   - **les numéros peu joués par les autres** : même chance de gagner, mais lots variables plus
     gros en cas de gain (section 5).
3. Les lignes produites pour les deux tirages sont dans `lignes/`.
4. **Correction d'une erreur antérieure de l'IA** : les 13 lignes du Lotto Max et les 5 lignes du
   6/49 données avant cette étape se recoupaient trop. Elles concentraient les numéros peu joués et
   donnaient *moins* souvent « au moins un lot » que des lignes au hasard (37,0 % contre 43,4 % ;
   50,5 % contre 55,9 %). Elles sont remplacées.
5. **Correction du test d'uniformité** (section 6.1) : les valeurs de khi carré publiées dans le
   README et `docs/06` avant cette étape étaient calculées sans tenir compte du tirage sans remise.
   Conclusion inchangée.

## 2. Règles vérifiées à la source officielle

Source : Loto-Québec, page « Explications des jeux »,
<https://loteries.lotoquebec.com/fr/explications-des-jeux>, consultée le 2026-12-28 (texte copié
sans interprétation). Conditions de jeu du Lotto Max à partir du tirage du 14 avril 2026 :
<https://loteries.lotoquebec.com/dam/jcr:2d3c7a6a-09ed-4a92-9128-2e8c07347d75/lotto-max-conditions-de-jeu-a-partir-du-tirage-du-14-avril-2026-francais.pdf>
(document de la Société de la loterie interprovinciale, approuvé le 25 septembre 2025, en vigueur
le 11 avril 2026 ; articles 2, 3, 8 et 9 lus, le reste non lu — **à valider**).

| Élément | Lotto Max | Québec Max | Lotto 6/49 |
|---|---|---|---|
| Prix d'une participation | 6 $ | 3 $ | 3 $ |
| Contenu | 4 sélections de 7 numéros de 1 à 52 | 4 sélections de 7 numéros de 1 à 52 | 1 sélection de 6 numéros de 1 à 49 + 1 numéro Boule d'or (10 chiffres, donné par l'ordinateur) |
| Tirages | mardi et vendredi | mardi et vendredi | mercredi et samedi |
| Fermeture des mises | 22 h 30 | 22 h 30 | 22 h 30 |
| Gros lot | variable, maximum 90 M$ | 2 M$ | 5 M$ (fixe) + Boule d'or |
| Lots supplémentaires | Maxplus : autant de lots de 100 000 $ que de millions dans le gros lot, à tous les tirages ; Maxmillions : lots de 1 M$ dès que le gros lot atteint 50 M$ | 10 lots de 1 M$ et 30 lots de 100 000 $ | Boule d'or : un numéro tiré parmi tous ceux émis ; il gagne 1 M$ (boule blanche, ensuite retirée) ou le gros lot de la Boule d'or |
| Chance de gagner un lot, par participation | 1 sur 5,8 | 1 sur 3,9 | non relevée dans le texte de la page (1 sur 6,6 par calcul) |
| Part des ventes remise en lots | 19,83 % + 28,17 % = 48 % | non relevée (lots fixes) | 18,33 % + 29,67 % = 48 % |

Phrases des conditions de jeu officielles utilisées ici :
- Article 3 : les sélections « peuvent être choisies par la personne admissible, générées par
  ordinateur ou faites par une combinaison des deux ». Les 4 lignes d'une participation peuvent
  donc toutes être choisies (confirmé par la capture d'écran de l'application).
- Article 8 : la SLI tire « au moins autant de séries de sept numéros […] qu'il y a de tranches de
  1 000 000 $ dans le Gros Lot Principal » ; le lot Maxplus est « d'au moins 100 000 $ » et se
  calcule « en divisant la valeur monétaire du Lot MAXPLUS de ce tirage par le nombre de fois que
  cette Série MAXPLUS apparaît sur les billets gagnants ». Il faut donc la série complète de
  7 numéros, et le lot se partage.
- Article 9 : si le gros lot est « égal ou supérieur à 50 000 000 $, la SLI établira à sa seule
  discrétion un nombre de lots MAXMILLIONS » ; chaque lot vaut 1 000 000 $ divisé « par le nombre
  de fois que cette Série MAXMILLIONS apparaît sur les billets gagnants ».

Autres phrases de la page « Explications des jeux » utilisées ici :
- Lotto Max : « Les sélections additionnelles tirées permettant de gagner un Maxplus et celles
  permettant de gagner un Maxmillions sont non décomposables, et chacun de ces lots est
  partageable. » « Un seul lot par sélection gagnante. »
- Lotto 6/49 : « Vous pouvez jouer en groupe chez un détaillant avec Formule groupe et Formule
  super groupe. »

Contrôle de mes calculs contre le tableau officiel du Lotto Max (par participation de 4 lignes) :
7/7 1 sur 33 446 140 ; 6/7+C 1 sur 4 778 020 ; 6/7 1 sur 108 591 ; 5/7+C 1 sur 36 197 ;
5/7 1 sur 1 684 ; 4/7+C 1 sur 1 010 ; 4/7 et 3/7+C 1 sur 72,2 ; 3/7 1 sur 7,0 ; total 1 sur 5,8.
**Les neuf valeurs calculées par `loto.comparaison.tiers` sont identiques.**
Lots moyens observés dans mes données contre lots moyens officiels : 6/7 5 007 $ contre 4 683 $ ;
5/7+C 1 055 $ contre 1 041 $ ; 5/7 108 $ contre 105 $ ; 4/7+C 53 $ contre 53 $ (74 tirages).

Fournis par l'utilisateur (captures d'écran de l'application Loto-Québec, 2026-12-28) :
Lotto Max du 29 décembre : gros lot 90 M$, 90 lots de 100 000 $, 18 Maxmillions ; une participation
de 6 $ montre 4 lignes modifiables une à une ; options « Extra » (1 $) et « Québec Max » (3 $).
Lotto 6/49 du 30 décembre : 5 M$ + Boule d'or 18 M$ ou 1 M$.

## 3. Quel jeu, par dollar

Commande : `python -m loto.comparaison` (formules dans le fichier).

| | Lotto Max, 29 déc. | Québec Max | Lotto 6/49, 30 déc. |
|---|---|---|---|
| Gros lot, par participation | 1 sur 33 446 140 (90 M$) | 1 sur 33 446 140 (2 M$) | 1 sur 13 983 816 (5 M$) |
| 1 M$ ou plus, par participation | 1 sur 1 760 323 | 1 sur 3 040 558 | 1 sur 3,1 à 4,2 millions |
| **1 M$ ou plus, par dollar** | 1 sur 10,6 millions | 1 sur 9,1 millions | 1 sur 9,3 à 12,6 millions |
| 100 000 $ ou plus, par dollar | 1 sur 1,8 million | 1 sur 2,1 millions | 1 sur 5,5 à 6,5 millions |
| Un lot quelconque, par participation | 1 sur 5,8 | 1 sur 3,9 | 1 sur 6,6 |
| Retour moyen par dollar misé | 66 à 69 % | 47 % | 37 à 42 % |

Formules :
- Lotto Max, 1 M$ ou plus : 4 lignes × (1 tirage principal + 18 Maxmillions) / 133 784 560.
  100 000 $ ou plus : on ajoute les 90 Maxplus et la catégorie 6/7+C (7 combinaisons par ligne),
  comptée pour 70 % parce que son lot a atteint 100 000 $ dans 70 % des tirages observés.
- Québec Max : 4 × (1 + 10) / 133 784 560, puis 4 × (41 + 7) / 133 784 560.
- Lotto 6/49 : 1 / 13 983 816 + 1 / (nombre de participations vendues) ; le second terme est le
  tirage Boule d'or, qui a toujours exactement un gagnant.
- Retour moyen = part des ventes versée aux petits lots (chiffre officiel) + (lots de tête ×
  probabilité qu'ils soient gagnés) / ventes. Pour le Québec Max, lots fixes de la page officielle.

Hypothèses (**à valider**) :
- Ventes du Lotto Max du 29 décembre : 45 à 67 millions de lignes. Estimation à partir des
  tirages passés (40,4 millions le 25 décembre à 85 M$ ; 65,1 et 66,9 millions aux deux tirages
  à 90 M$ d'octobre 2026). Les ventes se déduisent du nombre de gagnants 3/7.
- Ventes du 6/49 : 4 à 6 millions de participations (médiane observée 4,35 millions).
- Boule d'or : 26 boules restantes, donc 1 chance sur 26 que le lot soit 18 M$. Déduit de « départ
  à 10 M$, + 2 M$ par tirage », règle lue dans la presse de 2022 ; la page officielle dit seulement
  que le montant est « établi par la SLI ».
- Une participation gratuite est comptée à la valeur d'une participation.

Ce que le tableau dit et ne dit pas :
- Devenir millionnaire coûte à peu près la même chose partout : **environ 1 chance sur 10 millions
  par dollar**.
- Le retour moyen est inférieur à 100 % dans les trois jeux : en moyenne on perd de 31 à 63 cents
  par dollar misé. Le tirage du Lotto Max du 29 décembre est le moins défavorable des trois parce
  que le gros lot plafonné a déjà été financé par les tirages précédents.
- Jouer en groupe multiplie la chance de toucher une part d'un lot pour la même mise personnelle
  et divise le lot d'autant ; le retour moyen par dollar ne change pas.
- L'« Extra » n'a pas été analysé.

## 4. Répartition des lignes

### 4.1 Le principe, avec le calcul exact
Le nombre moyen de lignes gagnantes est fixe : N × p, où p = 0,04285 par ligne au Lotto Max
(1 sur 23,3) et 0,15102 au 6/49 (1 sur 6,6). On gagne donc « au moins une fois » plus souvent quand
les lignes gagnent rarement en même temps. Probabilité que deux lignes gagnent toutes les deux
(`portefeuille.p_both`, calcul exact) :

| Numéros communs | Lotto Max | par rapport à deux lignes indépendantes | Lotto 6/49 | idem |
|---|---|---|---|---|
| 0 | 0,000366 | 0,20 fois | 0,012364 | 0,54 fois |
| 1 | 0,001549 | 0,84 fois | 0,026255 | 1,15 fois |
| 2 | 0,003810 | 2,08 fois | 0,041186 | 1,81 fois |
| 3 | 0,007066 | 3,85 fois | 0,058832 | 2,58 fois |

Règle appliquée par `portefeuille.build_block` : chaque numéro sert aussi souvent que les autres,
et deux lignes n'ont jamais plus d'un numéro commun (tant que c'est possible).

### 4.2 Résultats (2 000 000 de tirages simulés par mesure)

Lotto Max, lignes de `lignes/2026-12-29-lotto-max.md` :

| Participations | Lignes | Au moins un lot | Lignes au hasard | Au moins un lot en argent |
|---|---|---|---|---|
| 1 | 4 | 16,9 % | 16,1 % | 2,9 % |
| 2 | 8 | 32,8 % | 29,6 % | 5,9 % |
| 3 | 12 | 45,4 % | 40,9 % | 8,7 % |
| 4 | 16 | 56,7 % | 50,4 % | 11,6 % |
| 5 | 20 | 65,8 % | 58,4 % | 14,4 % |
| 6 | 24 | 73,4 % | 65,0 % | 17,2 % |
| 10 | 40 | 91,7 % | 82,7 % | 27,8 % |

Lotto 6/49, lignes de `lignes/2026-12-30-lotto-649.md` : 5 lignes 63,4 % (au hasard 55,9 %) ;
8 lignes 87,5 % (au hasard 73,0 %).

Contrôle de la simulation : la fréquence de gain par ligne retrouve la valeur exacte
(0,04287 contre 0,04285 ; 0,15099 contre 0,15102).

Limites :
- « Au moins un lot » est surtout une participation gratuite (3/7 au Lotto Max, 2/6 au 6/49).
- La répartition ne change ni la chance du gros lot, ni le nombre moyen de lignes gagnantes, ni le
  retour moyen. Elle échange « plusieurs petits lots le même soir » contre « un lot plus souvent ».
- La simulation suppose un tirage honnête et uniforme.

## 5. Numéros peu joués

### 5.1 Modèle (`src/loto/modele.py`)
Chaque tirage donne deux mesures qui ne dépendent pas du volume de ventes :
- gagnants à k+1 numéros / gagnants à k numéros → popularité de l'ensemble des numéros tirés ;
- gagnants à k numéros + complémentaire / gagnants à k numéros → popularité du complémentaire.

Hypothèse de modèle : le nombre de lignes vendues contenant un ensemble de numéros est
proportionnel à exp(somme des popularités de ces numéros). Les coefficients qui relient les deux
mesures aux popularités sont dans la fonction `coefs` (développement au premier ordre). Estimation
par moindres carrés avec pénalité ridge ; la pénalité est choisie par validation croisée à 10 plis.

| | Lotto Max (207 tirages) | Lotto 6/49 (204 tirages) |
|---|---|---|
| R² sur des tirages jamais vus, numéros tirés | 0,45 | 0,67 |
| R² sur des tirages jamais vus, complémentaire | 0,62 | 0,87 |
| Numéros les moins joués | 51, 52, 50, 46, 43, 41, 42, 32, 35, 48, 45, 40 | 38, 48, 41, 46, 37, 40, 36, 42, 39, 35, 44, 47 |
| Numéros les plus joués | 7, 3, 9, 5, 11, 27, 12, 2, 8, 4, 13, 19 | 7, 5, 3, 11, 9, 4, 8, 6, 12, 10, 2, 13 |
| Étendue des popularités | −0,08 à +0,05 | −0,14 à +0,16 |

### 5.2 Effet mesuré sur les lots (prédiction hors échantillon, tirages classés en trois tiers)

| Catégorie | Numéros tirés peu joués | moyens | très joués |
|---|---|---|---|
| Lotto Max 4/7+C | 55 $ | 51 $ | 47 $ |
| Lotto Max 5/7 | 115 $ | 108 $ | 97 $ |
| Lotto Max 5/7+C | 1 081 $ | 967 $ | 860 $ |
| Lotto Max 6/7 | 5 327 $ | 4 927 $ | 4 399 $ |
| Lotto 6/49 4/6 | 105 $ | 84 $ | 61 $ |
| Lotto 6/49 5/6 | 1 424 $ | 1 162 $ | 842 $ |
| Lotto 6/49 5/6+C | 148 300 $ | 133 359 $ | 102 508 $ |

Limites :
- L'effet est deux à trois fois plus faible au Lotto Max qu'au 6/49. Explication possible, non
  vérifiée : une plus grande part des lignes du Lotto Max est produite par l'ordinateur.
- Les lots fixes (20 $, 10 $, 5 $, participation gratuite) ne sont pas touchés.
- Aucun effet démontré sur le partage du gros lot (trop peu de gros lots gagnés pour le mesurer).
- Données de gagnants : site tiers LotteryGuru, 2025-2026 ; tirages recoupés avec LotteryExtreme
  (207 tirages communs au Lotto Max, 0 différence), nombres de gagnants non recoupés avec une
  source officielle (**à valider**).

## 6. Hypothèses de prédiction testées

### 6.1 Uniformité, avec correction du test
Les numéros d'un tirage sortent sans remise : leurs effectifs sont liés, et le khi carré de Pearson
brut vaut en moyenne 43 au 6/49 (49 − 6), pas 48. Le test corrigé multiplie le khi carré par
(49 − 1) / (49 − 6). Vérification par simulation de 2 000 loteries honnêtes : khi carré brut moyen
42,9 ; faux positifs au seuil de 5 % : 4,5 % avec la correction, 1,1 % sans (test trop indulgent).
Références à valider : Joe (1993), Genest, Lockhart et Stephens (2002).

| Données | Khi carré corrigé | p |
|---|---|---|
| 6/49, 1 877 tirages 2009-2026 | 46,1 pour 48 ddl | 0,55 |
| 6/49 avant le 2019-05-14 (1 081 tirages) | 39,0 | 0,82 |
| 6/49 depuis le 2019-05-14 (796 tirages) | 32,4 | 0,96 |
| Lotto Max à 50 numéros, 2019-05-14 → 2026-04-10 (722 tirages) | 38,1 pour 49 ddl | 0,87 |

Valeurs publiées avant correction : 41,7 (p = 0,73) ; p = 0,92 et 0,98. Conclusion inchangée :
aucun numéro ne sort trop ou trop peu.

### 6.2 Stratégies (walk-forward, bons numéros par ligne)

| Stratégie | 6/49 (attendu 0,735) | Lotto Max à 50 numéros (attendu 0,980) |
|---|---|---|
| Hasard | 0,716 | 0,994 |
| Numéros chauds | 0,718 | 0,945 |
| Numéros en retard | 0,732 | 1,016 |
| Fréquence totale | 0,711 | 0,948 |
| Numéros impopulaires | 0,744 | — |

Plus petit p corrigé (Bonferroni) : 0,91 au 6/49, 1,00 au Lotto Max. Aucune stratégie ne bat le
hasard. Commandes : `python -m loto.cli --csv data/tirages.csv`, `python -m loto.lottomax`.

### 6.3 Piste « fréquences trop égales depuis 2019 »
Depuis le passage au générateur électronique, les fréquences sont un peu *plus* égales qu'attendu
(queue basse du khi carré : p = 0,042 au 6/49, p = 0,129 au Lotto Max). Test direct : jouer à chaque
tirage les numéros les moins sortis jusque-là.

| Données | Bons numéros par ligne | Attendu | z | p |
|---|---|---|---|---|
| 6/49 depuis 2019 | 0,766 | 0,735 | +1,11 | 0,27 |
| Lotto Max à 50 numéros | 1,035 | 0,980 | +1,66 | 0,10 |
| 6/49 avant 2019 (boulier, témoin) | 0,730 | 0,735 | −0,20 | 0,84 |

Verdict : **non significatif**, et c'est une hypothèse parmi plus de 75 testées dans ce projet.
Elle n'est utilisée que pour départager des numéros de popularité presque égale (option
`--pistes`), ce qui ne coûte rien si le tirage est honnête.

### 6.4 Rappel des étapes précédentes
- Indépendance entre tirages : 21 tests, aucun significatif après correction (`docs/04`).
- Qualité du générateur : 45 tests ; une anomalie « même date du calendrier » au 6/49
  (p corrigé de 0,012 à 0,030 selon la correction), **non reproduite** sur le Lotto Max (p = 0,19) (`docs/07`, `docs/08`).
  Utilisée seulement comme départage au 6/49.
- Apprentissage sur tirages simulés : aucun gain (0,7350 contre 0,7347).

## 7. Limites générales et points à valider
- Tout repose sur l'hypothèse d'un tirage honnête. Aucun test ne peut la prouver ; ils montrent
  seulement qu'aucun défaut exploitable n'est visible avec ces données.
- Sources de données tierces (LotteryExtreme, LotteryGuru), non officielles.
- Les lignes n'ont été relues par personne.
- Le nombre de participations, le choix du jeu et l'achat sont des décisions de l'utilisateur ;
  ce document ne recommande aucun montant.
- À valider : hypothèses de ventes ; nombre de boules de la Boule d'or ; fonctionnement de
  l'option « Québec Max » dans l'application (mêmes sélections ou non) ; articles non lus des
  conditions de jeu officielles (PDF).

## 8. Sources
- Loto-Québec, « Explications des jeux » : <https://loteries.lotoquebec.com/fr/explications-des-jeux>
- Loto-Québec, « Règles » : <https://loteries.lotoquebec.com/fr/regles>
- Loto-Québec, conditions de jeu du Lotto Max à partir du 14 avril 2026 (PDF, lien en section 2)
- Tirages : <https://www.lotteryextreme.com/canada/lotto649-results>,
  <https://www.lotteryextreme.com/canada/lottomax-results>
- Gagnants et lots : <https://lotteryguru.com> (pages d'historique du Lotto 6/49 et du Lotto Max)
- Presse sur les changements d'avril 2026 :
  <https://www.cp24.com/news/canada/2026/04/07/lotto-max-odds-are-about-to-change-in-canada/>,
  <https://globalnews.ca/news/11767341/lotto-max-2026-changes/>

## 9. Conclusion chiffrée par objectif (Lotto Max du 29 décembre 2026)

Ce document ne donne ni avis ni recommandation. Voici ce que donnent les calculs pour trois
objectifs. Commande : `python -m loto.comparaison` (fonction `objectifs`). Seul le nombre de lignes
change ces chances ; le choix des numéros ne les change pas.

| Objectif | Par participation (6 $) | Avec 4 participations (24 $) | Avec 10 000 $ de mises | Mise pour 1 chance sur 100 |
|---|---|---|---|---|
| Au moins 10 000 $ | 1 sur 288 329 | 1 sur 72 083 | 1 sur 174 | 17 386 $ |
| Au moins 1 M$ | 1 sur 1 760 323 | 1 sur 440 081 | 1 sur 1 057 | 106 123 $ |
| Au moins 10 M$ (gros lot seulement) | 1 sur 33 446 140 | 1 sur 8 361 535 | 1 sur 20 076 | 2 006 768 $ |

Formule : avec n lignes différentes, chance = 1 − (1 − n / 133 784 560)^k, où k est le nombre de
combinaisons gagnantes par ligne : 1 pour le gros lot ; 19 pour 1 M$ ou plus (gros lot + 18
Maxmillions) ; 116 pour 10 000 $ ou plus (on ajoute 90 Maxplus et les 7 combinaisons 6/7+C, dont
le lot n'est jamais descendu sous 47 073 $ dans les 74 tirages observés).

Autres jeux, pour « au moins 10 000 $ », par dollar misé : Lotto Max du 29 décembre 1 sur
1,73 million ; Québec 49 (1 $ la ligne, 6/6 et 5/6+C) 1 sur 2,0 millions ; Québec Max 1 sur
2,1 millions ; Lotto 6/49 du 30 décembre 1 sur 4,0 à 4,5 millions. Pour « au moins 10 M$ », seul
le gros lot du Lotto Max compte ; la Boule d'or à 18 M$ donne environ 1 chance sur 130 millions
par participation (hypothèses de la section 3).

### Gagner « n'importe quel montant »

Lignes de `lignes/2026-12-29-lotto-max.md`, prises dans l'ordre. Les trois premières rangées
viennent de la simulation (2 000 000 de tirages) ; les suivantes du calcul 1 − (1 − p)^lignes.

| Résultat | 1 participation (6 $) | 3 participations (18 $) | 4 participations (24 $) | 10 participations (60 $) |
|---|---|---|---|---|
| Au moins un lot (le plus souvent une participation gratuite) | 16,9 % | 45,4 % | 56,7 % | 91,7 % |
| Au moins 20 $ en argent | 2,9 % | 8,7 % | 11,6 % | 27,8 % |
| **Plus d'argent gagné que misé** | 2,9 % | 8,7 % | 0,8 % | 0,7 % |
| Environ 100 $ ou plus (5/7 ou mieux) | 1 sur 1 577 | 1 sur 526 | 1 sur 395 | 1 sur 158 |
| Environ 1 000 $ ou plus (5/7+C ou mieux) | 1 sur 24 794 | 1 sur 8 265 | 1 sur 6 199 | 1 sur 2 480 |
| 10 000 $ ou plus | 1 sur 288 329 | 1 sur 96 110 | 1 sur 72 083 | 1 sur 28 833 |

Lecture de la rangée « plus d'argent gagné que misé » (`portefeuille.net_gain`) : le petit lot
en argent est de 20 $. Il dépasse la mise jusqu'à 3 participations (18 $), avec un gain net de
14 $, 8 $ puis 2 $. À partir de 4 participations (24 $), un seul lot de 20 $ ne couvre plus la
mise : il en faut deux, ou un lot plus gros, et la chance tombe sous 1,5 %. Simplifications : lots
variables pris à leur moyenne officielle ; participations gratuites comptées pour 0 $.

Même calcul au Lotto 6/49 (lignes du 30 décembre) : 1 ligne 3,1 % ; 2 lignes 3,7 % ; 3 lignes
5,6 % ; 4 lignes et plus, moins de 1 %.

Ce qui revient le plus couramment : les petits lots (4/7, 3/7+C, 4/7+C, 5/7) rapportent 0,67 $ par
participation de 6 $, plus une participation gratuite sur 7,0 (chiffres de la page officielle).
Avec 10 000 $ de mises (1 666 participations), cela fait environ 1 100 $ en argent et environ
240 participations gratuites ; le reste du retour moyen de 66 à 69 % vient de lots de tête très
rares.

À valider : 18 Maxmillions et 90 Maxplus (capture d'écran de l'application) ; les autres jeux de
Loto-Québec (Extra, Grande Vie, Banco, gratteux) n'ont pas été analysés.
