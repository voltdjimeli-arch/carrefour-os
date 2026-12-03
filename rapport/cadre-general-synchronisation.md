# Cadre général et modulaire de synchronisation

## Objet

Un même cadre sert à décrire plusieurs problèmes de concurrence. Il ne prétend pas qu’un algorithme unique les résout tous : on garde un noyau commun (processus, ressources, demandes, états, transitions et propriétés), puis on choisit une politique adaptée au problème étudié.

## Noyau formel

Définir un système de transitions étiqueté

\[
\mathcal S=(P,R,Q,\mathit{Req},\mathit{Rel},\delta,x_0),
\]

où \(P\) est l’ensemble des processus, \(R\) celui des ressources, \(Q_i\) les états locaux, \(\mathit{Req}\) et \(\mathit{Rel}\) les événements de demande et de libération, \(\delta\) la relation de transition, et \(x_0\) l’état initial. L’état global contient les états des processus, les allocations, les files d’attente, les horloges et les décisions de l’ordonnanceur.

Chaque ressource \(r\) a une capacité \(K_r\). Une allocation \(a_{ir}\) respecte toujours \(\sum_i a_{ir}\le K_r\). Les règles du domaine et la politique d’ordonnancement restreignent quelles transitions sont autorisées.

## Modules

1. **Domaine et topologie** : mouvements et zones du carrefour, ou lecteurs/écrivains et objets partagés.
2. **Processus** : automate local et requêtes de ressources, avec contraintes de temps si nécessaire.
3. **Synchronisation** : exclusion mutuelle, sémaphore, moniteur, réservation atomique, ordre global ou autre protocole.
4. **Ordonnancement** : FIFO, priorité, priorité vieillissante, quota, politique équitable ou règle propre au domaine.
5. **Propriétés** : sûreté, vivacité, absence d’interblocage, absence de famine et performances, chacune avec ses hypothèses.
6. **Observabilité et expériences** : traces déterministes, scénarios de faute explicites, métriques et vérification des invariants.

Les modules échangent des événements (demande, accord, attente, libération, expiration, violation). Le domaine n’est pas confondu avec le protocole : un refus de priorité est une décision de politique routière; une exclusion mutuelle est une contrainte de synchronisation.

## Problèmes décrits dans le même cadre

| Problème | Processus et ressources | Propriété ou risque | Familles de politiques à comparer |
|---|---|---|---|
| Interblocage | Processus qui détiennent/demandent plusieurs ressources | Cycle d’attente et absence de transitions de libération | Prévention par ordre total ou demande tout-ou-rien; évitement par état sûr; détection si récupération permise |
| Lecteurs-rédacteurs | Lecteurs et écrivains partagent un objet; plusieurs lecteurs peuvent coexister, un écrivain est exclusif | Sûreté d’accès; famine possible d’une classe | Priorité lecteurs, priorité écrivains, FIFO/équité; sémaphore ou moniteur |
| Famine | Processus continuellement dépassé par d’autres requêtes | Une requête admissible n’est jamais servie | Vieillissement, FIFO entre demandes en conflit, quotas et borne d’attente sous hypothèses explicites |
| Refus de priorité | Processus/mouvements concurrents et règle de priorité | Une demande qui devrait passer est indéfiniment ignorée, ou une requête non autorisée entre | Politique de priorité explicite, équité, vérification de conformité; distinguer refus injustifié et refus sûr |
| Carrefour | Véhicules/processus et zones de conflit/capacités de sortie | Collision, blocage, famine, dépassement de capacité | Ordonnanceur central, admission sûre, priorité paramétrée, dégagement non préemptif |

## Propriétés à spécifier

- **Sûreté** : aucun état interdit n’est atteignable (par exemple deux mouvements incompatibles dans une zone exclusive, ou lecteur et écrivain simultanés en section critique).
- **Vivacité** : une transition utile reste possible ou finit par se produire selon les hypothèses de progression.
- **Absence d’interblocage** : aucun ensemble de processus ne reste bloqué en attente circulaire sans libération possible.
- **Absence de famine** : toute demande admissible finit par être servie. Cela exige des hypothèses sur les durées finies, l’arrivée des requêtes et la politique; la priorité stricte peut violer cette propriété.
- **Conformité de priorité** : les accords respectent la règle déclarée; l’équité peut limiter les dépassements mais ne doit pas contredire une priorité de sécurité.

Ces affirmations ne sont pas interchangeables. Un algorithme peut être sûr et sans interblocage tout en affamant une classe. Une politique équitable peut augmenter l’attente d’une classe prioritaire. Il faut annoncer les compromis et tester les propriétés séparément.

## Implémentation et vérification

Le moteur C applique le protocole et maintient l’état; l’interface ne modifie pas directement les allocations. Chaque action utilisateur devient un événement validé. Les tests normaux explorent des exécutions conformes; les scénarios d’injection de faute sont isolés et signalés. Pour chaque politique, conserver les traces, vérifier les invariants et rapporter attente maximale/moyenne, débit, refus, famine détectée et états bloqués.

Une exploration finie ou une simulation fournit une preuve seulement pour le modèle, les bornes et les hypothèses explorés. Les théorèmes généraux et leurs preuves restent dans le rapport formel LaTeX, qui fait foi dans le dépôt.
