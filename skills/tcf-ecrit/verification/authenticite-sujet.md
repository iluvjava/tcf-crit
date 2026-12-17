# Protocole : un sujet ressemble-t-il à un vrai sujet du TCF ?

Ces repères viennent de l'analyse des 257 sujets de la banque (80 de tâche 1, 81 de tâche 2, 96 de tâche 3). Un sujet généré doit pouvoir se glisser parmi eux sans être remarqué.

## 0. Mode d'emploi pour le relecteur

- Comparer avec de vrais sujets : `python3 <base>/scripts/sujets.py echantillon --tache N --categorie ID --seed <ta graine>`.
- Dans une série à l'aveugle, la typographie est uniformisée (guillemets retirés, émojis retirés). Ne pas désigner un intrus sur la ponctuation.
- Une série mêle des catégories : un thème différent des autres n'est pas un indice.
- Désigner un seul intrus. Sans indice réel, choisir une lettre et écrire « choix au hasard » : un vote franc vaut mieux qu'un indice inventé.
- Juger la situation, la demande, la longueur et la langue.
- Pour la tâche 3, les sujets apparaissent sans consigne-cadre : thème, document 1, document 2.

## 1. Ce que chaque tâche teste

| Tâche | Compétence visée | Conséquence pour le sujet |
|---|---|---|
| 1 | Transmettre des informations pratiques à une personne connue ou à un service, dans le bon registre | Situation banale du quotidien ; contenu facile à inventer ; aucune connaissance spéciale |
| 2 | Raconter une expérience vécue à plusieurs lecteurs et la commenter | Expérience que tout adulte peut avoir eue ; récit au passé ; une demande d'avis ou d'explication |
| 3 | Comprendre deux opinions, les reformuler, puis argumenter | Fait de société discutable sans expertise ; deux positions nettes et opposables |

## 2. Tâche 1 — régularités

| Trait | Dans la banque |
|---|---|
| Longueur de la consigne | 14 à 65 mots ; médiane 32 ; la moitié entre 23 et 38 |
| Structure | Inviter ou proposer 33 % ; décrire ou informer 29 % ; répondre à un message reçu 23 % ; message formel (annonce, agence, hôtel, service clientèle, journal) 16 % |
| Destinataire | Un ami ou une amie 50 % ; des amis 24 % ; un inconnu ou un organisme 16 % ; des collègues, rare |
| Support nommé | « message » 61 % ; « courriel » 21 % ; annonce, journal ou site, rare |
| Parenthèse d'éléments | 50 % des sujets ; 3 éléments le plus souvent (2 à 5) ; finit par « etc. » neuf fois sur dix |
| Éléments les plus fréquents | lieu, date, activités, prix ou tarifs, horaires, transport |
| Message déclencheur cité | 15 % ; 1 à 3 phrases, ton familier, signé d'un prénom |
| Prénom du destinataire | 22 % ; prénoms français courants |
| Formulation | Situation au présent (« Vous voulez… », « Vous venez de… », « Votre ami… »), puis « Vous écrivez un message à… » ou l'impératif « Écrivez… », « Rédigez… » |
| Orientation temporelle | Projet ou description au présent et au futur ; récit au passé dans moins d'un sujet sur cinq |
| Demande d'opinion | Rare et légère (« donnez vos impressions ») ; jamais d'argumentation |
| Thèmes | Voyage, fêtes, sport, déménagement, logement, sorties, travail, loisirs de plein air, études, achats et services |

## 3. Tâche 2 — régularités

| Trait | Dans la banque |
|---|---|
| Longueur de la consigne | 16 à 99 mots ; médiane 30 ; la moitié entre 24 et 38 |
| Structure | Raconter une expérience 74 % ; informer 9 % ; donner un avis à partir d'une question 6 % ; recommander 5 % ; réclamer 2 % |
| Point de départ | « Vous avez + participe passé » dans 68 % des sujets : l'expérience est terminée |
| Double demande | Dans 62 % : raconter, puis expliquer pourquoi, donner son opinion ou ses impressions |
| Support | Blog ou article 43 % ; site internet, forum ou commentaire 33 % ; message ou courriel 30 % (un sujet peut en nommer deux) |
| Destinataires | Plusieurs personnes : lecteurs ou membres d'un site le plus souvent ; amis ou collègues 25 % ; un seul ami, 4 % |
| Parenthèse d'éléments | 30 % ; souvent des exemples de l'activité (« film, pièce de théâtre, concert, etc. ») |
| Texte déclencheur | 14 % : annonce d'un site, question d'un forum, jeu concours |
| Thèmes | Voyages, études et formation, logement et mode de vie, culture et spectacles, engagement et environnement, travail, cuisine, fêtes, musique, sport et loisirs |

