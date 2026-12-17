# TCF écrit

Plugin Claude pour s'entraîner à l'expression écrite du TCF (TCF Canada, TCF Québec, TCF tout public).

| | |
|---|---|
| **Concepteur** | **Alto** — idée, cahier des charges, déroulement de la session, niveaux de retour, architecture à plusieurs agents |
| **Rédacteur** | **Fable 5.2** (Claude Fable 5.2, modèle d'Anthropic) — instructions, barème, protocoles de vérification, scripts et copies de référence, écrits d'après la conception d'Alto |
| **Licence** | MIT (voir [Licence et données](#licence-et-données)) |
| **Version** | 0.1.2 |

> **In English.** This is a Claude plugin for the writing test of the TCF French exam. It gives a writing task in the format of the exam. Then three independent reviewers grade the text. The result is an estimated mark out of 20 and an estimated CLB/NCLC level. Design: Alto. Writing: Fable 5.2. All skill files are in French.

## Ce que fait le plugin

1. Au début de la session, il demande le niveau de détail du retour : faible, moyen ou élevé.
2. À chaque sujet, il demande l'origine (authentique ou généré) et la tâche (1, 2 ou 3).
3. Il présente le sujet au format de l'épreuve, sans plan, sans conseil et sans indice. La grille de correction reste cachée.
4. Il corrige la copie avec trois relecteurs indépendants, puis donne une note estimée sur 20 et un niveau NCLC, avec une fourchette quand les relecteurs ne sont pas d'accord.

### Niveaux de retour

| Niveau | Contenu |
|---|---|
| Faible | Note estimée, résumé des problèmes principaux, 3 erreurs corrigées au maximum |
| Moyen | Note estimée, tableau de toutes les erreurs classées par gravité, conseils |
| Élevé | Niveau moyen, plus un tableau par type d'erreur, une version de la copie au niveau NCLC 7+ et une version au niveau NCLC 10+ |

## Installation

**Claude Code**, depuis ce dépôt (remplacer `<owner>/<repo>` par l'adresse du dépôt) :

```
/plugin install tcf-ecrit --marketplace <owner>/<repo>
```

**Claude (application)** : construire le fichier `.plugin`, puis l'ajouter depuis la conversation.

```bash
zip -r tcf-ecrit.plugin . -x ".git/*" -x "*.DS_Store" -x "*__pycache__*"
```

Le plugin a besoin d'une banque de sujets : voir [Banque de sujets](#banque-de-sujets).

## Utilisation

Taper `/tcf-ecrit`, ou demander « un sujet d'expression écrite du TCF ».

Le nom du skill s'écrit sans accent : un nom de skill n'accepte que des minuscules sans accent, des chiffres et des tirets.

## Fonctionnement

### Trois sortes de fichiers

| Dossier | Rôle | Lu par |
|---|---|---|
| `instructions/` | Ce que l'agent fait, étape par étape | L'agent principal |
| `information/` | Les faits : règles du TCF, barème, typologie d'erreurs, banque de sujets, copies de référence | L'agent principal et les relecteurs |
| `verification/` | Les protocoles des relecteurs | Les relecteurs seulement |

Chaque agent lit seulement le fichier de son étape. Les fichiers `.json` se lisent par les scripts, jamais en entier.

### Travail à plusieurs agents

| Flux | Quand | Déroulement |
|---|---|---|
| A | Sujet généré | L'agent A écrit le sujet et sa grille. Trois relecteurs (B, C, D) passent le test de l'intrus et vérifient la grille. A intègre les remarques principales. |
| B | Sujet authentique | Le sujet vient de la banque tel quel. Les relecteurs vérifient seulement la grille. |
| C | Copie reçue | Trois correcteurs notent la copie séparément. A agrège : médiane, fourchette, erreurs confirmées par au moins deux correcteurs. |

Sans outil de sous-agents, le skill fait trois passes séparées et le signale.

### Test de l'intrus

Un sujet généré est mêlé à 7 sujets authentiques de la même tâche. Chaque relecteur désigne celui qu'il croit généré. Si rien ne distingue les sujets, un relecteur tombe sur le bon 1 fois sur 8.

| Votes pour le sujet généré (sur 3) | Probabilité par hasard | Décision |
|---|---|---|
| 0 ou 1 | 96 % | Sujet accepté |
| 2 ou 3 | 4,3 % | Sujet réécrit |

La commande `sujets.py seuil` recalcule ce seuil pour une autre taille de série ou un autre nombre de relecteurs.

### Note estimée

- Cinq critères notés sur 20 : réalisation de la tâche (20 %), cohérence (20 %), adéquation sociolinguistique (10 %), lexique (25 %), grammaire (25 %).
- Des plafonds : la langue limite la note ; une consigne non traitée limite la note.
- Conversion en CECR et en NCLC avec les tableaux officiels.

## Structure du dépôt

```
.
├── .claude-plugin/
│   ├── plugin.json            manifeste du plugin
│   └── marketplace.json       pour l'installation depuis GitHub
├── skills/tcf-ecrit/
│   ├── SKILL.md               point d'entrée : quel fichier lire à quelle étape
│   ├── instructions/          session, sujets, grille, agents, correction, retour
│   ├── information/           regles-tcf, bareme, typologie-erreurs, exemples.json, (sujets.json)
│   ├── verification/          authenticite-sujet, authenticite-grille, relecture-copie
│   └── scripts/               sujets.py, exemples.py, compter_mots.py
├── CHANGELOG.md
├── LICENSE
└── README.md
```

### Scripts

Python 3, sans dépendance. Chaque script accepte `--help`.

| Script | Rôle |
|---|---|
| `sujets.py` | Index de la banque : `stats`, `categories`, `tirer-categorie`, `tirer`, `echantillon`, `voir`, `chercher`, `melanger`, `seuil` |
| `exemples.py` | Grilles de référence et copies étalonnées aux niveaux NCLC 5, 7 et 10+ |
| `compter_mots.py` | Compte les mots selon la règle du TCF et compare aux limites de la tâche |

## Banque de sujets

**Ce dépôt ne contient pas la banque de sujets.** Le fichier `skills/tcf-ecrit/information/sujets.json` est exclu par `.gitignore`. Sans lui, le plugin ne peut ni tirer un sujet authentique, ni générer un sujet sur le modèle de vrais sujets.

La banque d'origine (257 sujets : 80 de tâche 1, 81 de tâche 2, 96 de tâche 3) vient du compte d'Alto sur french-tcf.com. Ce contenu appartient à des tiers. Il sert à un entraînement personnel et n'est pas redistribué ici.

Pour utiliser le plugin, placer sa propre banque à cet endroit, dans ce format :

```json
{
  "meta": {
    "source": "origine des sujets",
    "extrait_le": "2026-12-16",
    "limites_mots": {"1": [60, 120], "2": [120, 150], "3": [120, 180]}
  },
  "sujets": [
    {"tache": 1, "categorie_id": 1, "categorie": "Nom de la catégorie", "id": 1, "frequence": 3,
     "titre": "Titre court", "structure": "inviter", "consigne": "Texte de la consigne."},
    {"tache": 3, "categorie_id": 1, "categorie": "Nom de la catégorie", "id": 1, "frequence": 2,
     "theme": "Thème du débat", "documents": ["Texte du document 1.", "Texte du document 2."]}
  ]
}
```

- `frequence` : nombre de fois où le sujet a été rapporté ; il pondère le tirage.
- `structure` (tâches 1 et 2) : `inviter`, `repondre`, `raconter`, `formel`, `avis`, `informer`, `recommander` ou `reclamer`.
- Un sujet est identifié par `tache:id`.
- Le test de l'intrus demande au moins 8 sujets par tâche.

Les repères chiffrés de `verification/authenticite-sujet.md` décrivent la banque d'origine. Avec une autre banque, les recalculer.

## Limites

- Les notes sont des estimations. La grille détaillée du TCF et sa règle de calcul ne sont pas publiques ; le barème de ce plugin est un modèle.
- Les copies de référence ont été écrites pour ce plugin. Ce ne sont pas des copies officielles.
- Ce plugin n'a aucun lien avec France Éducation international ni avec french-tcf.com.
- La correction à trois relecteurs demande un outil de sous-agents.

## Crédits

- **Conception : Alto.** Le déroulement de la session, les trois niveaux de retour, la séparation instructions / information / vérification, et le travail à plusieurs agents viennent de sa conception.
- **Rédaction : Fable 5.2** (Claude Fable 5.2, Anthropic). Le texte des fichiers, les scripts, le barème, les protocoles et les copies de référence ont été écrits par ce modèle, puis ajustés à la demande d'Alto.
- Règles de l'épreuve : manuel du candidat au TCF (France Éducation international) et tableaux d'équivalence d'Immigration, Réfugiés et Citoyenneté Canada.

## Licence et données

Le code, les instructions, le barème, les protocoles et les copies de référence sont sous licence MIT : voir [LICENSE](LICENSE).

La licence MIT ne couvre pas la banque de sujets, qui n'est pas dans ce dépôt.
