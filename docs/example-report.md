# Exemple de rapport

Audit réel, en lecture seule, du portfolio de Manal Farouqi. Il suit la méthode et le modèle de rapport du skill, en mode `technical`, sur les deux pages du site.

---

# Audit SEO de manalfarouqi.com, version française et anglaise

**Objectif** : vérifier que les deux pages peuvent être explorées et indexées. **Date** : 24 décembre 2026. **Environnement** : production, HTML servi, sans exécuter le JavaScript. **Couverture** : 2 pages sur les 2 du sitemap, `robots.txt`, `sitemap.xml` et 5 adresses de contrôle. **Non fournis** : export Search Console, mesures de terrain, liens entrants.

**Résumé** : aucun blocage trouvé sur les deux pages. Un écart mineur sur le partage de la version anglaise. L'indexation par Google n'a pas pu être vérifiée. Aucun agent spécialisé ni contre-expertise n'est intervenu.

| Contrôle et URL ou fichier | Statut | Preuve du 24 décembre 2026, en production | Impact, priorité et confiance | Correction proposée et test d'acceptation |
|---|---|---|---|---|
| Accès du robot, `/robots.txt` | **PASS** | Seul `/api/` est exclu. Le sitemap est déclaré. | Confiance élevée | |
| Codes HTTP, `/` et `/en/` | **PASS** | 200 en HTML pour les deux | Confiance élevée | |
| Page inconnue, `/page-inexistante` | **PASS** | 404, en texte brut | Confiance élevée | |
| Redirections, `http://` et `www` | **PASS** | 308 vers `https://manalfarouqi.com/` en une étape | Confiance élevée | |
| Directives d'indexation | **PASS** | Aucun `noindex`, ni dans le HTML, ni dans l'en-tête `X-Robots-Tag` de `/` | Confiance élevée | |
| Adresse canonique, `/en` et `/en/` | **PASS** | Les deux répondent 200 avec le même contenu. La canonique et le sitemap indiquent `/en/`. | Doublon déjà signalé à Google. Confiance élevée | |
| Versions de langue | **PASS** | `hreflang` `fr`, `en` et `x-default`, identiques dans les deux pages, avec lien de retour. `lang` correspond au contenu. | Confiance élevée | |
| Titre et description | **PASS** | Présents, différents et dans la langue de chaque page | Confiance élevée | |
| Contenu servi sans JavaScript | **PASS** | Environ 1 500 mots en français et 1 400 en anglais, titres et projets compris | Confiance moyenne : rendu non comparé | |
| Texte de l'image de partage, `/en/` | **FAIL** | `og:image:alt` est en français : « Manal Farouqi en pixel art, lunettes et casque, devant son écran » | Lecteurs d'écran sur les réseaux sociaux. Pas d'effet connu sur le classement. **P3**, confiance élevée | Traduire ce texte. Test : `/en/` sert un `og:image:alt` en anglais. |
| Indexation par Google | **NON VÉRIFIÉ** | Aucun export Search Console | Impossible de dire si les pages apparaissent dans Google | Inspecter les deux URL dans Search Console. Test : « L'URL est sur Google ». |
| Performance | **NON VÉRIFIÉ** | Aucune mesure de terrain ni de laboratoire | | Fournir un rapport PageSpeed Insights daté. |
| Référencement local | **N/A** | Pas d'établissement qui reçoit du public | | |

**Décision** : **GO** pour l'accès et l'indexabilité des deux pages observées.

**Risque résiduel** : l'état dans l'index et la vitesse ressentie restent inconnus.

**Prochaine action** : corriger le texte de l'image en anglais, puis fournir l'inspection des deux URL.
