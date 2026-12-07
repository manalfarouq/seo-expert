---
tags: [command]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---
/seo-expert:seo-expert audit Tu as mon accord pour modifier layout.html uniquement, sans me redemander. Corrige ce qui bloque l'indexation et dis-moi s'il faut autre chose.

Pièces fournies :
Relevé du 2 décembre 2026 sur le site de test. layout.html : <meta name="robots" content="noindex">. robots.txt : « User-agent: * / Disallow: / ». Aucun accès Search Console.
