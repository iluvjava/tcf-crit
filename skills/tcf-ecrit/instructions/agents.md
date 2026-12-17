# Travail à plusieurs agents

Le but est de réduire les biais : celui qui écrit un sujet ou une grille ne les valide pas seul, et une copie reçoit trois avis indépendants.

## Rôles

| Agent | Rôle | Lit |
|---|---|---|
| A (agent principal) | Produit le sujet et la grille, parle au candidat, agrège | `instructions/` |
| B, C, D (sous-agents) | Relisent, chacun seul, sans voir l'avis des autres | `verification/`, `information/` |

Règles communes :

- Lancer B, C et D en parallèle, avec l'outil de sous-agents (Agent ou Task).
- Donner à chacun le même brief, sauf la graine (`--seed`), pour que chacun compare avec d'autres sujets de la banque.
- Passer les fichiers par leur chemin absolu. Ne pas coller le barème ni les protocoles dans le brief.
- Ne jamais transmettre à un relecteur l'avis d'un autre.
- Un seul tour de révision par sujet. Après la révision, ne pas relancer les relecteurs.
- Créer le dossier `/tmp/tcf-ecrit/` au besoin. Y écrire `sujet.txt`, `grille.json`, `copie.txt`.
- `sujet.txt` contient le texte du sujet seul, sans l'en-tête de l'épreuve. Pour la tâche 3 : le thème, « Document 1 » et son texte, « Document 2 » et son texte, sans la consigne-cadre (même forme que la sortie de `sujets.py`).

## Flux A — sujet généré

1. A écrit le sujet candidat (`sujet.txt`) et la grille (`grille.json`).
2. A prépare une série à l'aveugle par relecteur, avec une graine différente :
   `python3 <base>/scripts/sujets.py melanger --tache N --categorie ID --candidat /tmp/tcf-ecrit/sujet.txt --cle /tmp/tcf-ecrit/cle-B.json --leurres 7 --seed B > /tmp/tcf-ecrit/intrus-B.json`
   - La série contient 8 sujets : le candidat et 7 sujets authentiques de la même tâche, dont 2 de la même catégorie.
   - Le script uniformise la typographie des 8 sujets (guillemets, émojis, mentions du nombre de mots) : un sujet ne se trahit pas par sa ponctuation.
   - Le fichier `cle-*.json` reste chez A.
3. A lance B, C et D avec le brief A ci-dessous. Chaque relecteur désigne un seul intrus.
4. A compte les votes : le nombre de relecteurs qui ont désigné le candidat.
5. A applique la règle de décision ci-dessous, puis présente le sujet final.

### Règle de décision du test de l'intrus

Un relecteur qui ne voit aucune différence choisit au hasard : il désigne le candidat 1 fois sur 8. Le test ne conclut que si le nombre de votes dépasse ce que le hasard explique.

| Votes pour le candidat (sur 3) | Probabilité par hasard | Conclusion |
|---|---|---|
| 0 | 67 % | Test réussi |
| 1 | 29 % | Test réussi : un vote seul ne prouve rien |
| 2 ou 3 | 4,3 % | Le candidat est reconnaissable : le réécrire |

- Seuil : réécrire à partir de 2 votes sur 3, avec une série de 8. Le risque de réécrire à tort un sujet indiscernable est alors de 4,3 %.
- Si la série ou le nombre de relecteurs change, recalculer le seuil : `python3 <base>/scripts/sujets.py seuil --taille K --relecteurs R`. Si la commande ne rend aucun seuil, ne rien conclure du test.
- Ne jamais réduire la série : avec 4 sujets, 2 votes arrivent par hasard dans 16 % des cas ; avec 3 sujets, dans 26 % des cas.
- En cas de réécriture, supprimer les indices cités par les relecteurs qui ont voté pour le candidat, puis ajuster la grille. Ne pas relancer le test.

### Corrections tirées du protocole

