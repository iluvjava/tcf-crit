# Protocole : la grille est-elle juste pour ce sujet ?

Une grille est juste si un correcteur du TCF, devant le même sujet, attendrait les mêmes choses : ni plus, ni moins.

## 0. Étalonnage

Lire la grille de référence de la tâche : `python3 <base>/scripts/exemples.py grille --tache N`. Lire `<base>/information/regles-tcf.md`, sections 1, 3 et 5.

## 1. Contrôles

### Fidélité à la consigne

- Chaque élément de `contenu_attendu` correspond à un mot de la consigne.
- Chaque demande de la consigne figure dans `contenu_attendu`.
- Les éléments d'une parenthèse terminée par « etc. » sont traités comme des exemples.
- Le destinataire et le registre de la grille sont ceux que la consigne impose.
- Le type de texte est celui que la consigne nomme.

### Conformité au TCF

- Les limites de mots sont celles de la tâche.
- Le champ `eliminatoire` ne cite que des cas de la liste officielle.
- La grille n'exige aucune structure que la tâche n'exige pas (par exemple un titre en tâche 1, ou trois arguments en tâche 2).
- Tâche 3 : la grille exige deux parties, une première partie neutre et reformulée, une position argumentée, et l'absence de phrases recopiées.

### Niveaux

- `ce_qui_distingue_les_niveaux` suit les descripteurs de `<base>/information/bareme.md`.
- Les indices NCLC 7-8 sont atteignables dans la limite de mots.
- Aucun indice ne récompense la longueur ou les mots rares pour eux-mêmes.
- Aucun contenu précis n'est exigé pour un niveau élevé : seule la qualité change.

### Équité

- La grille accepte toute réponse plausible à la situation, pas une seule histoire.
- La grille ne suppose ni pays, ni âge, ni métier chez le candidat.
- Les pièges sont des faits observables dans une copie.

### Forme

- Tous les champs obligatoires de `<base>/instructions/grille.md` sont présents.
- La grille ne contient pas de copie modèle.
- La grille tient en moins de 300 mots.

## 2. Défauts fréquents

- Exiger tous les éléments d'une parenthèse d'exemples.
- Ajouter des attentes absentes de la consigne (une date limite, un titre, une concession) dans `contenu_attendu`.
- Confondre le registre : vouvoiement de politesse pour un ami, ou tutoiement pour un service clientèle.
- Oublier la seconde demande d'une tâche 2 (l'avis, l'explication).
- Tâche 3 : attendre l'avis du candidat dès la première partie.

## 3. Rapport attendu

Une liste de défauts, du plus important au moins important. Pour chacun : le champ visé, le défaut, la correction proposée. Si la grille est juste : « Grille conforme ».
