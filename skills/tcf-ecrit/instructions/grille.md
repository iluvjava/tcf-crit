# Écrire la grille secrète d'un sujet

La grille dit ce qu'une bonne copie doit contenir pour ce sujet précis. Elle sert aux relecteurs. Le candidat ne la voit pas avant d'avoir rendu sa copie.

## 1. Avant d'écrire

1. Lire la grille de référence de la même tâche : `python3 <base>/scripts/exemples.py grille --tache N`.
2. Lire `information/bareme.md`, sections 2 et 3, pour savoir ce qui sépare les niveaux NCLC.
3. Relire la consigne et souligner chaque verbe d'action et chaque élément demandé.

## 2. Champs obligatoires

Écrire la grille en JSON dans `/tmp/tcf-ecrit/grille.json` avec ces champs :

| Champ | Contenu |
|---|---|
| `tache` | 1, 2 ou 3 |
| `origine` | `authentique` avec la clé `tache:id`, ou `genere` avec la catégorie |
| `type_de_texte` | Le genre attendu |
| `destinataire` | Qui lit, et la relation avec l'auteur |
| `registre` | Tutoiement ou vouvoiement, niveau de langue |
| `but` | Les actes de parole demandés |
| `contenu_attendu` | Liste des éléments que la consigne exige, un par ligne |
| `forme_attendue` | Formules, temps verbaux, organisation |
| `pieges` | Les écarts probables pour ce sujet |
| `ce_qui_distingue_les_niveaux` | Une ligne pour NCLC 5-6, une pour NCLC 7-8, une pour NCLC 9-10+ |
| `eliminatoire` | Les cas de « A1 non atteint » applicables à ce sujet |

## 3. Règles d'écriture

- Tirer chaque élément de `contenu_attendu` d'un mot de la consigne. Aucun élément inventé.
- Traiter une parenthèse du type « (lieu, date, prix, etc.) » comme une liste d'exemples : exiger que la plupart soient traités, pas tous.
- Séparer ce que la consigne exige de ce qui améliore la copie. Seul le premier groupe va dans `contenu_attendu`.
- Formuler chaque piège comme un fait observable dans une copie.
- Lier `ce_qui_distingue_les_niveaux` aux descripteurs de `information/bareme.md`, avec des indices propres au sujet.
- Tâche 1 : préciser le registre exact et les formules d'ouverture et de clôture attendues.
- Tâche 2 : préciser les temps du récit et la part de commentaire ou d'opinion demandée.
- Tâche 3 : résumer en une ligne la thèse de chaque document ; exiger une première partie neutre et reformulée, une seconde partie argumentée ; inscrire la recopie de phrases des documents dans `eliminatoire`.
- Ne pas écrire de copie modèle dans la grille.

## 4. Après l'écriture

- Faire vérifier la grille : flux A ou B de `instructions/agents.md`.
- Intégrer les remarques signalées par au moins deux relecteurs, et celles d'un seul relecteur si elles montrent une erreur de fait.
- Garder la grille secrète jusqu'à la copie. Après le retour, résumer ce que la consigne attendait si le candidat le demande ou si le niveau de détail est « Élevé ».
