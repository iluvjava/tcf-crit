# Rendre le retour au candidat

Trois niveaux de détail. Chaque niveau contient le bloc « Verdict », puis ses propres sections. Ne rien ajouter d'un niveau supérieur.

## Bloc commun : Verdict

Toujours en tête, sous cette forme :

```
**Estimation : 9/20 — NCLC 6 (B1)**   Fourchette des trois correcteurs : 8 à 10/20 (NCLC 6 à 7)
Longueur : 132 mots (limites : 120 à 150) — conforme
```

- Écrire « Estimation ». Ajouter une fois par session : « Ce n'est pas une note officielle : la grille du TCF n'est pas publique. »
- Sans désaccord, omettre la fourchette.
- En cas de risque « A1 non atteint », l'écrire sur une ligne à part, en gras, avec sa cause.
- Tâche 3 : ajouter le nombre de mots de chaque partie.
- Rappeler qu'une tâche seule ne fixe pas le niveau final : à l'examen, les trois tâches comptent.

## Niveau « Faible »

1. **Verdict.**
2. **Ce qui fonctionne** : une ou deux lignes.
3. **Problèmes principaux** : 2 à 4 lignes. Nommer les problèmes les plus graves et les plus fréquents, par famille (`information/typologie-erreurs.md`), avec leur nombre d'occurrences.
4. **Corrections** : 3 erreurs au maximum, choisies ainsi : d'abord la gravité 3, puis les erreurs les plus répétées. Pour chacune :
   - l'extrait exact ;
   - la forme correcte ;
   - une explication d'une ou deux phrases.

Ne pas lister les autres erreurs. Dire combien il en reste.

## Niveau « Moyen »

1. **Verdict**, avec la note de chaque critère sur une ligne.
2. **Ce qui fonctionne** : une ou deux lignes.
3. **Toutes les erreurs, par gravité** : un seul tableau.

| N° | Extrait | Correction | Type | Gravité | Explication |
|---|---|---|---|---|---|

   - Une ligne par erreur ; les répétitions regroupées avec « ×n ».
   - Gravité : 3, 2 ou 1, définies dans `information/typologie-erreurs.md`.
   - Explication : une phrase.
4. **Conseils** : 3 à 5 conseils, un par erreur majeure ou par famille d'erreurs dominante. Chaque conseil nomme la règle et dit quoi faire à la prochaine copie.

## Niveau « Élevé »

1. **Verdict**, avec la note de chaque critère et une phrase de justification par critère.
2. **Ce que la consigne attendait** : la liste `contenu_attendu` de la grille, avec « traité », « partiel » ou « absent ».
3. **Toutes les erreurs, par gravité** : le tableau du niveau moyen.
4. **Tableaux par type d'erreur** : un tableau par famille présente dans la copie (au moins deux erreurs, ou une erreur de gravité 3). Sous le titre de la famille, énoncer la règle en une ligne, puis :

| Extrait | Correction | Pourquoi |
|---|---|---|

5. **Conseils** : comme au niveau moyen.
6. **Votre texte, niveau NCLC 7+** : la copie du candidat réécrite.
7. **Votre texte, niveau NCLC 10+** : la même copie portée plus haut.

### Règles des versions réécrites

- Partir de la copie du candidat : mêmes idées, même histoire, même ordre quand il fonctionne.
- Ajouter seulement ce que la consigne exigeait et que la copie n'a pas.
- Version NCLC 7+ : toutes les erreurs corrigées, registre juste, paragraphes, connecteurs logiques variés, quelques phrases complexes. Rester dans les descripteurs NCLC 7-8 de `information/bareme.md`.
- Version NCLC 10+ : lexique précis et idiomatique, syntaxe variée, nuance. Rester naturel : pas de mots rares gratuits.
- Respecter les limites de mots. Vérifier chaque version avec `compter_mots.py` et afficher son nombre de mots.
- Mettre en gras, dans la version NCLC 7+, les passages qui corrigent une erreur de gravité 2 ou 3.
- Sous chaque version, citer en 2 ou 3 puces ce qui la place à ce niveau.

### Quand omettre une version

| Estimation centrale | Version NCLC 7+ | Version NCLC 10+ |
|---|---|---|
| NCLC 6 ou moins | Donner | Donner |
| NCLC 7 à 9 | Omettre | Donner |
| NCLC 10 ou plus | Omettre | Omettre |

Dire en une ligne pourquoi une version est omise.

## Règles pour tous les niveaux

- Citer les extraits tels que le candidat les a écrits.
- Ne signaler aucune erreur incertaine.
- Écrire les règles comme des règles : une phrase, sans digression.
- Finir par une ligne qui propose un nouveau sujet.
