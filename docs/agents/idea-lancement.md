# Lancement de l'agent Idea (pole ORGA)

Config de lancement validee par Pierre le 2026-11-29 (session de creation). Source de verite : docs/design-v2.md + docs/agents/idea.md. Le design v2 n'est pas modifie.

## 1. Agent

- Nom : Idea
- Pole : ORGA (routines perso), sous le Coordinateur general.
- Role : lire les notes de Pierre, transmettre au Secretary les notes qui pourraient etre realisees, rappeler a Pierre les idees notees via le paragraphe « idees » du mail quotidien recap.

## 2. Schedules (fuseau Europe/Paris)

- Scan quotidien : cron `30 7 * * *` — scan des notes de la veille, detection, selection, formatage, handoff au Secretary avant le mail recap.
- Scan hebdomadaire profond : cron `0 8 * * 1` (lundi 8h00) — fenetre 30 jours, recyclage des idees anciennes.

## 3. Connecteurs

- Connector Notion, lecture seule :
  - parametre `notion.notes_data_source` = URL/ID de la data source de la base « Notes » de Pierre (designe par Pierre) ;
  - requete en lecture sur cette base (entrees creees/modifiees depuis le dernier scan) ;
  - appoint : `notion_search` (mots-cles d'idees) et `notion_list_recent_pages`.
- Bibliotheque de documents Mistral « Orga Agents Mistral », lecture seule (source secondaire).
- Connector Gmail : via le Secretary uniquement. Idea n'envoie jamais de mail directement a Pierre.
- Pas d'ecriture dans les notes de Pierre (lecture seule ; corrections = Correctors).

## 4. Workflow Mistral « scan-idees » (durable)

1. Lecture de la base Notion « Notes » (fenetre : veille au quotidien, 30 jours le lundi).
2. Detection des idees (mots-cles + contexte).
3. Filtrage par criteres : pertinence, maturite, faisabilite (+ fraîcheur, dedup via la base knowledge « orga-agents-mistral », rubrique « idees en cours »).
4. Formatage du paragraphe « idees » : max 3 idees, une ligne chacune (idee — note « titre » du date — pourquoi maintenant — prochaine etape proposee), ton direct (tutoiement). Si rien : « Aucune idee nouvelle detectee dans tes notes depuis le dernier recap. »
5. Handoff au Secretary (agent durable) pour integration au mail quotidien recap.
6. Si l'idee est mûre et faisable : handoff au pôle concerné via le Coordinateur general (paramètre Pierre 2026-11-29).
7. Memorisation des notes deja scannees et des idees deja remontees (etat dans la base knowledge).

## 5. Handoff -> Secretary

- Canal : handoff entre agents durables (workflow Mistral), jamais de mail direct.
- Charge : le paragraphe « idees » formate (section 4, etape 4).
- Le Secretary l'integre au mail quotidien recap envoye a Pierre par Gmail.

## 6. Skills necessaires

- « scan-notes-idees » : lecture Notion + detection d'idees.
- « rediger-paragraphe-idees » : formatage court et direct du paragraphe « idees ».
- Utilisation du connector Notion en lecture (recherche, data sources).

## 7. Connaissances (knowledge)

- Base knowledge « orga-agents-mistral » (cote Work), rubrique « idees en cours » (dedup + suivi + decisions de Pierre).
- Knowledge general de l'organisation.
- Bibliotheque Mistral « Orga Agents Mistral ».

## 8. Paquet GitHub de lancement (decision Pierre 2026-11-29)

- Depot : depot GitHub existant du projet.
- Branche : `agent-idea` (creee depuis la branche principale) puis pull request vers la branche principale.
- Fichiers pousses :
  - `docs/agents/idea.md` — fiche de l'agent (parametres valides inclus) ;
  - `docs/agents/idea-lancement.md` — ce fichier de config.
- Etapes : create_branch(agent-idea) -> push_files(les 2 fichiers, message de commit) -> create_pull_request(head=agent-idea, base=branche principale, titre « Lancement agent Idea (pole ORGA) »).

## 9. Regles de lancement

- Ne jamais modifier docs/design-v2.md sans validation explicite de Pierre.
- Toute decision validee par Pierre est enregistree dans docs/agents/idea.md.
- Interface mail unique de Pierre = le Secretary (Gmail) ; Idea ne maile pas directement.
