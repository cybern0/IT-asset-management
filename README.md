# IT-asset-management — Gestion de parc informatique

Application web de gestion de parc informatique : suivi du matériel, des attributions et affectations aux agents,
des consommables et de leur historique, avec traçabilité complète des opérations.

> Dépôt : https://github.com/cybern0/IT-asset-management

## Structure du dépôt

```
IT-asset-management/
├── Base de données/   # scripts SQL consolidés (eparc_01_schema.sql, eparc_02_donnees_initiales.sql, eparc_03_donnees_demo.sql)
├── crud_api/          # API FastAPI, SQLAlchemy asynchrone (voir crud_api/README.md)
├── nav_ui/            # interface React / React Router v7 (voir nav_ui/README.md)
└── README.md
```

## Installation

1. Créer la base en UTF8 puis exécuter les scripts SQL **dans l'ordre** :
   `eparc_01_schema.sql` (schéma, état final, rejouable), `eparc_02_donnees_initiales.sql` (rôle ADMIN,
   permissions, catégories), `eparc_03_donnees_demo.sql` (données de démonstration, facultatif).
2. API : `cp .env.example .env`, renseigner `DATABASE_URL`, puis `uv sync` et `uv run crud-api`.
3. Interface : `npm install` puis `npm run dev`.

**Mise à jour d'une base existante** : rejouer `eparc_01_schema.sql` puis `eparc_02_donnees_initiales.sql`.
Le schéma est rejouable : il ajoute la colonne `mouvement_consommable.materiel_destination_id` et étend le
`CHECK` de `category_menu` (« Mobilier de bureau ») sans toucher aux données existantes.

## Rôles et droits

Un seul rôle est conservé : **ADMIN** (dépositaire comptable) ; le circuit de demande multi-utilisateurs
(demandes, notifications, rôles Gestionnaire et Lecture) a été retiré. Les droits restent stockés dans les
tables `permission` / `role_permission` (RBAC modulaire) : l'API et l'interface les lisent, rien n'est codé
en dur, ce qui permet de rouvrir l'application à d'autres rôles plus tard.

## Navigation

- **Tableau de bord** : vue d'ensemble du parc, répartition par services et catégories.
- **Global** : Matériel avec son **parcours complet**, Détentions, Attributions et Affectations.
- **Menus par catégorie** : les catégories du dictionnaire portent une valeur `category_menu` qui génère
  automatiquement les onglets et sous-menus — Matériel, Réseau, Consommables et stocks, Logiciels,
  **Mobilier de bureau**. Interface multilingue : français, anglais, malgache.

## Maintenance, stocks et traçabilité

- **Historique de maintenance** : chaque imprimante et chaque unité centrale dispose d'un historique
  (table `maintenance_materiel`, onglet « Maintenances » du menu Matériel) : date, changement de composant
  ou opération, valeur après changement, commentaire. Il apparaît dans le parcours du matériel.
- **Consommables et stocks** : chaque entrée et chaque sortie de cartouche (et de tout autre article en
  stock) est enregistrée avec sa date et sa quantité ; le stock courant est **calculé automatiquement**
  depuis les mouvements (vue `v_stock_article`, `GET /api/v1/stocks-courants`), aucune saisie manuelle.
  Une **sortie** peut être affectée directement à une imprimante du parc
  (`mouvement_consommable.materiel_destination_id`) : elle apparaît alors dans l'historique de ce matériel.
- **Traçabilité = vue unique** : le parcours d'un matériel porte attributions, affectations, retours,
  interventions de maintenance et sorties de stock, lus directement dans leurs tables
  (`maintenance_materiel`, `mouvement_consommable`). Il n'y a plus de journal d'audit séparé.

## Prérequis de fonctionnement

- renseigner le **chef de service** de chaque service (Administration → Services) ;
- rattacher chaque compte utilisateur à son **agent** (champ `agent_id`).

## Configuration (facultatif, côté API)

| Variable | Rôle | Défaut |
|---|---|---|
| `APP_URL` | URL de l'application, utilisée dans les liens de notification | — |
| `COUNTRY_CODE` | Indicatif pays pour les liens SMS et WhatsApp | `261` |

## Encodage (accents)

Les scripts SQL sont en UTF-8 et commencent par `SET client_encoding TO 'UTF8'` ; la base doit être créée
en UTF8 (`CREATE DATABASE parc ENCODING 'UTF8' TEMPLATE template0;`). Voir `crud_api/README.md` pour le
chargement sous Windows (`Base de données/charger.ps1`) et la vérification faite par l'API au démarrage.
