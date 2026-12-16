# Documentation technique

## Architecture
`kb.py` (articles) → `text.py` (normalisation, TF-IDF) → `assistant.py` (module, priorité, niveau, brouillon) → `store.py` (SQLite) → `reports.py` → `server.py` (API + tableau de bord) / `cli.py`.

## Choix
- **Aucune dépendance** : exécution et tests partout, y compris en CI.
- **TF-IDF + cosinus** : résultats explicables, rapides, hors ligne. Les accents sont retirés et les codes de transaction (VA01, MIGO…) sont des tokens.
- **SQLite** : suffisant pour la démonstration ; remplaçable par PostgreSQL.

## Évolutions possibles
- Brancher un LLM (RAG) : passer les 3 articles retournés par `Assistant.suggest` au modèle pour rédiger la réponse, puis évaluer avec RAGAS.
- Alimenter la base de connaissances depuis les tickets résolus.
- Importer les tickets depuis un outil de ticketing (API) et exposer le reporting dans SAP Fiori / un outil BI.
- Authentification et journalisation d'audit avant tout usage réel.

## Qualité
`pytest` (15 tests), CI GitHub Actions à chaque push.
