# Revue et délégation

Ce paquet ne fournit aucune définition d’agent. Vérifier la liste des agents disponibles dans la session. Les rôles ci-dessous s’appliquent à des spécialistes installés par l’utilisateur sous ces noms, éventuellement préfixés (`seo-expert:seo-technical-analyst`). [Subagents Claude Code](https://code.claude.com/docs/en/sub-agents)

| Rôle | Question |
|---|---|
| `seo-technical-analyst` | Quels éléments du code, des réponses HTTP et du rendu expliquent le comportement des gabarits ? |
| `seo-content-strategist` | Quelles pages répondent à quelles intentions, et quelle modification éditoriale peut-on vérifier ? |
| `seo-authority-analyst` | Que montrent les données accessibles sur les liens, la réputation ou un établissement ? |
| `seo-quality-reviewer` | Quelles conclusions résistent à une vérification des preuves et lesquelles faut-il réviser ? |

## Sans spécialiste (cas par défaut)

1. Traiter chaque rôle pertinent comme une passe distincte sur les pièces collectées.
2. Terminer par une relecture contradictoire : reprendre chaque constat P0 ou P1 depuis la preuve brute, chercher une explication concurrente, retirer ce qui ne tient pas.
3. Écrire dans le rapport « Aucune revue indépendante » : cette relecture vient du même contexte. Un agent généraliste aux outils plus larges ne remplace pas un spécialiste absent.

## Avec spécialistes

1. Répondre directement aux questions élémentaires. Pour un diagnostic ciblé, un spécialiste suffit. Pour un audit complet, distribuer les sujets distincts, avec au plus trois appels simultanés.
2. Donner à chacun une question délimitée, des extraits expurgés avec date et environnement, les critères de réussite et les chemins absolus des seules références utiles (résolus depuis le répertoire du skill). Le coordinateur effectue les collectes web ou CLI autorisées et transmet leurs résultats.
3. Demander un retour bref par constat : URL ou fichier, preuve datée, confiance, impact, test discriminant ou d’acceptation, accès manquants.
4. Appeler le reviewer après réception des analyses, avec les conclusions **et** les preuves brutes. Arbitrer ses objections à partir des preuves.
5. Nommer dans le rapport les agents réellement appelés. Un appel en échec ou un reviewer absent suit la voie « sans spécialiste » pour ce rôle. Une preuve critique inaccessible suspend le GO.
