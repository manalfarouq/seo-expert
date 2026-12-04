# Situer un problème dans la recherche Google

| Question | Preuve exploitable | Limite |
|---|---|---|
| Google peut-il découvrir l'URL ? | Lien HTML depuis une page connue, présence dans un sitemap accessible | La découverte ne fixe pas la date du passage du robot |
| Le robot peut-il récupérer le contenu ? | Règle robots applicable, réponse HTTP, ressources et rendu ; dernier passage si disponible | Une réponse locale ne décrit pas nécessairement la version publique |
| Google a-t-il retenu cette version ? | État de l'URL inspectée dans Search Console, date d'exploration, canonique choisie si disponible | Un test en direct porte sur l'accès actuel |
| La page apparaît-elle pour le public recherché ? | Impressions et clics sur la propriété, par période, requête disponible et contexte | L'indexation laisse ouverte la question du classement pour une requête |

En cas de HTTP 200, examiner encore le contenu renvoyé et les directives applicables. Un document vide, une erreur fonctionnelle et une fiche complète peuvent partager le même code. Une recherche avec `site:` fournit des exemples, sans inventaire exhaustif. Consigner les éléments qui permettraient de départager les hypothèses avant toute correction. [Fonctionnement de la recherche](https://developers.google.com/search/docs/fundamentals/how-search-works) · [Exigences techniques](https://developers.google.com/search/docs/essentials/technical) · [Inspection d'URL](https://support.google.com/webmasters/answer/9012289)

## Classement et référencement payant

Le classement dépend de la requête, de la langue, du lieu et de nombreux systèmes ; aucune action isolée ne fixe une position. Examiner pertinence, utilité, fiabilité, liens et expérience de page, puis mesurer. Google n’accepte aucun paiement pour classer une page dans les résultats naturels. Face à une demande de « visibilité rapide », séparer les deux leviers : une annonce (SEA) est facturée et identifiée comme publicité ; un gain naturel (SEO) dépend de travaux dont l’effet reste incertain. Fixer pour chacun son budget, son horizon et son indicateur. [Classement](https://developers.google.com/search/docs/ranking)
