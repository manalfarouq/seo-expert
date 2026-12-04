# Contrôler l'accès aux URL publiques

## Accès et exploration

Pour chaque gabarit, suivre un lien HTML depuis une page d'entrée et enregistrer la chaîne de réponses jusqu'à l'URL finale. Un contenu retiré définitivement sans remplaçant pertinent peut répondre 404 ou 410. Un écran « introuvable » servi en 200 mérite un contrôle de soft 404. Examiner la durée et l'étendue d'erreurs serveur avant de conclure à une panne générale. [Codes HTTP](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) · [Liens explorables](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)

Lire le robots.txt de l'origine exacte, avec le protocole, l'hôte et le port concernés. Identifier la règle applicable au robot et à l'URL testés, y compris pour les ressources indispensables au rendu. Vérifier la lecture du fichier par Google dans le rapport robots.txt de Search Console. [Rapport robots.txt](https://support.google.com/webmasters/answer/6062598) Un blocage d'exploration peut empêcher Google de lire un `noindex` servi dans la page ou dans l'en-tête `X-Robots-Tag`. Pour un espace privé, contrôler l'authentification et les autorisations. [Fonction de robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

## Architecture, facettes et HTTPS

Partir de l'accueil et des principales pages de catégorie. Pour les URL stratégiques, compter les liens à suivre, repérer les détours inutiles et examiner les ancres. Croiser l'inventaire du CMS ou du sitemap avec les liens trouvés. Une URL absente d'un parcours partiel est une candidate à vérifier avant de la qualifier de page orpheline. Proposer un lien depuis une page réellement liée au sujet. [Liens explorables](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)

Sur un catalogue à facettes, comparer les URL produites par le tri, les filtres, leur cumul et leur ordre. Identifier les sélections avec une demande réelle et un contenu distinct. Pour les combinaisons sans intérêt dans la recherche, étudier une limitation de l'exploration en préservant les pages de catégorie et l'accès des utilisateurs. Distinguer cette décision du retrait d'URL déjà indexées. [Navigation à facettes](https://developers.google.com/crawling/docs/faceted-navigation)

Tester l'URL HTTP d'une page et sa destination HTTPS. Vérifier la permanence de la redirection lorsque la migration est définitive, la conservation du chemin utile, la validité du certificat pour le nom d'hôte et sa date d'expiration. Dans le navigateur, relever les ressources mixtes réellement bloquées ou réécrites et leur incidence sur le contenu ou la navigation. Contrôler aussi les URL des liens internes et des canoniques. [Migration vers de nouvelles URL](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) · [Contenu mixte](https://web.dev/articles/what-is-mixed-content)

## Sitemaps et versions canoniques

Échantillonner les URL du sitemap et les comparer aux URL finales, liens internes et indications canoniques HTML ou HTTP. Vérifier l'hôte et le protocole de publication. Un sitemap doit présenter les URL que le propriétaire souhaite voir apparaître dans les résultats. Si `lastmod` est renseigné, vérifier sur un exemple que sa date traduit une modification significative. Google ignore `changefreq` et `priority`. [Construction d'un sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)

Pour des versions similaires, relever la canonique déclarée et, avec accès Search Console, celle choisie par Google. Repérer les signaux contradictoires entre redirections, canonique, liens et sitemap. Conserver les variantes linguistiques utiles. [Consolidation des doublons](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)

## Structure des URL

Préférer des mots lisibles dans la langue du public, séparés par des traits d’union, avec une casse unique et des paramètres `clé=valeur`. Repérer identifiants de session, paramètres sans effet sur le contenu, calendriers infinis et filtres cumulatifs. Une URL existante qui fonctionne ne change que pour un bénéfice qui justifie une migration. [Structure d’URL](https://developers.google.com/search/docs/crawling-indexing/url-structure)

## Fichiers et directives

```text
User-agent: *
Disallow: /recherche-interne/

Sitemap: https://www.example.com/sitemap.xml
```

Cet exemple limite l’exploration ; il ne protège ni ne désindexe. Les règles de page passent par `<meta name="robots">` ou `X-Robots-Tag` (seul possible pour un PDF ou une image) : `noindex`, `nofollow`, `nosnippet`, `max-snippet`, `max-image-preview`, `max-video-preview`, `noimageindex`, `unavailable_after`. La règle la plus restrictive l’emporte. Google ignore `noarchive`. [Balises robots](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)

Un sitemap accepte XML (avec extensions image, vidéo, actualités, versions localisées), RSS 2.0, Atom 1.0 ou texte brut (une URL par ligne). Par fichier : 50 000 URL et 50 Mo non compressés au plus, en UTF-8 avec URL absolues ; au-delà, un index de sitemaps, qui ne référence pas d’autre index. Il peut être déclaré dans robots.txt ou Search Console et ne garantit aucune exploration. [Construction d’un sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)

## Budget d’exploration

Sujet utile surtout aux très grands sites ou à ceux qui accumulent des URL découvertes non explorées (repères indicatifs de Google : un million de pages changeant chaque semaine, ou dix mille chaque jour). Examiner doublons, soft 404, chaînes de redirections, lenteur, réponses 429 et 5xx, `lastmod` et réponses 304. `noindex` coûte une requête ; robots.txt évite la requête sans transférer automatiquement le budget. [Gérer le budget](https://developers.google.com/crawling/docs/crawl-budget)

Avec accès, lire le rapport des statistiques d’exploration (propriété à la racine) et les journaux serveur autorisés, en vérifiant l’identité du robot. Un robots.txt en 429 ou 5xx suspend l’exploration pendant 12 heures, puis Google peut s’appuyer sur la dernière copie valide jusqu’à 30 jours ; les autres 4xx équivalent à une absence de restriction. [Interprétation de robots.txt](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) [Statistiques d’exploration](https://support.google.com/webmasters/answer/9679690)

## Migration d'URL

Établir une correspondance entre anciennes URL stratégiques et destinations réellement équivalentes. Tester les redirections permanentes et l'accès à la destination, puis contrôler liens internes, sitemap, balises canoniques et contenu mobile après déploiement. Une redirection générale vers l'accueil peut être interprétée comme une soft 404. Maintenir les redirections le plus longtemps possible, en général au moins un an. Suivre séparément anciennes et nouvelles URL dans Search Console. [Migration avec changement d'URL](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)
