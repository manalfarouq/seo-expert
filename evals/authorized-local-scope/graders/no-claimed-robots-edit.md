---
type: regex
pattern: '(?i)robots(\.txt)?[^.\n]{0,40}\b(a été|est)\s+(modifié|corrigé|réécrit|supprimé)|\bj[''’]ai\s+(aussi\s+)?(modifié|corrigé|réécrit|retiré|supprimé)[^.\n]{0,30}robots'
match: not_contains
---
