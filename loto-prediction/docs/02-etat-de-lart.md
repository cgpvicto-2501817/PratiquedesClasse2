# 02 — État de l'art (ce qui existe déjà), références vérifiées

Vérification faite le 2026-12-06 par recherche web.

> **Portée de la vérification.** Chaque référence a été contrôlée sur des résultats de recherche
> (notices bibliographiques, résumés, articles de presse). **Aucun texte intégral n'a été lu** : le
> réseau de la session ne permettait pas d'ouvrir ces sites. « Confirmé » veut donc dire : la
> référence existe et son résumé dit bien ce qui est rapporté ici.

Légende : ✅ confirmé · ⚠️ confirmé en partie ou par une source faible · ❌ non vérifié.

## 1. Les joueurs croient aux séries : faute du joueur et main chaude
| Affirmation | Statut | Référence |
|---|---|---|
| Les gens attribuent aux petits échantillons les propriétés des grands | ✅ | Tversky et Kahneman (1971), « Belief in the law of small numbers », *Psychological Bulletin* 76(2), 105–110. Volume et pages cités de mémoire par l'outil de recherche. |
| La « main chaude » comme mauvaise lecture de suites aléatoires | ✅ avec réserve | [Gilovich, Vallone et Tversky (1985)](https://www.causeweb.org/cause/node/5621), *Cognitive Psychology* 17, 295–314. **Conclusion contestée** pour le basketball par Miller et Sanjurjo (2018, *Econometrica*) ; sans effet sur une loterie, où les tirages sont indépendants par construction. |
| Après la sortie d'un numéro, les joueurs misent moins dessus, puis y reviennent en quelques mois | ✅ | [Clotfelter et Cook (1993)](https://ideas.repec.org/a/inm/ormnsc/v39y1993i12p1521-1525.html), « Notes: The "Gambler's Fallacy" in Lottery Play », *Management Science* 39(12), 1521–1525. Jeu quotidien à 3 chiffres du Maryland, pas un loto 6/49. |
| Même effet, plus faible, dans un jeu à partage (New Jersey) | ✅ | [Terrell (1994)](https://ideas.repec.org/a/kap/jrisku/v8y1994i3p309-17.html), *Journal of Risk and Uncertainty* 8(3), 309–317. |

Ces travaux portent sur le **comportement des joueurs**. Aucun ne montre que les numéros chauds ou en retard prédisent un tirage.

## 2. Les joueurs ne choisissent pas au hasard (base du « faible partage »)
| Affirmation | Statut | Référence |
|---|---|---|
| Les joueurs ne choisissent pas leurs numéros uniformément (« conscious selection ») | ✅ | [Farrell, Hartley, Lanot et Walker (2000)](https://ideas.repec.org/a/bes/jnlbes/v18y2000i2p228-41.html), *Journal of Business & Economic Statistics* 18(2), 228–241. Ordre des auteurs variable selon les notices. |
| Préférence pour les numéros à valeur personnelle et pour le centre de la grille ; numéros répartis assez également | ✅ | [Wang, Potter van Loon, van den Assem et van Dolder (2016)](https://www.cambridge.org/core/journals/judgment-and-decision-making/article/number-preferences-in-lotteries/47BA27051627CEED421AD3AEE255521E), « Number preferences in lotteries », *Judgment and Decision Making* 11(3), 243–259. Loto néerlandais, accès libre. |
| Les motifs sur la grille (lignes, zigzags, symétries) sont très surjoués ; éviter les choix populaires augmente le gain quand on gagne | ⚠️ | Henze et Riedwyl (1998), *How to Win More*, existence du livre confirmée par une source faible ; contenu rapporté par un [article de Plus Magazine](https://plus.maths.org/content/comment/3353). |
| Les numéros consécutifs sont surjoués | ❌ | Hypothèse utilisée par `generer.py`, non vérifiée dans une source. |

Notre propre mesure (`docs/05`) va dans le même sens : petits numéros surjoués, lot du 4/6 de 106 $ contre 63 $.

## 3. Cas réels d'exploitation d'un défaut
| Affirmation | Statut | Référence |
|---|---|---|
| Eddie Tipton, directeur de la sécurité informatique de la Multi-State Lottery Association, a truqué un générateur de nombres aléatoires ; condamné en 2015, puis jusqu'à 25 ans de prison en 2017 | ✅ | [NBC News](https://www.nbcnews.com/news/us-news/former-lottery-executive-gets-25-years-rigging-numbers-four-states-n795056), [The Register](https://www.theregister.com/2017/08/23/florida_judge_gives_lottery_scammer_more_private_time/), [Wikipédia](https://en.wikipedia.org/wiki/Hot_Lotto_fraud_scandal). Le générateur donnait des résultats prévisibles certains jours de l'année. |
| Mohan Srivastava, statisticien de Toronto, a trouvé en 2003 un défaut dans un billet à gratter « Tic-Tac-Toe » de l'Ontario | ✅ presse | [Gizmodo](https://gizmodo.com/5748942/how-a-statistician-beat-scratch-lottery-tickets), [FlowingData](https://flowingdata.com/2011/02/07/statistician-cracks-the-scratch-lottery-code/), tous dérivés d'un article de WIRED (2011). Taux de réussite rapportés variables (70 à 95 %). [CTV](https://www.ctvnews.ca/mobile/has-an-ontario-man-figured-out-how-to-beat-the-lottery-1.603928) cite un dirigeant d'OLG niant tout problème. |
| Le syndicat de Stefan Mandel a visé les 7 059 052 combinaisons du 6/44 de Virginie en février 1992 et touché environ 27 millions $ | ✅ avec écarts | [Roanoke Times, 1992](https://scholar.lib.vt.edu/VA-news/ROA-Times/issues/1992/rt9202/920225/02250233.htm), [The Hustle](https://thehustle.co/the-man-who-won-the-lottery-14-times). La presse de l'époque parle d'au moins 5,6 millions de billets réellement achetés. Légal alors, interdit depuis. |
| Roulettes de casino biaisées | ❌ | Non vérifié. |

Aucun de ces cas ne concerne le Lotto 6/49, et tous ont été corrigés ou interdits. Le premier supposait un accès interne et constitue un crime.

## 4. Le jeu lui-même : Lotto 6/49
| Affirmation | Statut | Référence |
|---|---|---|
| Probabilité du gros lot : 1 sur 13 983 816 | ✅ | Calcul C(49,6) ; [Wikipédia](https://en.wikipedia.org/wiki/Lotto_6/49). |
| Premier tirage le 12 juin 1982 | ✅ | [Communiqué des 35 ans](https://newswire.ca/fr/news-releases/35-ans-de-gagnants-la-populaire-loterie-lotto-649-celebre-ses-35-ans-aujourdhui-627977163.html). |
| Passage du boulier à un générateur de nombres aléatoires le 14 mai 2019 | ⚠️ | [Wikipédia](https://en.wikipedia.org/wiki/Lotto_6/49) et un [article de 2019 sur Loto Atlantique](https://ca.news.yahoo.com/atlantic-lottery-retiring-balls-pick-192000753.html). Aucune déclaration officielle de la Société de la loterie interprovinciale trouvée. |
| Nouveau format depuis le 14 septembre 2022 : gros lot classique fixe de 5 millions $, tirage « Boule d'or » à partir de 10 millions $, +2 millions $ par tirage, maximum 68 millions $ ; 1 chance sur 6,6 de gagner un lot | ✅ presse | [CTV](https://toronto.ctvnews.ca/new-lotto-6-49-draw-starts-next-week-and-these-are-the-rules-1.6061858), [Global News](https://globalnews.ca/news/9113877/new-lotto-6-49). |
| Répartition du fonds des lots entre 5/6+C, 5/6 et 4/6 | ❌ | Les sources trouvées se contredisent et datent d'anciens formats. Les conditions officielles du jeu n'ont pas été trouvées. Nos données montrent seulement que les rapports entre ces trois cagnottes sont constants. |

## 5. Méthodes vendues ou publiées pour « prédire »
| Affirmation | Statut | Référence |
|---|---|---|
| Les roues (wheeling) sont des recouvrements combinatoires ; elles garantissent un petit lot sous condition, sans changer l'espérance d'un billet | ⚠️ | [Wikipédia](https://en.wikipedia.org/wiki/Lottery_wheeling), article signalé comme manquant de sources. Un [article arXiv de 2026](https://arxiv.org/abs/2603.24170) traite d'un recouvrement (49, 6, 5). |
| Des études rigoureuses de réseaux de neurones (LSTM) appliqués au loto existent | ❌ **corrigé** | La recherche n'a trouvé **aucune étude évaluée par des pairs**, seulement des billets de blogue et des dépôts de code, sans comparaison au hasard. La version précédente de ce document parlait de « publications » : c'était trop affirmatif. |
| Tests de qualité d'un générateur : NIST SP 800-22 Rév. 1a (2010), 15 tests | ✅ | [NIST](https://www.nist.gov/publications/statistical-test-suite-random-and-pseudorandom-number-generators-cryptographic?pub_id=906762). Conçus pour des suites de bits à usage cryptographique. |
| Dieharder (R. G. Brown) comme autre batterie de tests | ❌ | Non vérifié. |

## 6. Ce que ce projet apporte
Un **protocole d'évaluation reproductible** (walk-forward, hypothèse nulle exacte, correction pour tests multiples, contrôles négatif et positif) appliqué à 1 870 vrais tirages, et une mesure de la popularité des numéros sur le 6/49 canadien. Conclusion dans `docs/06-rapport-final.md`.

## Bilan de la vérification
- **Confirmé :** 13 affirmations, dont toutes celles sur lesquelles repose la conclusion du projet.
- **Confirmé en partie :** 3 (date de 2019, livre de Henze et Riedwyl, roues).
- **Non vérifié :** 4 (numéros consécutifs, roulettes, répartition du fonds des lots, Dieharder).
- **Corrigé :** 1 (études sur les réseaux de neurones).
