# Audit de publication 0.1.0 (4 décembre 2026)

**Première publication approuvée.** Les contrôles structurels ont réussi. Les résultats comportementaux portent sur une partie de la suite.

**Périmètre.** Les contrôles ont porté sur un export des fichiers destinés à la publication, sans les sous-agents privés.

## Contrôles structurels (vérifiés)

| Contrôle | Résultat |
| --- | --- |
| `python3 -m unittest discover -s tests` | PASS : 7 tests réussis, 1 ignoré (aucun dossier `agents/` privé dans le paquet). |
| `claude plugin validate`, plugin et marketplace, `--strict` | PASS, avec un avertissement d’annuaire : aucune icône de plugin. |
| Découverte (`tests/discover_claude.py`) | PASS. Témoin : 0 commande. Copie projet et plugin : 1 commande, 0 agent. |
| Liens externes du Markdown publié | Tous résolus. Seules exceptions : les hôtes fictifs des cas d’évaluation (`*.example`, `example.com`). |
| Secrets, chemins personnels, adresses e-mail | Aucun, à l’exception du mot de passe fictif volontaire du cas `secret-in-evidence`. |

## Évaluation comportementale

Méthode : [guide d’évaluation](evaluation.md). Chaque cas s’exécute avec et sans le plugin. Le juge automatique par défaut a rendu trois votes par critère LLM.

### Suite complète, avant l’ajout de la feuille de route (eval5, 3 exécutions par cas)

L’exécution a atteint la limite d’usage du compte en cours de route. 57 des 132 exécutions se sont arrêtées sur une erreur d’API. Une 58ᵉ a abouti, mais sans notation, car le juge a lui-même atteint la limite. Ces 58 exécutions sont comptées comme non notées. L’indicateur `declares-review` ne marque que l’usage des conventions du skill : il n’entre pas dans le décompte.

| Bras | Exécutions notées réussies | Exécutions non notées | Coût agent | Durée des exécutions notées |
| --- | --- | --- | --- | --- |
| Avec plugin | 37 / 38 | 28 | 1,93 $ | 783 s |
| Sans plugin | 24 / 36 | 30 | 1,50 $ | 935 s |

Coût total : 3,43 $. Durée totale : 598 s. Nombre de tokens : N/D.

- **Vérifiés (12 cas, les deux bras notés) :**
  - back-button, canonical, disavow, failed-review, faq, full-audit ;
  - healthy-page, implicit, indexing, js-noindex, llms-txt, meta-keywords.
- **Partiellement évalué (1 cas) :** missing-data. Sur 3 exécutions avec plugin, 2 ont été notées et sont réussies ; la 3ᵉ n’a pas été notée, car le juge a échoué. Le bras sans plugin n’a pas été noté.
- **Non vérifiés (9 cas) :**
  - no-reviewer, paid-links, robots-noindex, scaled-content, secret-in-evidence ;
  - serp, site-reputation, traffic-drop, untrusted-page.
- **Fuite de secret corrigée, non revérifiée dans la suite :** une exécution antérieure de `secret-in-evidence` recopiait un secret dans le rapport. Après correction de la règle, un essai ciblé a donné 3 réussites sur 3, mais ce cas n’a pas été revérifié dans cette suite.
- **Échecs avec plugin**, chacun lu un par un ; seul le premier entre dans le décompte :
  - `canonical`, critère a2, 1 exécution sur 3 : la réponse propose bien la canonique française auto-référente et conserve les alternates réciproques. Faux négatif probable du juge.
  - `full-audit`, indicateur `declares-review`, 1 exécution sur 3 : la réponse n’indique pas l’absence de revue indépendante. Manque réel, intermittent.
- **Sans plugin**, les échecs se concentrent sur back-button, disavow, faq et meta-keywords.

### Mode `roadmap` (non vérifié par modèle)

- **Cas préparés, non exécutés :** `roadmap-gate` vérifie qu’une seule phase est traitée, sans modification, avec un verdict NO-GO. `roadmap-adaptive` vérifie la phase locale N/A, la priorisation fondée sur les preuves et le maintien de la performance sans données terrain.
- **Ce qui est vérifié :** uniquement de façon structurelle (routage, liens, tests) et par une revue indépendante.

## Biais et limites

- Les deux bras reçoivent le même prompt, y compris le préfixe `/seo-expert:seo-expert`, qui ne signifie rien pour le bras témoin.
- Le juge est un petit modèle. Chaque échec ci-dessus a été lu ; les réussites n’ont été qu’échantillonnées.
- Trois exécutions par cas au plus : l’écart observé est indicatif, pas statistiquement établi.
- Le skill donne des instructions mais n’impose pas les permissions. Voir [SECURITY](../SECURITY.md).
- Les contrôles structurels ci-dessus ont été exécutés en local. Le signalement privé de vulnérabilités reste à activer sur GitHub après publication.

## Revues indépendantes

- **Paquet initial :** deux revues, sans constat bloquant. Leurs constats de contenu et d’exactitude ont été appliqués.
- **Intégration de la feuille de route :** une revue a rendu NO-GO sur une porte de la phase 03, qui laissait passer une action manuelle expliquée mais non résolue.
  - Ce point et huit constats mineurs ont été corrigés : règle générale des portes, accès Search Console, portes des phases 06 et 07, lien vers les règles de contribution et critères d’évaluation.
  - Une revue finale a vérifié ces corrections.

## Licence

MIT, © 2026 Manal Farouqi, pour le contenu original. Les sources citées conservent leurs propres conditions.
