# Sites rendus avec JavaScript

Comparer trois états d’une même URL : réponse HTTP, HTML initial, DOM rendu. [Bases JavaScript](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) · [Dépannage](https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript)

| Contrôle | Règle et test |
|---|---|
| `noindex` initial | Google peut sauter le rendu d’une page qui porte `noindex` ; le retirer ensuite par script est peu fiable. Une page à indexer doit sortir du serveur sans cette directive. |
| Codes HTTP | Une page absente doit répondre 404, une page protégée 401. Un statut autre que 200 peut ne pas être rendu. |
| Soft 404 d’application monopage | Une vue « introuvable » en 200 doit rediriger vers une URL répondant 404 ou injecter `noindex`. |
| Navigation | Liens `<a href>` vers de vraies URL, gérées avec l’API History. Les fragments `#` ne désignent pas des pages distinctes. |
| Actions utilisateur | Googlebot ne clique pas et refuse les demandes d’autorisation. Le contenu essentiel doit se charger sans ces gestes. |
| État | Cookies, `localStorage` et `sessionStorage` ne persistent pas d’une page à l’autre pour le rendu. |
| Canonique | Garder la même valeur dans le HTML initial et après rendu ; une seule balise. Si le serveur ne peut pas l’écrire, l’injecter et l’omettre du HTML initial. |
| Ressources | Scripts et styles nécessaires autorisés par robots.txt ; noms de fichiers avec empreinte pour éviter un cache périmé. |
| Compatibilité | Détection des fonctions et repli ; contenu accessible par HTTP même si l’application utilise WebSocket ou WebRTC. |
| Composants web, accès payant | Contenu projeté visible dans le DOM rendu ; un voile côté client ne protège pas un contenu réservé. |

Google traite le JavaScript, mais présente le rendu côté serveur ou le prérendu comme une bonne option : la page s'affiche plus vite et reste lisible par les robots qui n'exécutent pas JavaScript. Ce n'est pas une exigence d'indexation.

## Framework

Relever le framework, sa version et le mode de rendu par gabarit avant toute proposition. Pour Next.js avec App Router, contrôler les métadonnées générées, les fichiers `sitemap` et `robots`, le statut réel de `notFound()` en production et le contenu présent avant hydratation ; confirmer chaque API dans la [documentation de la version installée](https://nextjs.org/docs). Pour un autre framework, appliquer les mêmes observations à ses équivalents. Tester la compilation de production : le serveur de développement peut différer.
