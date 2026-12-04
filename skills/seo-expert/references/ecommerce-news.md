# Commerce en ligne, Discover et actualité

## Catalogue

Partir du parcours accueil → catégorie → produit par liens `<a href>`. Croiser sitemap, flux Merchant Center s’il existe et liens internes. [Commerce dans Search](https://developers.google.com/search/docs/specialty/ecommerce)

- **Pagination, « voir plus », défilement infini.** Donner à chaque page une URL propre, la lier en séquence et laisser à chacune sa canonique plutôt que celle de la page 1. Google n’utilise plus `rel="next"`/`rel="prev"` et ne clique pas sur les boutons. [Pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading)
- **Tri et filtres.** Tenir hors de l’index les variantes sans demande propre (voir la navigation à facettes dans [technical-seo](technical-seo.md)).
- **Variantes et indisponibilité.** Vérifier qu’une variante utile est adressable. Pour un produit retiré, choisir entre page maintenue avec disponibilité exacte, redirection vers un équivalent réel ou 404/410.
- **Balisage produit.** Distinguer fiches marchandes (achat possible) et extraits de produit (avis, comparaison). Confronter prix, devise, disponibilité, livraison et retours à la page visible. [Données structurées produit](https://developers.google.com/search/docs/appearance/structured-data/product)

## Discover

Une page indexée et conforme aux règles de Discover est éligible, sans balise spéciale ni garantie. Contrôler un titre fidèle sans appât, une grande image d’au moins 1 200 px de large (plus de 300 000 pixels, 16:9 conseillé) déclarée par `og:image` ou le balisage, et `max-image-preview:large`. Traiter ce trafic comme variable et le mesurer dans son rapport dédié. [Discover](https://developers.google.com/search/docs/appearance/google-discover)

## Actualité

Distinguer l’article lié à un événement du guide durable. Vérifier date visible exacte, auteur ou responsable, correction signalée et pages d’archives accessibles. Un sitemap d’actualités suit des règles propres : les relire dans la [documentation des sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap) avant de le recommander. Les conditions actuelles de Google Actualités sont à confirmer à la source ; sans consultation, les marquer NON VÉRIFIÉ.