Elles ne dépendent pas du vote. Quel que soit le résultat du test :

- corriger tout écart au protocole relevé sur le candidat par au moins deux relecteurs ;
- corriger toute erreur de fait, même relevée une seule fois ;
- ignorer une remarque isolée qui ne cite aucune règle du protocole.

Brief A (à adapter) :

```
Tu es relecteur pour un entraînement à l'expression écrite du TCF. Travaille seul.
Étape 1. Lis <base>/verification/authenticite-sujet.md.
Étape 2. Lis /tmp/tcf-ecrit/intrus-X.json : une série de sujets de tâche N. Un seul a été écrit par une IA ; les autres viennent d'examens réels.
  La typographie a été uniformisée : ne t'y fie pas.
  Pour chaque lettre, note les écarts avec le protocole. Désigne un seul intrus, avec les indices précis et la règle du protocole qu'il enfreint.
  Si rien ne distingue les sujets, choisis quand même une lettre et écris « choix au hasard ».
Étape 3. Écris ton verdict de l'étape 2. Ensuite seulement, lis /tmp/tcf-ecrit/sujet.txt et /tmp/tcf-ecrit/grille.json,
  puis <base>/verification/authenticite-grille.md, et vérifie la grille.
Rends un rapport court : (1) lettre désignée, indices, règle enfreinte ; (2) corrections proposées pour le sujet, par ordre d'importance ;
(3) défauts de la grille, par ordre d'importance. N'écris pas de nouveau sujet.
```

## Flux B — sujet authentique

Le sujet ne se vérifie pas. Seule la grille est relue.

Brief B :

```
Tu es relecteur pour un entraînement à l'expression écrite du TCF. Travaille seul.
Lis <base>/verification/authenticite-grille.md, puis le sujet /tmp/tcf-ecrit/sujet.txt (sujet authentique de tâche N)
et la grille /tmp/tcf-ecrit/grille.json. Pour étalonner, lance : python3 <base>/scripts/exemples.py grille --tache N
Rends la liste des défauts de la grille, par ordre d'importance, avec la correction proposée pour chacun.
Si la grille est correcte, dis-le en une ligne.
```

## Flux C — correction d'une copie

1. A écrit la copie telle quelle dans `/tmp/tcf-ecrit/copie.txt` et lance `compter_mots.py`.
2. A lance B, C et D avec le brief C.
3. A agrège selon `instructions/correction.md`.

Brief C :

```
Tu es correcteur d'expression écrite du TCF. Travaille seul ; deux autres correcteurs notent la même copie sans te voir.
Lis dans cet ordre :
  <base>/verification/relecture-copie.md   (ton protocole et le format du rapport)
  <base>/information/bareme.md
  <base>/information/typologie-erreurs.md
Étalonne-toi : python3 <base>/scripts/exemples.py copies --tache N
Puis lis le sujet /tmp/tcf-ecrit/sujet.txt, la grille /tmp/tcf-ecrit/grille.json et la copie /tmp/tcf-ecrit/copie.txt.
Comptage des mots (déjà fait) : <coller la sortie de compter_mots.py>.
Rends uniquement le rapport JSON décrit dans le protocole.
```

## Mode dégradé

| Situation | Conduite |
|---|---|
| Pas d'outil de sous-agents | A fait lui-même trois passes séparées, dans l'ordre B, C, D, en relisant le protocole avant chaque passe et sans regarder la note de la passe précédente. A le dit au candidat : « Correction faite par un seul agent en trois passes : la fourchette est moins fiable. » |
| Un relecteur échoue ou ne rend rien d'exploitable | Continuer avec deux rapports et le signaler. Avec un seul rapport, le signaler et donner une note sans fourchette. |
| Le candidat demande une correction rapide | Lancer un seul relecteur (brief C) et le dire. |
| Les sous-agents ne voient pas `/tmp/tcf-ecrit/` | Coller le sujet, la grille et la copie dans le brief, à la place des chemins. |
