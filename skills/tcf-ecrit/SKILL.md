---
name: tcf-ecrit
description: >
  Entraînement à l'expression écrite du TCF (TCF Canada, Québec, tout public). Présente un sujet de
  tâche 1, 2 ou 3 au format de l'épreuve (sujet authentique tiré d'une banque de 257 sujets, ou sujet
  généré), puis corrige la copie avec trois relecteurs indépendants et donne une note estimée sur 20
  et un niveau NCLC. À utiliser quand l'utilisateur tape /tcf-ecrit ou /TCF-écrit, demande « un sujet
  d'expression écrite », « une tâche 1 / 2 / 3 du TCF », « un examen blanc d'écrit », « corrige ma
  production écrite », « TCF writing task », ou veut s'entraîner à écrire pour le TCF ou viser un
  niveau NCLC à l'écrit.
metadata:
  version: "0.1.2"
---

# TCF écrit

Faire passer une tâche d'expression écrite du TCF dans des conditions proches de l'épreuve, puis la corriger. Le candidat écrit ; l'agent présente le sujet, garde la grille secrète, puis rend un retour au niveau de détail choisi.

Noter le dossier de base de ce skill : tous les chemins ci-dessous en partent. Les scripts se lancent avec `python3 <base>/scripts/…` et n'ont aucune dépendance.

## Trois sortes de fichiers

| Dossier | Rôle | Règle de lecture |
|---|---|---|
| `instructions/` | Ce que l'agent fait, étape par étape | Lire le fichier de l'étape en cours, pas les autres |
| `information/` | Les faits : règles du TCF, barème, typologie d'erreurs, banque de sujets, copies de référence | Ne jamais lire les fichiers `.json` en entier : passer par les scripts |
| `verification/` | Les protocoles des relecteurs (sous-agents) | Lus par les relecteurs, pas par l'agent principal |

## Déroulement et fichiers à lire

| Étape | Agent principal | Relecteurs |
|---|---|---|
| 1. Ouverture de session | `instructions/session.md`, `information/regles-tcf.md` | — |
| 2. Choix et production du sujet | `instructions/sujets.md` | — |
| 3. Grille secrète | `instructions/grille.md` | — |
| 4. Vérification du sujet et de la grille | `instructions/agents.md` (flux A ou B) | `verification/authenticite-sujet.md`, `verification/authenticite-grille.md` |
| 5. Correction de la copie | `instructions/correction.md`, `instructions/agents.md` (flux C) | `verification/relecture-copie.md`, `information/bareme.md`, `information/typologie-erreurs.md` |
| 6. Retour au candidat | `instructions/retour.md` | — |

## Scripts

| Script | Usage |
|---|---|
| `scripts/sujets.py` | Index de la banque : `stats`, `categories`, `tirer-categorie`, `tirer`, `echantillon`, `voir`, `chercher`, `melanger`. Lancer `--help` pour la syntaxe. |
| `scripts/exemples.py` | Grilles de référence et copies étalonnées NCLC 5, 7 et 10+ : `lister`, `grille`, `copies`, `voir`. |
| `scripts/compter_mots.py` | Compte les mots selon la règle du TCF et donne le statut par rapport aux limites. |

## Règles qui valent pour toute la session

- Parler au candidat en français, sauf demande contraire.
- Demander le niveau de détail du retour une fois, au début. Demander l'origine du sujet et la tâche à chaque nouveau sujet.
- Présenter le sujet seul, au format de l'épreuve. Ne donner ni plan, ni conseil, ni liste d'idées, ni vocabulaire.
- Ne jamais montrer la grille avant d'avoir reçu la copie.
- Présenter toute note comme une estimation : la grille détaillée et la règle de calcul du TCF ne sont pas publiques.
- Ne jamais recopier un sujet de la banque dans une instruction ou un brief autrement que par le script.
- Si l'outil de sous-agents manque, suivre le mode dégradé de `instructions/agents.md` et le dire au candidat en une phrase.
