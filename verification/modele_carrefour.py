#!/usr/bin/env python3
"""Vérification bornée du modèle de carrefour (exposé, §5.6 et §6.1).

Instance de référence : 4 branches (N, E, S, O), 4 zones z1..z4 de capacité 1,
mouvements qui suivent les voies (droite : 1 zone, tout droit : 2, gauche : 3).

Contrôles effectués :
  1. nombre chromatique du graphe de conflits (phases de feux) ;
  2. politique ATOMIQUE (réservation tout-ou-rien) : exploration exhaustive des
     états atteignables, comptage des violations de sûreté et des blocages ;
  3. politique NAÏVE (zone par zone) : recherche d'un interblocage ;
  4. extension « passages piétons » : conflits et nombre chromatique.

Limites : instance fixe, mode sans signal, MAXP processus présents au plus.
Ce n'est pas une preuve pour un nombre quelconque de processus.
"""
import collections
import itertools

CHEMINS = {  # zones traversées, dans l'ordre (indices 0..3 = z1..z4)
    'N→S': [0, 3], 'N→O': [0], 'N→E': [0, 3, 2],
    'E→O': [1, 0], 'E→N': [1], 'E→S': [1, 0, 3],
    'S→N': [2, 1], 'S→E': [2], 'S→O': [2, 1, 0],
    'O→E': [3, 2], 'O→S': [3], 'O→N': [3, 2, 1],
}
MVTS = list(CHEMINS)
K = [1, 1, 1, 1]
SUPPORT = {m: set(z) for m, z in CHEMINS.items()}
MAXP = 5  # nombre maximal de processus présents simultanément


def graphe_conflits(poids, cap):
    """m et n sont en conflit s'il existe z avec poids[m][z] + poids[n][z] > cap[z]."""
    noms = list(poids)
    return {m: {n for n in noms if n != m and
                any(poids[m].get(z, 0) + poids[n].get(z, 0) > cap[z] for z in range(len(cap)))}
            for m in noms}


def nombre_chromatique(adj):
    """Plus petit k tel que le graphe soit k-coloriable (retour arrière)."""
    ordre = sorted(adj, key=lambda m: -len(adj[m]))

    def colorable(k):
        col = {}

        def bt(i):
            if i == len(ordre):
                return True
            m = ordre[i]
            interdit = {col[n] for n in adj[m] if n in col}
            for c in range(k):
                if c in interdit:
                    continue
                if c > max(col.values(), default=-1) + 1:
                    break
                col[m] = c
                if bt(i + 1):
                    return True
                del col[m]
            return False
        return bt(0)
    return next(k for k in range(1, len(adj) + 1) if colorable(k))


def occupation(actifs):
    o = [0] * len(K)
    for m in actifs:
        for z in CHEMINS[m]:
            o[z] += 1
    return o


def successeurs_atomique(etat):
    """Politique atomique : (A1) capacité et (A2) ordre d'arrivée entre supports communs."""
    actifs, attente = etat
    sorties = []
    if len(actifs) + len(attente) < MAXP:
        sorties += [(actifs, attente + (m,)) for m in MVTS]            # demande
    sorties += [(actifs[:i] + actifs[i + 1:], attente) for i in range(len(actifs))]  # libération
    o = occupation(actifs)
    for i, m in enumerate(attente):                                     # admission
        if any(o[z] + 1 > K[z] for z in CHEMINS[m]):
            continue
        if any(SUPPORT[attente[j]] & SUPPORT[m] for j in range(i)):
            continue
        sorties.append((tuple(sorted(actifs + (m,))), attente[:i] + attente[i + 1:]))
    return sorties


def explorer_atomique():
    vus = {((), ())}
    file = collections.deque(vus)
    violations = blocages = 0
    while file:
        actifs, attente = etat = file.popleft()
        if any(c > k for c, k in zip(occupation(actifs), K)):
            violations += 1
        if not actifs and attente:  # rien ne tourne : le plus petit en attente doit être admissible
            if not any(not any(SUPPORT[attente[j]] & SUPPORT[m] for j in range(i))
                       for i, m in enumerate(attente)):
                blocages += 1
        for t in successeurs_atomique(etat):
            if t not in vus:
                vus.add(t)
                file.append(t)
    return len(vus), violations, blocages


def successeurs_naif(etat):
    """Politique naïve : acquisition zone par zone, en gardant les zones déjà prises."""
    tenues = [0] * len(K)
    for m, k in etat:
        for z in CHEMINS[m][:k]:
            tenues[z] += 1
    sorties = []
    if len(etat) < MAXP:
        sorties += [tuple(sorted(etat + ((m, 0),))) for m in MVTS]      # arrivée (non comptée comme progrès)
    progres = []
    for i, (m, k) in enumerate(etat):
        if k == len(CHEMINS[m]):                                        # tout acquis : traverse, libère
            progres.append(etat[:i] + etat[i + 1:])
        elif tenues[CHEMINS[m][k]] + 1 <= K[CHEMINS[m][k]]:             # acquiert la zone suivante
            progres.append(tuple(sorted(etat[:i] + ((m, k + 1),) + etat[i + 1:])))
    return sorties, progres


def chercher_interblocage():
    vus = {()}
    file = collections.deque(vus)
    while file:
        etat = file.popleft()
        arrivees, progres = successeurs_naif(etat)
        if etat and not progres:
            return etat
        for t in arrivees + progres:
            if t not in vus:
                vus.add(t)
                file.append(t)
    return None


def instance_avec_passages(np_=3):
    """Passages piétons : eps_b (voie entrante), sig_b (voie sortante), capacité np_."""
    branches = ['N', 'E', 'S', 'O']
    idx = {}
    n = 4
    for b in branches:
        idx[('eps', b)] = n
        idx[('sig', b)] = n + 1
        n += 2
    cap = [1] * 4 + [np_] * 8
    poids = {}
    for m, chemin in CHEMINS.items():
        a, b = m.split('→')
        w = {z: 1 for z in chemin}
        w[idx[('eps', a)]] = np_
        w[idx[('sig', b)]] = np_
        poids[m] = w
    for b in branches:
        poids['p_' + b] = {idx[('eps', b)]: 1, idx[('sig', b)]: 1}
    return poids, cap


if __name__ == '__main__':
    poids = {m: {z: 1 for z in ch} for m, ch in CHEMINS.items()}
    adj = graphe_conflits(poids, K)
    print('Conflits :', sum(len(v) for v in adj.values()) // 2, 'arêtes sur 66 ;',
          'nombre chromatique =', nombre_chromatique(adj))
    n, v, b = explorer_atomique()
    print(f'Atomique : {n} états, {v} violations de sûreté, {b} blocages')
    print('Naïve    : interblocage atteint ->', chercher_interblocage())
    pw, cap = instance_avec_passages()
    adj2 = graphe_conflits(pw, cap)
    vv = sum(1 for a, b in itertools.combinations([m for m in pw if not m.startswith('p_')], 2) if b in adj2[a])
    print('Passages : arêtes totales', sum(len(x) for x in adj2.values()) // 2, 'sur 120 ;',
          'véhicule-véhicule', vv, '; nombre chromatique =', nombre_chromatique(adj2))
