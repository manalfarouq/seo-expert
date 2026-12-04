# Décider et vérifier un balisage

Identifier le contenu visible et l'affichage recherché. Vérifier dans la galerie Google si une fonctionnalité correspond au type de page. Un type du vocabulaire Schema.org peut servir à décrire une entité même si Google ne propose aucun résultat enrichi associé. [Galerie des fonctionnalités Google](https://developers.google.com/search/docs/appearance/structured-data/search-gallery)

**FAQ.** Google a cessé d'afficher les résultats enrichis FAQ le 7 mai 2026. Conserver une rubrique de questions si elle répond à un besoin du public. Omettre toute promesse de résultat enrichi Google liée à `FAQPage`. Avant de retirer un balisage existant, vérifier si un autre consommateur en dépend. [Journal officiel, entrée du 8 mai 2026](https://developers.google.com/search/updates?hl=fr)

1. Sur une page représentative, identifier l'entité, sa relation avec la page et les données visibles qui justifient les valeurs. Vérifier notamment prix, devise, disponibilité, avis et dates lorsqu'ils s'appliquent.
2. Comparer le balisage rendu aux propriétés requises et recommandées de la fonctionnalité choisie. Une propriété recommandée manquante peut constituer une amélioration. Une donnée fausse appelle une correction même si le test syntaxique réussit.
3. Enregistrer l'URL ou l'extrait, l'outil, la date, le type reconnu et les erreurs. Le Rich Results Test vérifie les types Google pris en charge. Une validation syntaxique générale couvre une autre question. Un test réussi rend un affichage envisageable sans le garantir. [Règles relatives aux données structurées](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