## 4. Tâche 3 — régularités

| Trait | Dans la banque |
|---|---|
| Thème | Un titre court (médiane 8 mots) ; 64 % sous forme de question ; 60 % avec « pour ou contre ? », « X ou Y ? » ou « avantages et inconvénients » |
| Documents | Deux ; médiane 78 et 83 mots ; 6 sur 10 entre 60 et 100 mots, 8 sur 10 entre 50 et 110 ; ensemble médian de 172 mots |
| Positions | Une favorable et une défavorable, ou deux options concurrentes ; jamais deux avis proches |
| Voix | Texte d'opinion impersonnel le plus souvent ; première personne dans un tiers des sujets ; parfois une signature (« Céline, 25 ans ») ou un émetteur (association, article, étude) |
| Arguments | 2 à 4 par document, concrets, liés par « de plus », « en effet », « par conséquent » |
| Niveau de langue des documents | B1 à B2 : phrases complètes, vocabulaire courant, aucun terme technique |
| Thèmes | Alimentation, éducation, transport et environnement, société et vivre-ensemble, travail, enfants et éducation parentale, technologie et médias, jeunesse et emploi, commerce et consommation, animaux |

## 5. Règles d'authenticité

### Pour les trois tâches

- Le sujet appartient à l'une des 10 catégories de sa tâche.
- La situation est ordinaire, plausible partout dans le monde francophone, sans référence datée.
- Le candidat peut répondre sans connaissance spéciale et sans vécu particulier : il peut tout inventer.
- La consigne est au vouvoiement, en phrases courtes, au présent.
- Le destinataire et le support sont nommés.
- La consigne ne donne ni plan, ni conseil, ni vocabulaire, ni nombre de paragraphes.
- La consigne ne dépasse pas la longueur maximale observée pour sa tâche.
- Le sujet ne nomme ni marque, ni personne réelle, ni événement d'actualité.
- Le sujet évite la politique partisane, la religion, la santé intime et tout thème choquant.
- Le sujet n'est pas la paraphrase d'un sujet de la banque.

### Tâche 1

- Une seule situation, un seul message à écrire.
- Trois à cinq informations concrètes à donner, dites ou implicites.
- Le registre attendu se déduit du destinataire.
- Aucune demande d'argumentation.

### Tâche 2

- Une expérience passée à raconter, ou une question ouverte à illustrer par son vécu.
- Plusieurs destinataires.
- Une seconde demande : avis, explication, impression ou conseil.

### Tâche 3

- Le thème se discute : chaque position a de vrais arguments.
- Les deux documents s'opposent sans se répondre mot pour mot.
- Chaque document tient en 60 à 100 mots et en 2 à 4 arguments.
- Aucun document ne contient la conclusion du candidat.

## 6. Signes qui trahissent un sujet généré

- Consigne plus longue ou plus détaillée que les vraies.
- Liste d'éléments trop complète, ou qui dicte le plan.
- Situation trop originale, trop précise ou trop « scénarisée ».
- Vocabulaire soutenu ou abstrait dans la consigne.
- Double ou triple tâche (inviter, puis raconter, puis argumenter).
- Tâche 1 qui demande un avis argumenté ; tâche 2 sans expérience vécue.
- Tâche 3 dont les documents sont symétriques phrase par phrase, de même longueur exacte, ou plus littéraires que ceux de la banque.
- Thème absent des catégories de la tâche.

## 7. Rapport attendu

1. Pour chaque sujet examiné : les règles enfreintes, ou « aucun écart ».
2. Les corrections proposées, de la plus importante à la moins importante.
3. Un avis final : « authentique », « à corriger » ou « à refaire ».
