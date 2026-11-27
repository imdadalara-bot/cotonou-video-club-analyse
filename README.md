<p align="center">
  <img src="images/00_banniere.png" alt="Cotonou Vidéo Club : analyse des usages clients" width="100%">
</p>

# Cotonou Vidéo Club : analyse des usages et comportements clients

Analyse descriptive d'une base de données MySQL de location de films, pour comprendre **quand**, **combien** et **quoi** les clients louent, et pourquoi l'un des deux magasins fait mieux que l'autre.

> Projet réalisé à SCITI (Seme City Institute of Technology and Innovation) dans le cadre du Bachelor en Digitalisation et Science des Données, en décembre 2025.
> **Auteurs :** Souraka HAMIDA & Imdad ALARA

📄 **[Lire le rapport complet (PDF, 19 pages)](rapport/Rapport_Cotonou_Video_Club.pdf)**

---

## Problématique

> *Quels sont les usages et comportements des clients du Cotonou Vidéo Club, et comment ces comportements varient-ils entre les deux magasins (Lethbridge et Woodridge) ?*

Sous-questions traitées :
- À quel moment les clients louent-ils (mois, jour, heure, période du mois) ?
- À quelle fréquence reviennent-ils ?
- Quels films et quelles catégories préfèrent-ils ?
- Combien dépensent-ils ?
- Quelles différences entre les deux magasins ?

## Données

| Élément | Détail |
|---|---|
| Base | MySQL `cvc` : tables `customer`, `rental`, `payment`, `film`, `category`, `actor`, `store` |
| Volume | 599 clients · 16 044 locations · 958 films |
| Période | 24 mai 2005 au 14 février 2006 (266 jours) |
| Méthode | Requêtes SQL (jointures, agrégations, regroupements), statistiques descriptives, comparaisons entre segments et magasins |

## Résultats clés

### 1. Une forte saisonnalité estivale
Le mois de juillet 2005 concentre à lui seul **41,8 %** des locations. La fin du mois est aussi **72 % plus active** que le début, probablement à cause des jours de paie.

<img src="images/01_evolution_mensuelle.png" alt="Évolution mensuelle des locations" width="100%">

### 2. Une activité régulière toute la semaine
Chaque jour représente entre 13,7 % et 15,4 % des locations. Le pic horaire se situe à **15 h** (887 locations).

<img src="images/02_activite_hebdomadaire.png" alt="Activité par jour de la semaine" width="100%">

### 3. Une clientèle très fidèle
**97,5 %** des clients inscrits sont actifs. Les réguliers (21 à 30 locations) forment le cœur de la clientèle, et les VIP (30 locations et plus) représentent plus d'un client sur cinq.

<img src="images/03_segmentation_clients.png" alt="Segmentation des clients" width="100%">

### 4. Des films gardés environ une semaine
**43,9 %** des locations durent 4 à 7 jours. Le taux de non-retour n'est que de **1,14 %**.

<img src="images/04_duree_locations.png" alt="Durée des locations" width="100%">

### 5. Le grand public domine
Sports, Animation et Action arrivent en tête. Music, Travel et Horror sont en retrait. Les films tout public (G, PG, PG-13) représentent 59,7 % des locations.

<img src="images/05_categories.png" alt="Locations par catégorie" width="100%">

### 6. La tranche 4 à 5,99 $ est la plus rentable
Elle représente 31,8 % des transactions mais **39,7 % du chiffre d'affaires**.

<img src="images/06_tranches_prix.png" alt="Revenus par tranche de prix" width="100%">

### 7. Lethbridge surperforme Woodridge
Lethbridge a plus de clients, plus de locations et **21,7 % de chiffre d'affaires en plus**, pour un nombre de locations par client presque identique.

<img src="images/07_comparaison_magasins.png" alt="Comparaison des deux magasins" width="100%">

### 8. Une clientèle internationale
Les clients viennent de 20 pays, avec l'Inde et la Chine en tête. Le catalogue est proposé en 6 langues.

<img src="images/08_top_pays.png" alt="Top 5 des pays clients" width="100%">

## Recommandations

| Axe | Actions proposées |
|---|---|
| **Catalogue** | Renforcer Sports, Animation, Action et les films PG ; relancer ou réduire Music, Travel et Horror |
| **Fidélisation** | Programme VIP pour les 134 gros clients ; offre « 3 films pour 10 $ » pour les réguliers ; réactiver les 15 clients inactifs |
| **Opérations** | Plus de personnel à 15 h, en fin de mois et en juillet-août ; relance automatique à J+7 pour passer sous 1 % de non-retour |
| **Woodridge** | Reprendre les bonnes pratiques de Lethbridge ; adapter le stock aux préférences locales (Action, Games) |
| **International** | Plus de films en mandarin et avec sous-titres ; communication ciblée vers les communautés indienne, chinoise et taïwanaise |

## Limites
- Période courte (266 jours), donc pas de cycle annuel complet
- Pas de données démographiques ni de données de satisfaction
- Données de 2005-2006, avant l'arrivée du streaming

## Structure du dépôt

```
cotonou-video-club-analyse/
├── rapport/
│   └── Rapport_Cotonou_Video_Club.pdf   # rapport d'analyse complet
├── images/                              # graphiques du README
└── scripts/
    └── generer_graphiques.py            # régénère les graphiques à partir des résultats
```

Pour régénérer les graphiques :

```bash
pip install matplotlib numpy
python scripts/generer_graphiques.py images
```

## Compétences mobilisées

`SQL` · `MySQL` · `Analyse descriptive` · `Segmentation client` · `Visualisation de données` · `Python (matplotlib)` · `Recommandations business`

---

**Contact :** Imdad ALARA · [LinkedIn](https://www.linkedin.com/in/imdad-alara-530a97380) · imdadalara@gmail.com
