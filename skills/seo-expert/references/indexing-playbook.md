# Expliquer l'état d'une URL

Recueillir sur l'URL publique exacte le statut et la date de dernière exploration dans Search Console, puis relever l'état servi aujourd'hui. Un test en direct ne révèle pas à lui seul si la page figure dans l'index. Sans accès au rapport, qualifier le résultat d'indexation de NON VÉRIFIÉ. [Inspection d'URL](https://support.google.com/webmasters/answer/9012289)

| Observation | Contrôle discriminant |
|---|---|
| Découverte, actuellement non indexée | Comparer les liens entrants, le sitemap et la disponibilité du serveur sur des pages homologues. Une date de découverte ne prédit pas la prochaine visite. |
| Explorée, actuellement non indexée | Examiner le contenu réellement rendu, la ressemblance avec une autre page et les erreurs fonctionnelles. Formuler les hypothèses qui restent à vérifier. |
| Exploration bloquée | Identifier la règle robots applicable et l'intention du propriétaire pour cette URL. |
| Exclusion par noindex | Chercher la directive dans le document et les en-têtes de la réponse publique. Vérifier que le robot peut encore la lire. |
| Autre URL canonique | Comparer les versions en concurrence, la canonique déclarée, celle retenue, les redirections et le sitemap. |
| Page en erreur | Vérifier le contenu du GET final. Distinguer suppression prévue, soft 404 et indisponibilité serveur. |

Après une correction autorisée, tester l'URL et une page comparable. Dater séparément la mise en production, le dernier passage connu de Google et la mesure ultérieure dans Search Console. Une demande d'indexation nécessite une autorisation distincte. [Réponses HTTP](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) · [Rendu JavaScript](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)

Selon le symptôme, approfondir avec [robots, canoniques et réponses](technical-seo.md) ou [le rendu JavaScript](javascript-seo.md).

**Retrait urgent.** L’outil Suppressions masque temporairement une URL (environ six mois) ; un retrait durable passe par la suppression, la protection par authentification ou `noindex`. L’action revient au propriétaire. [Suppressions](https://support.google.com/webmasters/answer/9689846)

L’API Indexing est réservée aux pages d’offres d’emploi (`JobPosting`) et de vidéo en direct (`BroadcastEvent`). [API Indexing](https://developers.google.com/search/apis/indexing-api/v3/quickstart)
