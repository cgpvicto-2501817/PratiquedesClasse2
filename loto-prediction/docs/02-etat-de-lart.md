# 02 — État de l'art (ce qui existe déjà)

> **Avertissement d'honnêteté :** cette liste vient de connaissances générales, sans recherche web
> dans cette session. Les références doivent être **vérifiées** avant d'être citées (plan, étape 2).
> Rien ici n'est présenté comme une citation exacte.

## 1. Approches « statistiques » courantes (sites, applications, « générateurs »)
| Approche | Principe | Verdict scientifique |
|---|---|---|
| Numéros chauds | Jouer les plus fréquents récemment | Aucun pouvoir prédictif (indépendance des tirages) |
| Numéros en retard | Jouer les absents depuis longtemps | Faute du joueur : aucun « rattrapage » |
| Paires / triplets fréquents | Co-occurrences observées | Bruit attendu sur de petits échantillons |
| Roues (wheeling) | Couvrir plusieurs combinaisons avec garanties partielles | **Mathématiquement valide** pour *garantir un petit lot si certains numéros sortent*, mais l'espérance totale reste identique ou pire (plus de billets) |
| Filtres (somme, pair/impair, étendue) | Écarter les combinaisons « improbables » | Réduit le *nombre* de combinaisons jouées, pas leur probabilité individuelle ; utile seulement pour le point C |
| Analyse de cycles / astrologie / numérologie | Motifs symboliques | Aucun fondement |

## 2. Approches « machine learning »
- Réseaux récurrents (LSTM), forêts aléatoires, etc. appliqués aux historiques : des publications et billets de blogue existent ; les résultats « positifs » rapportés viennent typiquement de **fuite du futur**, de surapprentissage ou d'absence de correction pour tests multiples.
- Résultat théorique : si la cible est uniforme et sans dépendance, aucune erreur de prédiction ne peut descendre sous celle du hasard.
- Le banc d'essai de ce projet reproduit le protocole qu'une étude sérieuse devrait suivre.

## 3. Approches « exploitation de défauts » (niveau B)
- **Générateurs pseudo-aléatoires faibles** : prévisibles si la graine ou l'algorithme sont connus.
- **Jeux à gratter mal conçus** : information fuitée par la structure imprimée.
- **Équipement physique biaisé** : cas historiques surtout en casino ; pas de cas public crédible pour le 6/49 canadien.
- **Rachat massif de combinaisons** lors de cagnottes énormes (syndicats, cas australien et américain documentés) : mathématiquement logique, réalisable seulement avec un capital considérable et soumis aux règles des loteries.

## 4. Approche « partage du gros lot » (niveau C)
- Littérature d'économie du jeu (p. ex. Clotfelter et Cook sur la faute du joueur dans les loteries ; travaux sur la « conscious selection » dans les loteries à partage) : les joueurs choisissent des numéros de façon prévisible, ce qui rend certaines combinaisons moins partagées.
- C'est la **seule** forme d'« optimisation » avec une base théorique solide, et elle ne touche que le montant en cas de gain.

## 5. Ressources à consulter pour l'étape 2 (à valider)
- Règlement officiel et grille de probabilités du Lotto 6/49 (Loto-Québec / Loteries canadiennes) : probabilités publiées par rang, taux de retour aux joueurs.
- Historique officiel des tirages (source de données de l'étape 1).
- Articles sur la faute du joueur dans les loteries (économie comportementale).
- Documentation publique des cas de truquage de générateurs et des mesures correctives.
- Tests de qualité de générateurs aléatoires (batteries type NIST SP 800-22, Dieharder) comme modèle de test pour le niveau B.

## 6. Ce que ce projet apporte de neuf
Pas un nouvel algorithme de prédiction, mais un **protocole d'évaluation reproductible** : walk-forward strict, hypothèse nulle exacte (loi hypergéométrique), correction de Bonferroni, contrôle négatif (loterie honnête) et positif (loterie truquée). N'importe quelle idée de stratégie peut être branchée dans `strategies.py` et jugée équitablement.
