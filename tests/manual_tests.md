# Manual Tests

| Fonction | Entrée | Résultat attendu | OK |
|----------|---------|------------------|----|
| average_score | [] | 0.0 | ✅ |
| average_score | sample.csv | moyenne | ✅ |
| load_csv | sample.csv | 10 lignes | ✅ |
| filter_by_min_score | 10 | étudiants admis | ✅ |
| summarize | sample.csv | résumé | ✅ |
| summarize | [] | statistiques à 0 | ✅ |