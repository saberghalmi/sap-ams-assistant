# Documentation fonctionnelle

## Objectif
Réduire le temps de traitement des tickets de support SAP (niveaux N1/N2) sur les modules SD et MM, en aidant le consultant à qualifier le ticket et à trouver une piste de résolution.

## Processus
1. L'utilisateur métier crée un ticket (titre, description).
2. L'assistant détermine le **module** (SD, MM, WM, LE, FI-CO), la **priorité** et le **niveau** (N1 ou N2).
3. Il propose jusqu'à 3 articles de la base de connaissances (transactions SAP, étapes) et un brouillon de réponse.
4. Le consultant suit le ticket : `open` → `in_progress` → `resolved` → `closed`.
5. Le reporting suit le volume par module, la priorité et le respect des SLA.

## Règles de gestion
| Règle | Détail |
|---|---|
| Priorité P1 | mots-clés : production, urgent, bloquant, critique, arrêt… |
| Priorité P2 | impossible, erreur, bloqué, échec… |
| Priorité P3 | autres cas |
| SLA cibles | P1 : 4 h, P2 : 8 h, P3 : 24 h |
| Routage | N1 si l'article trouvé est de niveau N1 et la confiance ≥ 0,25 ; sinon N2 ; un P1 est toujours N2 |

## Modules couverts (base de démonstration)
SD (prix, blocage, livraison, facturation, sorties), MM (commande d'achat, entrée de marchandises, GR/IR, stock), WM, LE, FI-CO.
