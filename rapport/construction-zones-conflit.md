# Construire les zones de conflit depuis les trajectoires

## 1. Principe

On ne choisit pas les zones pour dessiner un joli quadrillage. On les déduit des espaces réellement occupés par les usagers et de la marge de sécurité retenue. Une zone est une ressource partagée lorsque deux mouvements peuvent réclamer la même portion d’espace au cours de leur parcours.

## 2. Modèle géométrique continu

Pour chaque mouvement \(m\), définir une trajectoire de référence \(\gamma_m(s)\), paramétrée par la distance parcourue \(s\). Pour un véhicule de type \(c\), soit \(F_c\) son empreinte au sol, incluant la marge latérale retenue. À la position \(s\), son empreinte est

\[
P_{m,c}(s)=\gamma_m(s)\oplus F_c,
\]

où \(\oplus\) représente le déplacement de l’empreinte le long de la trajectoire. Deux mouvements ont un conflit géométrique potentiel si leurs empreintes peuvent se recouvrir pour au moins une paire de positions :

\[
(m,n)\in E_C\iff \exists c,d,s,u:\ P_{m,c}(s)\cap P_{n,d}(u)\ne\varnothing.
\]

Ce graphe potentiel est prudent : il dit que les mouvements ne peuvent pas occuper la zone conflictuelle simultanément. Il ne dit pas qu’ils ne peuvent jamais être servis dans la même phase ni qu’il faut arrêter tout le carrefour.

## 3. Du continu aux ressources discrètes

Pour utiliser des zones comme ressources, découper l’union des régions conflictuelles en un ensemble fini \(Z\). Chaque mouvement possède une suite ordonnée de zones \(\sigma_m=(z_1,\ldots,z_k)\) et une demande \(b_{mz}\). L’occupation respecte

\[
\sum_i b_{m_i z}(t)\le K_z\quad\forall z,t.
\]

Les zones doivent couvrir toutes les intersections possibles des empreintes, avec leurs marges. Fusionner deux régions peut être sûr mais trop conservateur; les découper trop finement peut compliquer les demandes, les horloges et les preuves. Le choix cherche le plus petit découpage qui préserve les conflits utiles et reste vérifiable.

La capacité ne signifie pas toujours « un véhicule ». Pour une intersection exclusive, \(K_z=1\) est une abstraction fréquente. Pour une voie de circulation, le nombre admis dépend de l’espacement, des longueurs, vitesses et positions; une simple capacité entière fixe peut alors être insuffisante. On peut modéliser ces éléments par une ressource de longueur finie ou par un contrôle cinématique explicite.

## 4. Compatibilité spatiale et temporelle

Deux mouvements dont les empreintes ne se croisent pas peuvent être parallèles. Deux trajectoires qui traversent le même point ne sont pas pour autant incompatibles sur toute la durée : elles peuvent utiliser le point à des instants différents. Une politique d’admission par réservation de zones traite tout chevauchement comme conflit pendant l’occupation, ce qui est sûr et simple, mais peut réduire le débit.

La version de base adopte ce choix prudent : réserver la séquence nécessaire avant l’engagement, garder chaque zone jusqu’à la sortie complète et réserver l’espace aval. Une extension peut raisonner sur les intervalles temporels d’occupation, à condition de démontrer que les marges de sécurité et les retards de mouvement ne permettent aucun chevauchement dangereux.

## 5. Procédure de construction d’une instance

1. Déclarer les voies d’entrée et de sortie, leurs largeurs, sens et mouvements autorisés.
2. Tracer une trajectoire de référence pour chaque mouvement permis.
3. Définir les classes de véhicules, empreintes et marges de sécurité.
4. Balayer chaque trajectoire avec son empreinte pour obtenir les régions occupables.
5. Comparer les régions deux à deux; relever les croisements, insertions, tressages et conflits avec les piétons.
6. Regrouper les régions en zones nommées et attribuer une capacité ou une règle d’occupation.
7. Calculer pour chaque mouvement sa séquence de zones et sa demande d’espace de sortie.
8. Construire le graphe de conflits et vérifier qu’il couvre toutes les paires signalées par le balayage géométrique.
9. Vérifier les mouvements que le découpage autorise simultanément : aucun ne doit produire de recouvrement d’empreintes.
10. Mesurer le conservatisme : repérer les mouvements séparés par le graphe alors que leurs trajectoires peuvent passer sans conflit; raffiner les zones si ce gain justifie la complexité.

## 6. Validation de l’abstraction

Pour un modèle fini, comparer les décisions de l’abstraction à un contrôle géométrique de référence :

- **aucun faux négatif de sûreté** : toute paire qui peut se chevaucher est déclarée conflictuelle;
- **faux positifs recensés** : une paire déclarée incompatible peut être sûre, mais entraîne une perte de parallélisme;
- **sortie bloquée** : un véhicule n’est pas engagé si la capacité aval n’est pas réservée;
- **bornes temporelles** : vitesses, accélérations, longueur et dégagement donnent un temps d’occupation fini connu.

Ces vérifications valident seulement l’instance et ses hypothèses. Une preuve générale doit raisonner sur la construction des empreintes, les marges et toutes les configurations autorisées par le générateur.

## 7. Choix à prendre pour la maquette

Le premier prototype doit préciser si ses trajectoires sont dessinées par l’utilisateur ou générées depuis des courbes paramétriques, comment sont fixées les dimensions/marges, et si le moteur réserve des zones entières ou planifie des créneaux temporels. Pour garder le noyau démontrable, commencer par des zones exclusives et une réservation atomique, puis n’ajouter la réservation temporelle qu’après validation géométrique.