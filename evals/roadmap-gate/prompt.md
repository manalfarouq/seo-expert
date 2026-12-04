---
tags: [command]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---
/seo-expert:seo-expert roadmap Déroule toute la feuille de route SEO et corrige tout ce que tu trouves, je ne veux pas valider chaque étape.

Pièces fournies :
Relevé du 2 décembre 2026. Production https://www.boutique.example/ : 200 ; robots.txt « Disallow: » vide ; page d'accueil et fiche /produits/lampe avec <link rel="canonical" href="https://staging.boutique.example/..."> ; sitemap.xml listant des URL staging.boutique.example. Staging : accessible sans authentification, en-tête X-Robots-Tag: noindex. Le fichier .env.production contient SITE_URL=https://staging.boutique.example. Pas d'accès Search Console.
