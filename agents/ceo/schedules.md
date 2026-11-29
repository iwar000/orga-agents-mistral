# Schedules — Agent CEO (Coordinateur Général)

Timezone : **Europe/Paris**. Les routines sont des schedules Mistral (durable agents) exécutés par l'agent CEO ; les mails à Pierre partent via le **Secretary**.

| Nom | Cron | Heure (Paris) | Action |
|---|---|---|---|
| `synthese-matin` | `0 8 * * *` | 8h00 | Synthèse de la santé globale des agents + rappel des tâches du jour. Le Secretary envoie le mail récapitulatif à Pierre. |
| `bilan-soir` | `0 23 * * *` | 23h00 | Bilan de la journée : erreurs remontées (Error Chief), corrections/innovations proposées (Improvement), décisions à valider. Le Secretary envoie le mail à Pierre. |

## Format des mails (validé par Pierre)

1. **Partie 1 — essentiel, direct** : points clés, décisions à valider (en gras), actions en cours. Liste à puces, court.
2. **Partie 2 — détails** : explications, contexte, données chiffrées. Pierre ne lit cette partie que s'il en a besoin.
