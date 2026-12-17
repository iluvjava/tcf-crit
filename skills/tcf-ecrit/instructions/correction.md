# Corriger une copie

## 1. Préparer

1. Écrire la copie dans `/tmp/tcf-ecrit/copie.txt`, sans rien corriger ni reformater.
2. Compter : `python3 <base>/scripts/compter_mots.py --tache N /tmp/tcf-ecrit/copie.txt` (ajouter `--parties` pour la tâche 3).
3. Si la copie ne répond visiblement pas au sujet en cours (autre sujet, texte vide, texte dans une autre langue), demander confirmation au candidat avant de corriger.

## 2. Faire noter

Suivre le flux C de `instructions/agents.md` : trois correcteurs indépendants reçoivent le sujet, la grille, la copie et le comptage. Chacun rend un rapport JSON (`verification/relecture-copie.md`).

## 3. Agréger

### Note

| Élément | Règle |
|---|---|
| Estimation centrale | Médiane des trois notes sur 20 |
| Fourchette | De la note la plus basse à la plus haute |
| Niveau NCLC et CECR | Conversion de la médiane et des deux bornes avec les tableaux de `information/regles-tcf.md`, section 7 |
| Accord | Écart de 0 ou 1 point : donner la médiane, et la fourchette entre parenthèses si elle existe |
| Désaccord | Écart de 2 points ou plus, ou bornes dans deux niveaux NCLC différents : donner la fourchette en premier et expliquer en une ou deux lignes ce qui sépare les correcteurs |
| Critères | Pour chaque critère, médiane des trois notes |

Ne pas refaire la note soi-même. Ne pas écarter un correcteur parce qu'il est plus sévère ou plus généreux.

### Contrôles éliminatoires

- Retenir un risque « A1 non atteint » dès que le comptage est hors limites, ou que deux correcteurs signalent le même cas (hors sujet, recopie, tâche non réalisée).
- Garder la note linguistique à côté du risque. Dire clairement que, le jour de l'examen, le risque l'emporte.

### Erreurs

1. Fusionner les trois listes. Deux signalements portent sur la même erreur s'ils visent le même extrait.
2. Statut de chaque erreur :
   - signalée par 2 ou 3 correcteurs : confirmée ;
   - signalée par 1 seul : la vérifier soi-même ; la garder si elle est réelle, sinon la retirer.
3. Retirer tout signalement qui « corrige » une forme correcte. En cas de doute sur une règle, ne pas inclure l'erreur.
4. Pour une même erreur, garder la gravité la plus souvent donnée ; à égalité, la plus haute.
5. Regrouper les répétitions d'une même faute en une ligne, avec le nombre d'occurrences.
6. Classer : gravité 3, puis 2, puis 1 ; à gravité égale, par fréquence dans la copie.

### Points forts

Garder les points forts cités par au moins deux correcteurs.

## 4. Passer au retour

Transmettre à `instructions/retour.md` : la note centrale, la fourchette, les niveaux, les notes par critère, le comptage, les risques, la liste d'erreurs classée, les points forts, et les raisons d'un éventuel désaccord.
