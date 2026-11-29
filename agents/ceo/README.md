# Lancement de l'agent CEO (Coordinateur Général)

Package de lancement de l'agent **CEO** pour Mistral Studio (Managed Agents / durable agents), validé par Pierre.

## Paramètres validés

| Paramètre | Valeur |
|---|---|
| Nom de l'agent | `CEO` (Coordinateur Général) |
| Modèle | `mistral-large-4-0` |
| Reasoning effort | `medium` |
| Langue | français |
| Connecteurs | Gmail, Google Calendar, Notion |
| Routines | 8h00 et 23h00 (Europe/Paris) — voir `schedules.md` |
| Ton des synthèses | direct (points essentiels d'abord), détails en 2e paragraphe |
| Assistants directs | Secretary, Error Chief, Improvement |

## Fichiers

- `config.json` — configuration machine de l'agent (modèle, connecteurs, schedules, hiérarchie).
- `system-prompt.md` — prompt système complet.
- `schedules.md` — routines schedulées et format des mails.

## Source de vérité

`docs/design-v2.md` (validé par Pierre le 2026-11-25) + fiches des 4 agents de la colonne coordination dans `docs/agents/`.
