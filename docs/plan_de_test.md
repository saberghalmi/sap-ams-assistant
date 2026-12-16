# Plan de test

| Réf. | Type | Cas | Résultat attendu | Test automatisé |
|---|---|---|---|---|
| T01 | Fonctionnel | Ticket « prix à zéro » | module SD + article KB-SD-001 | `test_module_et_suggestion` |
| T02 | Fonctionnel | Ticket commande d'achat ME21N | module MM | idem |
| T03 | Fonctionnel | Mots-clés « urgent / production » | priorité P1, niveau N2 | `test_priorite`, `test_p1_toujours_n2` |
| T04 | Fonctionnel | Article N1 avec confiance suffisante | niveau N1 + brouillon avec étapes | `test_n1_si_article_n1_et_confiance` |
| T05 | Fonctionnel | Texte sans rapport | niveau N2, aucune suggestion | `test_inconnu_va_en_n2` |
| T06 | Technique | Changement de statut valide / invalide | mis à jour / erreur | `test_ajout_et_statut`, `test_statut_invalide` |
| T07 | Technique | Ticket P1 ouvert depuis 10 h | SLA dépassé | `test_sla_depasse` |
| T08 | Technique | Rapport et export CSV | totaux corrects, en-tête CSV | `test_rapport_et_csv` |
| T09 | Technique | Cycle API complet | 201, 200, rapport, CSV, page HTML | `test_cycle_complet` |
| T10 | Technique | Erreurs API | 422, 404 | `test_erreurs` |
