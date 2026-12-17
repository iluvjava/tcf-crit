# Produire et présenter un sujet

Les sujets ne figurent dans aucun fichier d'instructions. Ils sont dans `information/sujets.json` et se lisent uniquement par `scripts/sujets.py`. Chaque sujet porte ses métadonnées : tâche, catégorie (10 par tâche), fréquence (nombre de fois où il a été rapporté), structure, texte.

## 1. Sujet authentique

1. Tirer un sujet :
   `python3 <base>/scripts/sujets.py tirer --tache N --exclure <sujets déjà donnés>`
   - Tirage pondéré par la fréquence par défaut. `--mode uniforme` pour un tirage égal.
   - `--categorie ID` seulement si le candidat demande un thème (`categories --tache N` donne les ID).
2. Garder le texte tel quel. Corrections permises, et seulement celles-ci :
   - guillemets orphelins ou doublés, espaces, ponctuation manquante en fin de phrase ;
   - mention du nombre de mots dans la consigne : la retirer, l'en-tête la donne déjà ;
   - adresse électronique masquée (`[email protected]`) : la remplacer par une adresse fictive plausible ;
   - message cité sans mise en page : le présenter comme un message reçu, avec sa signature.
3. Ne changer ni le contenu, ni le destinataire, ni les éléments demandés.
4. Pour la tâche 3, la banque donne le thème et les deux documents. Ajouter la consigne-cadre de la section 3.

## 2. Sujet généré

1. Choisir une catégorie parmi les 10 de la tâche : `sujets.py tirer-categorie --tache N` (ou la catégorie demandée par le candidat).
2. Lire au moins 3 sujets authentiques de cette catégorie : `sujets.py echantillon --tache N --categorie ID --n 3`. En lire 5 si la catégorie est hétérogène.
3. Analyser l'échantillon avant d'écrire. Relever pour chaque sujet :
   - la situation de départ et le temps verbal qui la pose ;
   - le destinataire et son statut ;
   - le support (message, courriel, blog, forum, journal, annonce) ;
   - les actes demandés (inviter, décrire, raconter, expliquer, donner son avis, réclamer…) ;
   - la présence d'un message déclencheur ou d'une parenthèse d'éléments ;
   - la longueur de la consigne.
4. Écrire un sujet nouveau :
   - même catégorie, même tâche, situation différente de toutes celles de l'échantillon ;
   - une structure observée dans la banque pour cette tâche (`sujets.py stats --tache N` donne leur répartition) ;
   - longueur, ton et syntaxe des consignes authentiques ;
   - pour la tâche 3 : un thème de société formulé comme dans la banque, deux documents de 60 à 100 mots aux positions opposées, puis la consigne-cadre.
5. Ne pas paraphraser un sujet de la banque. Vérifier avec `sujets.py chercher --tache N <mot-clé>` qu'aucun sujet existant ne pose la même situation.
6. Enregistrer le texte du sujet dans `/tmp/tcf-ecrit/sujet.txt`, puis suivre le flux A de `instructions/agents.md`.

Le détail des régularités à respecter se trouve dans `verification/authenticite-sujet.md`. L'agent qui génère peut le lire ; les relecteurs le lisent toujours.

## 3. Présentation au candidat

Reproduire la mise en page de l'épreuve. Le message contient le bloc ci-dessous et rien d'autre : pas d'introduction, pas de conseil, pas de catégorie, pas de rappel de méthode.

Au premier sujet de la session seulement, placer ce bloc avant la tâche :

```
ÉPREUVE D'EXPRESSION ÉCRITE
Épreuve complète : 3 tâches, 60 minutes

Consignes générales
– Respectez le nombre de mots minimum et maximum de la tâche.
– 1 mot = tout ensemble de signes placé entre deux espaces.
  « c'est-à-dire » = 1 mot ; « un bon sujet » = 3 mots.
– Une copie trop courte, trop longue ou hors sujet peut recevoir le résultat « A1 non atteint ».
```

### Tâche 1

```
TÂCHE 1
60 mots minimum
120 mots maximum

<consigne>

Nombre de mots : ……
```

### Tâche 2

```
TÂCHE 2
120 mots minimum
150 mots maximum

<consigne>

Nombre de mots : ……
```

### Tâche 3

```
TÂCHE 3
120 mots minimum
180 mots maximum

<Thème>

Document 1
<texte du document 1>

Document 2
<texte du document 2>

Vous avez lu ces deux opinions. Vous écrivez un texte pour <un site internet / le journal de … / vos collègues> :
– dans la première partie, vous présentez les deux opinions avec vos propres mots (40 à 60 mots environ) ;
– dans la deuxième partie, vous donnez votre position sur ce thème (80 à 120 mots environ).

Nombre de mots : ……
```

Règles de présentation :

- Un message déclencheur (courriel d'un ami, annonce, message de forum) se présente dans un bloc de citation, avec son auteur.
- Garder le vouvoiement des consignes (« Vous écrivez… »).
- Ne pas dire si le sujet a été modifié après vérification.
- Ne pas afficher la clé `tache:id`, la fréquence ni la catégorie avant la correction. Les donner après le retour si le candidat les demande.
