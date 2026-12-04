# Règles antispam de Google Search

Qualifier une pratique demande trois éléments : la règle, le fait observé sur le site et l’intention ou l’effet que la règle exige. En cas de doute, décrire le risque et le contrôle à mener. [Texte de référence](https://developers.google.com/search/docs/essentials/spam-policies) (relevé le 3 décembre 2026).

| Pratique (nom officiel) | Ce qu’il faut chercher |
|---|---|
| Cloaking | Contenu différent servi aux moteurs et aux visiteurs pour manipuler le classement. Un accès payant n’en relève pas si Google voit le contenu comme un abonné et que les consignes d’échantillonnage flexible sont suivies |
| Doorway abuse | Pages créées pour des requêtes voisines qui renvoient vers une même destination |
| Expired domain abuse | Domaine expiré racheté et réaffecté surtout pour exploiter sa réputation avec un contenu faible |
| Hacked content | Contenu, code, redirections ou pages ajoutés sans autorisation |
| Hidden text and link abuse | Texte ou liens destinés aux moteurs, invisibles pour les personnes |
| Keyword stuffing | Répétition de mots ou de listes pour manipuler le classement |
| Link spam | Liens créés surtout pour le classement, dont liens payés sans qualification |
| Machine-generated traffic | Requêtes automatisées envoyées à Google sans autorisation |
| Malicious practices | Logiciels malveillants ou indésirables, détournement du bouton retour |
| Misleading functionality | Promesse d’un service ou d’une fonction que la page ne fournit pas |
| Scaled content abuse | Nombreuses pages produites surtout pour le classement, sans apport, quel que soit le moyen (IA comprise) |
| Scraping | Contenu d’autrui republié sans valeur ajoutée |
| Site reputation policy (auparavant « abuse ») | Contenu de tiers hébergé principalement pour profiter des signaux du site hôte |
| Sneaky redirects | Redirections qui trompent le visiteur ou le moteur |
| Thin affiliation | Pages affiliées reprenant le marchand sans apport propre |
| User-generated spam | Spam introduit par les fonctions de contribution des utilisateurs |

Google range à part d’autres motifs de rétrogradation ou de retrait : demandes légales, retraits de données personnelles, contournement des règles, arnaques et fraude.

## Cas à traiter avec précision

- **Réputation de site.** La présence de contenu tiers ne suffit pas. Les conséquences diffèrent selon le territoire depuis la modification du 28 août 2026 : hors EEE, risque d’action manuelle sur l’affichage ; dans l’EEE, les pages peuvent être évaluées séparément du domaine principal, sans rétrogradation manuelle à ce titre ; la notification figure néanmoins dans le rapport Actions manuelles et un réexamen reste possible. Demander les marchés visés avant de conclure.
- **Détournement du bouton retour.** Règle ajoutée en avril 2026. Reproduire le parcours : entrer sur la page, utiliser Retour, observer l’historique. Examiner aussi les scripts publicitaires tiers qui provoquent le comportement.
- **Contenu à grande échelle.** Examiner un échantillon de la série : information propre à chaque page, vérification des faits, utilité sans la requête visée. Le volume ou l’usage d’une IA ne suffisent pas à eux seuls.
- **Réponses d’IA.** Les règles s’appliquent aussi aux tentatives de manipulation des réponses génératives de Search (mai 2026).

## Conséquences et reprise

Les systèmes automatiques ou un examen humain peuvent rétrograder ou retirer des pages. Une action manuelle apparaît dans Search Console. Corriger toutes les pages concernées, puis laisser le propriétaire demander un réexamen en décrivant les corrections ; attendre la décision avant une nouvelle demande. Un contournement (nouveau sous-domaine ou site) aggrave le cas. [Actions manuelles](https://support.google.com/webmasters/answer/9044175)

Un piratage ou un risque pour les visiteurs relève du rapport des problèmes de sécurité : nettoyer l’ensemble du site, fermer la faille, puis demander l’examen. Signaler au propriétaire sans mener de test intrusif. [Problèmes de sécurité](https://support.google.com/webmasters/answer/9044101)
