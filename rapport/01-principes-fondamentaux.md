# Carrefour : dérivation depuis les premiers principes

## 1. Point de départ physique

Un véhicule occupe une région de la chaussée pendant un intervalle de temps. Il suit une trajectoire et possède une empreinte non ponctuelle. Un conflit dangereux existe lorsque les empreintes de deux usagers se recouvrent au même instant, ou lorsque l’un ne peut pas poursuivre jusqu’à une zone de dégagement.

Pour un usager \(i\), notons \(P_i(t)\) l’ensemble de l’espace occupé à l’instant \(t\). La sûreté physique demande, pour toute paire incompatible \(i,j\),

\[
P_i(t)\cap P_j(t)=\varnothing\quad\text{pour tout }t.
\]

Cette condition est le point de départ; elle ne dépend pas encore d’un panneau, d’un feu, d’un pays ni d’un algorithme informatique.

## 2. Pourquoi parler de ressource partagée ?

La chaussée est un espace partagé, mais « le carrefour entier » n’est pas forcément une ressource exclusive. On peut découper l’espace en zones \(Z\) assez précises pour repérer les trajectoires incompatibles. Chaque zone \(z\) a une capacité \(K_z\), et chaque mouvement \(m\) demande un ensemble de zones \(D(m)\) ainsi qu’un espace aval de sortie.

Dans une approximation discrète, soit \(a_{iz}(t)\) l’occupation du processus \(i\) dans la zone \(z\). Une condition nécessaire de sûreté est

\[
\sum_i a_{iz}(t)\le K_z\quad\forall z,t.
\]

Le modèle par zones est valide seulement si la discrétisation conserve tous les conflits pertinents. Les distances de sécurité, incertitudes de position et marges de freinage doivent être intégrées aux empreintes ou aux zones.

## 3. De la ressource à la synchronisation

Un processus routier annonce un mouvement, demande les ressources qu’il utilisera et avance selon sa cinématique. L’ordonnanceur décide si la demande peut être admise compte tenu des allocations actuelles, des autres mouvements simultanés, des règles de circulation et de la sortie disponible.

Le mécanisme de synchronisation protège la sûreté; la politique de priorité choisit parmi les mouvements sûrs. Il faut donc vérifier deux questions distinctes :

1. **Sûreté :** l’admission peut-elle produire une collision ou bloquer une sortie ?
2. **Ordonnancement :** parmi les admissions sûres, qui attend et qui passe ?

Un refus de priorité peut désigner une violation de la règle (un usager admis à tort) ou une injustice d’ordonnancement (une demande légitime constamment dépassée). Le modèle doit préciser lequel avant de le mesurer.

## 4. Interblocage et limites de la prévention

Si un processus peut entrer en détenant une zone puis attendre une seconde, plusieurs processus peuvent former une attente circulaire. Une politique de demande tout-ou-rien brise cette attente partielle : aucun processus en attente ne détient une zone. La réservation doit inclure l’espace de sortie et les mouvements incompatibles.

Cette conclusion est conditionnelle : elle suppose notamment des durées d’occupation bornées, l’absence de panne, et qu’une demande puisse être satisfaite dans un carrefour libre. Un embouteillage de réseau peut encore bloquer les arrivées si les files débordent depuis l’aval; il faut donc modéliser la capacité des files et des routes de sortie. La prévention d’un interblocage local n’implique pas automatiquement la fluidité globale du réseau.

## 5. Ce qui relève d’une politique, pas d’un principe physique

La priorité à droite, les feux, les règles de giratoire et les catégories d’urgence sont des politiques de circulation ou des règles juridiques. Elles varient selon le contexte. On les ajoute au modèle comme paramètres après avoir défini la géométrie et les conflits. Une priorité stricte peut être conforme à une règle locale tout en causant la famine d’autres demandes; ce compromis doit apparaître dans les propriétés et métriques.

## 6. Pont vers les autres problèmes de concurrence

Le noyau abstrait est commun : processus, ressources à capacité finie, demandes, allocations, libérations, ordonnancement et propriétés. Les lecteurs-rédacteurs deviennent un autre domaine : lecteurs partagent un objet, tandis qu’un écrivain requiert l’accès exclusif. L’interblocage, la sûreté d’accès et la famine se formalisent dans le même langage, mais exigent des politiques et preuves propres à chaque cas.

## 7. Questions ouvertes avant le calcul d’une instance

- Quelle géométrie et quels mouvements autorisés ?
- Comment construire les trajectoires et marges de sécurité à partir des voies ?
- Quelle précision de zones suffit à conserver tous les conflits ?
- La sortie et les files aval ont-elles une capacité limitée dans la première maquette ?
- Quelles règles de priorité le cours demande-t-il, et quelles sont seulement des options de l’application ?
- Les processus sont-ils modélisés comme agents logiques dans un simulateur déterministe ou comme threads/processus POSIX réellement concurrents ?