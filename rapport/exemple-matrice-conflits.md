# Exemple calculé : matrice de conflits d’un croisement

## Hypothèses de la maquette

Ce calcul est une hypothèse de travail, pas un plan routier ni une règle juridique. On prend un croisement orthogonal à quatre branches, circulation à droite, une voie entrante par branche, et seulement quatre mouvements tout droit. Les voies sont séparées latéralement et les empreintes/marges sont supposées tenir dans leurs couloirs, sauf aux quatre croisements représentés ci-dessous. On ignore ici piétons, vélos, virages, files aval, feux et priorités.

On pose l’axe \(x\) vers l’est et \(y\) vers le nord. Les deux mouvements nord-sud suivent des lignes parallèles \(x=-w/2\) et \(x=+w/2\); les deux mouvements ouest-est suivent \(y=-w/2\) et \(y=+w/2\). Les quatre intersections donnent les zones exclusives :

| Zone | Coordonnées idéalisées | Mouvements qui la traversent |
|---|---:|---|
| \(z_{SW}\) | \((-w/2,-w/2)\) | N→S, W→E |
| \(z_{NW}\) | \((-w/2,+w/2)\) | N→S, E→W |
| \(z_{SE}\) | \((+w/2,-w/2)\) | S→N, W→E |
| \(z_{NE}\) | \((+w/2,+w/2)\) | S→N, E→W |

Chaque zone a capacité \(K_z=1\). Le découpage est valable seulement sous les hypothèses de séparation des couloirs ci-dessus; il faut le recalculer si la largeur, le rayon des véhicules ou les marges changent.

## Matrice mouvement-zone

Dans l’ordre des colonnes \((z_{SW},z_{NW},z_{SE},z_{NE})\), une valeur 1 signifie que le mouvement utilise la zone :

\[
B=
\begin{array}{c|cccc}
 & z_{SW}&z_{NW}&z_{SE}&z_{NE}\\\hline
N\to S&1&1&0&0\\
S\to N&0&0&1&1\\
W\to E&1&0&1&0\\
E\to W&0&1&0&1
\end{array}
\]

Les séquences ordonnées sont \(\sigma_{N\to S}=(z_{NW},z_{SW})\), \(\sigma_{S\to N}=(z_{SE},z_{NE})\), \(\sigma_{W\to E}=(z_{SW},z_{SE})\), \(\sigma_{E\to W}=(z_{NE},z_{NW})\). L’ordre est utile pour l’automate de déplacement; la réservation atomique peut néanmoins demander la séquence complète avant l’entrée.

## Graphe et matrice de conflits

Deux mouvements reçoivent une arête s’ils demandent au moins une même zone de capacité 1. Dans l’ordre \((N\to S,S\to N,W\to E,E\to W)\), la matrice d’adjacence sans diagonale est :

\[
C=
\begin{array}{c|cccc}
 & N\to S&S\to N&W\to E&E\to W\\\hline
N\to S&0&0&1&1\\
S\to N&0&0&1&1\\
W\to E&1&1&0&0\\
E\to W&1&1&0&0
\end{array}
\]

Ainsi, le couple N→S et S→N est compatible dans cette maquette, comme W→E et E→W. Les mouvements d’axes différents se disputent une zone et ne sont pas admis simultanément. Cette compatibilité est seulement spatiale selon l’abstraction choisie; les temps de dégagement et l’espace aval restent à vérifier avant chaque admission.

## Vérification à refaire sur la géométrie réelle

1. Tracer les quatre couloirs avec leur largeur et une enveloppe véhicule explicite.
2. Vérifier que les zones couvrent tout recouvrement possible des enveloppes, sans oublier les marges.
3. Recalculer \(B\) depuis les trajectoires, puis dériver \(C_{mn}=1\) si \(\sum_z B_{mz}B_{nz}>0\).
4. Ajouter les mouvements de virage un à un; leurs conflits ne peuvent pas être déduits de ce tableau.
5. Ajouter la capacité des sorties et des files. Le fait qu’un mouvement soit spatialement compatible ne garantit pas que sa sortie soit libre.

Ce calcul démontre comment dériver un graphe depuis des hypothèses explicites. Il ne prouve pas que l’instance représente un carrefour réel et ne fixe aucune règle de priorité.