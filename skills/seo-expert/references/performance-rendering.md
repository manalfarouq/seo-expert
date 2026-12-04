# Rendu mobile et performance

Choisir un parcours et une page représentative. Capturer le HTML initial, puis le DOM rendu sur mobile, avec les conditions du test. Comparer le corps de page, les liens, les images et les directives robots. Examiner les ressources bloquées et les contenus qui dépendent d'un clic ou d'un défilement. L'absence d'un texte dans le HTML initial justifie de tester son rendu. Avec autorisation, confronter le résultat du navigateur aux observations de l'inspection d'URL. [Rendu JavaScript](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) · [Indexation orientée mobile](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing)

## Mesurer les Core Web Vitals

Au 3 décembre 2026, les seuils « bons » au 75e percentile des visites sont LCP ≤ 2,5 s, INP ≤ 200 ms et CLS ≤ 0,1. Indiquer si les données de terrain concernent l'URL, un groupe ou l'origine, la période et le type d'appareil. Si elles sont absentes, conserver NON VÉRIFIÉ pour le terrain. Un test Lighthouse reste exploitable pour reproduire un problème. Le TBT de laboratoire ne mesure pas l'INP des visiteurs. [Définitions et seuils](https://web.dev/articles/vitals) · [Core Web Vitals et recherche](https://developers.google.com/search/docs/appearance/core-web-vitals)

| Symptôme | Première investigation |
|---|---|
| Affichage lent du contenu principal (LCP) | Identifier l'élément mesuré, sa découverte, le délai de réponse et son chargement. Examiner le chargement différé si l'image principale est visible dès l'ouverture. |
| Interaction lente (INP) | Reproduire une interaction précise et isoler le délai d'entrée, les traitements et l'affichage suivant. |
| Décalages visuels (CLS) | Relever ce qui bouge ainsi que l'espace réservé aux médias, polices ou composants injectés. |

Pour une image lourde, comparer dimensions affichées et dimensions téléchargées. Tester un encodage approprié (WebP ou AVIF si pertinent), les variantes responsive et le chargement différé des médias hors écran. Pour un ralentissement lié aux ressources répétées ou aux scripts, examiner les en-têtes de cache, le poids transféré et la chronologie d'exécution avant de proposer une modification. [Performance des images](https://web.dev/learn/performance/image-performance)

Répéter le même parcours après correction en conservant appareil et conditions de mesure. Si le diagnostic dépend du framework, relever sa version et consulter sa documentation avant de proposer un changement d'architecture.
