# Configuration minimale d’un carrefour

## But

Définir les données minimales qu’il faut connaître pour construire une simulation. La géométrie décrit où les usagers peuvent aller; les règles décrivent quand ils ont le droit d’y aller. Les deux ne doivent pas être fusionnées.

## Entités requises

- **Configuration** : identifiant, type géométrique, sens de circulation et unités.
- **Branche** : connexion entre le réseau extérieur et le nœud de carrefour.
- **Voie** : branche, sens (entrée/sortie), ordre latéral et capacité de file.
- **Mouvement** : voie d’entrée, voie de sortie, trajectoire et ensemble des zones demandées.
- **Zone** : région de conflit, capacité et géométrie ou référence à celle-ci.
- **Politique** : règle d’autorisation, ordre de priorité, traitement d’égalité et stratégie d’équité.
- **Paramètres cinématiques** : vitesse, accélération, dimensions des véhicules et marge de sécurité.

Chaque identifiant référencé doit exister; chaque mouvement doit commencer sur une voie d’entrée et finir sur une sortie compatible. Une configuration invalide ne démarre pas la simulation. Les règles de priorité restent un module distinct de la forme géométrique.

## Schéma déclaratif de départ

Le format ci-dessous est illustratif (JSONC avec commentaires), non une norme d’échange. La configuration d’exemple est une hypothèse de maquette : quatre branches, une voie d’entrée et une voie de sortie par branche, circulation à droite. Elle ne prétend pas reproduire un site réel ni fixer le code de la route. Pour garder l’exemple court, une seule zone centrale exclusive représente tous les conflits; cette abstraction est sûre mais très conservatrice, puisqu’elle empêche tout passage simultané. Un vrai modèle devra découper la zone pour autoriser les mouvements compatibles.

```jsonc
{
  "schema_version": 1,
  "id": "demo-cross-4",
  "kind": "at_grade_intersection",
  "handedness": "right",
  "branches": [
    { "id": "N", "angle_deg": 0 },
    { "id": "E", "angle_deg": 90 },
    { "id": "S", "angle_deg": 180 },
    { "id": "W", "angle_deg": 270 }
  ],
  "lanes": [
    { "id": "N.in.0", "branch": "N", "role": "entry", "queue_capacity": 8 },
    { "id": "N.out.0", "branch": "N", "role": "exit", "queue_capacity": 8 },
    { "id": "E.in.0", "branch": "E", "role": "entry", "queue_capacity": 8 },
    { "id": "E.out.0", "branch": "E", "role": "exit", "queue_capacity": 8 },
    { "id": "S.in.0", "branch": "S", "role": "entry", "queue_capacity": 8 },
    { "id": "S.out.0", "branch": "S", "role": "exit", "queue_capacity": 8 },
    { "id": "W.in.0", "branch": "W", "role": "entry", "queue_capacity": 8 },
    { "id": "W.out.0", "branch": "W", "role": "exit", "queue_capacity": 8 }
  ],
  "zones": [
    { "id": "conflict.center", "capacity": 1 }
  ],
  "movements": [
    {
      "id": "N_to_S",
      "from_lane": "N.in.0",
      "to_lane": "S.out.0",
      "path": ["conflict.center"],
      "speed_limit_mps": 8.0
    }
  ],
  "policy": {
    "controller": "central_scheduler",
    "admission": "atomic_path_and_exit",
    "priority_rule": "configurable",
    "tie_break": "fifo",
    "starvation_control": "aging"
  },
  "vehicle_defaults": {
    "length_m": 4.5,
    "max_acceleration_mps2": 2.0,
    "safety_gap_m": 2.0
  }
}
```

La configuration déclare ici un seul mouvement autorisé pour garder l’exemple lisible; une instance complète doit énumérer tous les mouvements que l’utilisateur peut choisir. Les angles servent à l’affichage seulement. Les trajectoires, zones partagées et demandes doivent être calculées ou saisies explicitement; l’application ne doit pas déduire une règle de priorité du seul dessin.

## Séparer données et règles

La même géométrie peut être exécutée sous plusieurs politiques (priorité, feux, équité ou politique expérimentale). Inversement, une même politique peut servir sur plusieurs géométries. Une commande graphique modifie un paramètre par un événement validé; elle ne change pas directement l’allocation des zones. Les changements de topologie s’appliquent simulation arrêtée, ou après un état de transition sûr.

## Dérivation vers les contraintes mathématiques

Pour chaque mouvement \(m\), l’instance fournit sa demande \(b_{mz}\) sur chaque zone \(z\). Avec une capacité \(K_z\), un ensemble de véhicules admis \(A\) n’est compatible que si

\[
\sum_{i\in A} b_{m_i z}\le K_z\quad\text{pour toute zone }z,
\]

et si chaque véhicule dispose de sa sortie et de son espace aval. La règle d’autorisation filtre ensuite les ensembles compatibles; la politique d’équité choisit entre les demandes admissibles. Cette distinction permet de changer les priorités sans réécrire la géométrie.

## Questions à trancher avant une configuration réelle

1. Quelles formes (intersection simple et giratoire) seront implémentées en premier ?
2. Les voies/mouvements seront-ils dessinés par l’utilisateur ou générés depuis quelques paramètres ?
3. Les zones de conflit seront-elles calculées depuis des trajectoires géométriques ou éditables dans l’interface ?
4. Les files d’approche et de sortie seront-elles bornées dans la première maquette ?
5. L’ordonnanceur fera-t-il avancer un simulateur discret unique, ou l’implémentation utilisera-t-elle réellement des threads POSIX ?
