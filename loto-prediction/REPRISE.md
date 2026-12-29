# Pour reprendre le travail (état au 2026-12-28, 22 h, heure de Montréal)

Tout est sur la branche `claude/lottery-strategy-analysis-angk52` du dépôt
`cgpvicto-2501817/PratiquedesClasse2`, dossier `loto-prediction/`.

## 1. Où lire quoi
| Besoin | Fichier |
|---|---|
| Les lignes du Lotto Max du mardi 29 décembre 2026 (10 participations de 4 lignes, dans l'ordre) | `lignes/2026-12-29-lotto-max.md` |
| Les lignes du Lotto 6/49 du mercredi 30 décembre 2026 (8 lignes, dans l'ordre) | `lignes/2026-12-30-lotto-649.md` |
| Les lignes du Lotto 6/49 du samedi 2 janvier 2027 (8 lignes, dans l'ordre) | `lignes/2027-01-02-lotto-649.md` |
| Toute l'analyse de cette étape : règles officielles, comparaison par dollar, répartition, numéros peu joués, hypothèses testées, limites | `docs/09-optimisation-chances.md` |
| Conclusion générale du projet (prédiction : arrêt) | `docs/06-rapport-final.md` |
| Vue d'ensemble et résultats | `README.md` |

## 2. Ce qui est établi
- Aucune méthode ne prédit les numéros. La chance du gros lot est N lignes / 133 784 560 au
  Lotto Max et N / 13 983 816 au 6/49.
- Règles vérifiées sur le site officiel de Loto-Québec le 2026-12-28 (`docs/09`, section 2) :
  Lotto Max = 6 $ pour 4 lignes de 7 numéros sur 52, fermeture des mises à 22 h 30 ; Maxplus et
  Maxmillions demandent les 7 numéros exacts et se partagent.
- Les calculs de chances du projet retrouvent exactement le tableau officiel (9 catégories).
- Des lignes bien réparties gagnent « au moins un lot » plus souvent que des lignes au hasard
  (par exemple 56,7 % contre 50,4 % pour 16 lignes au Lotto Max), sans changer la chance du gros lot.
- Les lignes données avant le 2026-12-28 (13 au Lotto Max, 5 + 5 au 6/49) sont **à ne plus
  utiliser** : elles se recoupaient trop.

## 2 bis. Ce qui a été joué (information fournie par l'utilisateur)
- Lotto Max du 2026-12-29 : participations 1 à 4 de `lignes/2026-12-29-lotto-max.md`, soit
  16 lignes pour 24 $, achetées le 2026-12-28 dans l'application ; Extra non joué.
- Contrôle fait par l'IA sur la capture d'écran du billet : les 16 lignes sont identiques à celles
  du fichier, et la date du tirage est la bonne. Le numéro de confirmation n'est pas recopié ici.
- Ce billet : gros lot 1 chance sur 8 361 535 ; au moins un lot 56,7 % ; au moins 20 $ en argent
  11,6 % ; plus d'argent gagné que misé 0,8 % ; 10 000 $ ou plus 1 chance sur 72 083
  (`docs/09`, section 9).
- À faire après le tirage : comparer le billet aux résultats officiels.

## 3. Ce qui reste à valider par une personne
- Le nombre de participations et l'achat : décisions de l'utilisateur, aucun montant recommandé.
- La saisie des numéros dans l'application (relire chaque ligne avant « Acheter »).
- Hypothèses de ventes et nombre de boules de la Boule d'or (`docs/09`, section 3).
- Fonctionnement de l'option « Québec Max » dans l'application ; l'« Extra » n'a pas été analysé.
- Les lignes du 6/49 du samedi 2 janvier 2027 (`lignes/2027-01-02-lotto-649.md`) utilisent la popularité au 2026-12-26 ; à recalculer après le tirage du 30 décembre si on veut des données à jour.

## 4. Refaire les calculs sur un PC
```bash
cd loto-prediction
pip install numpy
export PYTHONPATH=src                      # Windows PowerShell : $env:PYTHONPATH = "src"
python -m unittest discover -s tests       # tous les tests
python -m loto.comparaison                 # tableau par dollar des trois jeux
python -m loto.modele --jeu max            # popularité des numéros du Lotto Max (--jeu 649 pour le 6/49)
python -m loto.portefeuille --jeu max --lignes 16 --pistes          # 4 participations
python -m loto.portefeuille --jeu 649 --lignes 5 --date 2027-01-02 --pistes
python -m loto.lottomax                    # uniformité et stratégies sur le Lotto Max
```
Mettre les données à jour après un tirage (demande l'accès réseau à lotteryextreme.com et
lotteryguru.com) :
```bash
python -m loto.scrape --jeu 649 --start 2026-12 --end 2027-01 --out data/tirages.csv
python -m loto.scrape --jeu max --start 2026-12 --end 2027-01 --out data/lottomax_2019_2026.csv
python -m loto.scrape_lots --pages 2       # lots du 6/49
python -m loto.scrape_lots_max --pages 2   # lots du Lotto Max
```

## 5. Environnement de la session infonuagique
- Hôtes autorisés dans l'environnement « Yahya-Phone-Claude » : `www.lotteryextreme.com`,
  `lotteryguru.com`, `www.lotoquebec.com`, `loteries.lotoquebec.com`.
- La connexion d'un ordinateur à la session n'est pas disponible pour ce compte (réglage de
  l'organisation).

## 6. Suites possibles (non faites)
- Comparer les lignes du 29 décembre, du 30 décembre et du 2 janvier aux résultats des tirages.
- Contrôle positif du modèle de popularité (ventes simulées avec popularités connues).
- Réplication pré-enregistrée de la piste « fréquences trop égales depuis 2019 » sur un autre jeu
  à générateur électronique (Québec 49, Québec Max, Grande Vie).
