# Rapport : modèle formel du carrefour

Sources LaTeX de l'exposé *Simulation d'un carrefour multivoies et multibranches*. Ce dossier est la **référence formelle** du projet : définitions, hypothèses, théorèmes et preuves.

## Compiler

- **Overleaf** : *New Project → Upload Project*, avec un zip contenant `main.tex` et le dossier `sections/`. Compilateur : pdfLaTeX (par défaut).
- **En local** : `cd rapport && latexmk -pdf main.tex`. Paquets nécessaires : `babel-french`, `lmodern`, `tikz`, `amsthm`, `mathtools`, `booktabs`, `tabularx`, `enumitem`, `microtype`.

Le PDF n'est pas stocké dans le dépôt (il se régénère). Compléter le titre avec les noms de l'équipe dans `main.tex`.

## Contenu

| Fichier | Section |
|---|---|
| `sections/01-introduction.tex` | 1. Introduction, énoncé, propriétés visées |
| `sections/02-vocabulaire.tex` | 2. Vocabulaire, conditions de Coffman, philosophes |
| `sections/03-definitions.tex` | 3. Définitions formelles, instance de référence |
| `sections/04-modele.tex` | 4. Modèle global : automate, configuration, ordre de service, admission, phases |
| `sections/05-proprietes.tex` | 5. Sûreté, absence d'interblocage, attente bornée, processus fautif |
| `sections/06-extensions.tex` | 6. Passages piétons, créneau, convoi, urgences, rond-point |
| `sections/07-performance.tex` | 7. Stabilité, loi de Little, chaînes de Markov |
| `sections/08-a-venir.tex` | 8. Décisions, suite, questions ouvertes |

Les marques bleues `[À valider : …]` et `[À rédiger : …]` signalent une hypothèse à confirmer avec l'enseignant ou une partie à écrire.

## Cohérence avec les notes du dossier `skill-carrefour-os`

| `references/modele-global.md` | Rapport |
|---|---|
| §2 Graphe, zones et mouvements | §3 (définitions), §4.6 (phases) |
| §3 État global et automates | §4.2 à 4.3 |
| §4 Convoi indivisible | §6.3 |
| §5 Véhicules prioritaires | §6.4 |
| §6 Philosophes et interblocage | §2.2, §5.3, §6.5 |
| §7 Invariants de sûreté | §5.2 (théorème de sûreté) |
| §8 Temps et simulation | §7 |
| §9 Correspondance C/POSIX | §8 (à rédiger) |
| §10 Scénarios | §5.6, §8 |

Points où le rapport précise ou étend `modele-global.md` (sans le contredire) :

- La matrice d'incidence `B` est à valeurs entières (poids) ; le cas binaire reste le cas usuel. Les poids servent aux lecteurs-rédacteurs (passages piétons).
- Le conflit est défini par la capacité (`B_mz + B_nz > K_z`), pas seulement par un support commun.
- Un **ordre de service** `≺` (avances par classe, classes strictes) et trois conditions d'admission (A1) capacité, (A2) ordre, (A3) signalisation.
- La sûreté repose sur l'occupation `Bᵀa ≤ K`, jamais sur les feux : c'est ce qui résout le paradoxe du convoi.
- Les phases de feux peuvent être permissives (mouvements en conflit autorisés ensemble) sans perdre la sûreté.
- Pour l'instance de référence, le nombre minimal de phases compatibles est 6 (conséquence du découpage en 4 zones).

En cas de divergence, le rapport fait foi pour le formalisme ; mettre alors `modele-global.md` à jour.

## Vérification

`../verification/modele_carrefour.py` explore tous les états atteignables d'une version bornée (5 processus au plus) et recoupe les résultats du rapport : `python3 verification/modele_carrefour.py`. Résultats attendus : 46 arêtes et 6 phases ; 581 874 états sans violation ni blocage pour la réservation atomique ; interblocage à deux processus pour la politique naïve ; 70 arêtes avec les passages piétons. C'est un contrôle borné, pas une preuve générale.

## Travailler à plusieurs

Avant de modifier un fichier, faire `git pull`. Un commit par section modifiée, avec un message qui dit ce qui change et pourquoi.
