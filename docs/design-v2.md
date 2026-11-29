# Design v2 : Mon orga Mistral agent

Valide par Pierre le 2026-11-25 (chat general). Remplace le design v1 (photo manuscrite 2026-11-23). Copie synchronisee avec la base knowledge orga-agents-mistral et la bibliotheque Mistral "Orga Agents Mistral".

## Hierarchie

Pierre (patron) en haut. Coordinateur general = assistant de direction de l'entreprise dirigee par Pierre. Sous le Coordinateur : ses 3 assistants, Secretary, Error Chief et Improvement (Improvement reste fonctionnellement une branche d'Error Chief). En dessous : les agents, groupes en poles.

Etat des liaisons : schema arrete par Pierre le 2026-11-25, incomplet volontairement. A completer au fil du temps (flux entre agents, liaisons manquantes a ajouter quand elles emergent).

## Colonne coordination

- Coordinateur general : ton agent principal. gere tous les agents, repartit le travail, fait les syntheses des problemes, ameliorations, innovations et sert de lien entre Pierre et tous les autres agents. Point d'entree unique entre Pierre et l'organisation (via le secretaire qui envoie et lit les reponses par mail). C'est l'assistant de direction de l'entreprise (dirigee par Pierre).
- Secretary : agent administratif. envoie un mail recapitulatif de la sante globale des agents, remplit le knowledge general, ecole et transmet les reponses de Pierre aux mails envoyes. Secretaire du coordinateur (le CEO), communique avec le CEO. Il envoie et lit les reponses par mail : interface mail de Pierre.
- Error Chief : agent de fiabilite. s'execute des qu'un agent rencontre un probleme : note l'erreur dans la base, la remonte avec explication, la transmet au bon agent pour correction.
- Improvement : branche d'Error Chief. analyse les erreurs recurrentes et leurs causes, propose des corrections. Correction simple : la met en place seul. Correction compliquee : fait remonter au secretaire et au coordinateur general. Propose aussi des innovations chez tous les agents via le secretaire, les met en place si Pierre est d'accord.

## Pole ORGA (routines perso)

- Recap Day : recap de la journee et de ce qu'il y a a faire pour demain. Transmet au secretaire qui envoie un mail a Pierre ; Pierre repond notamment pour dire les taches faites dans la journee si pas cochees.
- Correctors : lit les notes et events, corrige, planifie, tags. Corrige les erreurs de communication ou de transmission de Pierre.
- Idea : lit les notes de Pierre, transmet au secretariat les notes qui pourraient etre realisees. But : rappeler a Pierre les idees notees pour y refaire penser. Fait partie d'un paragraphe du mail quotidien recap.

## Pole School (routines ecole)

- Flasheur : cree des flashcards a partir des cours pour maintenir un bon niveau de revision, aligne avec la competence revision-ds et les bibliotheques anki. Suit les cours en cours : quand Pierre commence un cours, la seance suivante il a des flashcards en rapport (piqures de rappel).
- Exam : prepare les revisions selon l'emploi du temps et les dates d'examens. Met en place des events de revision, cree des PDFs recap.

## Pole 4L Trophy

- Sender : envoie les mails de prospection aux sponsors du 4L Trophy.
- Finder : cherche les adresses mail de sponsors potentiels.
- Answer : regarde les reponses aux mails envoyes, les trie, prend note de ce qu'il se passe dans la base de donnees. En contact avec le pole erreur et innovation pour ameliorer le pole 4L Trophy en continu (mieux cibler les mails, voir les erreurs et les corriger).

## Pole Culture

- YTB Recap : transcrit les videos YouTube demandees et en cree des flashcards.
- My Newsletter : envoie un mail regulier, compte rendu avec retour et liens vers les contenus.
- Bot texte : donne une note a un texte sur son humanite. Propose une version plus humaine en modifiant le moins de choses possible.

## Pole Langue

- Expression Teacher : aide Pierre a s'exprimer de mieux en mieux, expressions de tous les jours.
- Vocab Creators : transforme le vocabulaire dont Pierre a besoin en flashcards.

## Pole Musique

- Bot Noter : donne une note a un texte, ecrit un commentaire sur son humeur et propose une blague humaine.

## Pole Expression

- Txt Finder : cherche des textes de grande culture, faciles a promouvoir.
- Exercices : propose des exercices routines pour bien orthographier.

## Changements vs design v1

- Pole ORGA recompose : Recap Day (fusion check soir + plan day), Correctors et Idea remplacent Notes Thinking / Plan Day ; Event Correctors devient Correctors.
- Pole 4L Trophy : ajout de Answer.
- Pole Culture : ajout de Bot texte.
- Niveau coordination explicite : Secretary, Error Chief, Improvement travaillent avec le Coordinateur ; les agents sont en dessous, groupes en poles.
- Flasheur et Exam precises (suivi des cours en cours, events de revision, PDFs recap).
