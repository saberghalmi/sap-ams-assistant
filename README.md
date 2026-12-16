# SAP AMS Assistant – assistant IA de gestion des tickets SD/MM (N1/N2)

Démonstrateur pour le PFE « AI-Powered SAP SD/MM Functional Support Assistant – AMS ».
Il illustre le cycle de support applicatif (AMS) : réception d'un ticket, classification
par module (SD, MM, WM, LE, FI-CO), priorité (P1/P2/P3), routage N1/N2, proposition de
solutions issues d'une base de connaissances (transactions SAP et étapes), suivi des SLA
et reporting.

> **Limites.** Ce projet **n'est pas connecté à un système SAP** : il ne se substitue pas
> à une expérience sur S/4HANA. La base de connaissances est pédagogique et doit être
> validée par un consultant SAP. La recherche utilise TF-IDF (sans LLM), avec un point
> d'extension prévu pour brancher un LLM (voir `docs/technique.md`).

## Lancer
```bash
python -m sapassist analyze "Prix manquant dans la commande client"
python -m sapassist serve --port 8000     # API + tableau de bord sur http://127.0.0.1:8000
pytest -v                                   # 15 tests
```

## API
| Méthode | Route | Rôle |
|---|---|---|
| POST | `/tickets` | crée un ticket `{title, description}` et renvoie l'analyse |
| GET | `/tickets` | liste des tickets |
| POST | `/tickets/{id}/status` | `open`, `in_progress`, `resolved`, `closed` |
| GET | `/report`, `/report.csv` | indicateurs et export |

## Structure
`sapassist/` (code) · `tests/` (pytest) · `docs/` (documentation fonctionnelle, technique, plan de test) · `.github/workflows/ci.yml` (CI).

Aucune dépendance externe : Python 3.10+ et la bibliothèque standard.
