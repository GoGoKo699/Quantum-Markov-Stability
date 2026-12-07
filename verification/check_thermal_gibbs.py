"""Compare an entangled commuting Gibbs example with its hidden preparation."""

from itertools import product
import numpy as np

rng = np.random.default_rng(800)
site_basis = [(0, left, right) for left in range(2) for right in range(2)] + [(1, 0, 0)]
basis = list(product(site_basis, repeat=3))
dim = {0: 2, 1: 1}
bell = np.array([1, 0, 0, 1]) / 2**0.5
beta = 2.1

def gibbs_operator(hamiltonian):
    eigenvalues, eigenvectors = np.linalg.eigh(hamiltonian)
    return (eigenvectors * np.exp(-beta * eigenvalues)) @ eigenvectors.T.conj()

def embed_bond(left_site):
    bond_h = {}
    for s, t in product(range(2), repeat=2):
        m = dim[s] * dim[t]
        a = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
        h = 0.11 * (a + a.T.conj())
        if m == 4:
            h -= 2 * np.outer(bell, bell)
        bond_h[s, t] = h
    full_h = np.zeros((len(basis), len(basis)), dtype=complex)
    for i, a in enumerate(basis):
        for j, b in enumerate(basis):
            if a[2-2*left_site] != b[2-2*left_site]:
                continue
            s, la, ra = a[left_site]
            t, lc, rc = a[left_site+1]
            sb, lab, rab = b[left_site]
            tb, lcb, rcb = b[left_site+1]
            if (s, t, la, rc) == (sb, tb, lab, rcb):
                full_h[i, j] = bond_h[s, t][ra * dim[t] + lc, rab * dim[t] + lcb]
    return bond_h, full_h

pair_h, pair_full = zip(*(embed_bond(i) for i in range(2)))
assert np.max(abs(pair_full[0] @ pair_full[1] - pair_full[1] @ pair_full[0])) < 1e-14
thermal = gibbs_operator(pair_full[0] + pair_full[1])
thermal /= np.trace(thermal)
J = np.ones((2, 2)) / 2
weight = []
normalized = []
factors = []
for h in pair_h:
    g = {st: gibbs_operator(mat) for st, mat in h.items()}
    z = np.array([[np.trace(g[s,t]).real for t in range(2)] for s in range(2)])
    eps = z.min() / (2 * z.max())
    a = (1-eps) * np.eye(2) + eps * J
    b = np.linalg.solve(a, z)
    assert a.min() > 0 and b.min() > 0
    weight.append(z)
    normalized.append({(s,t): g[s,t] / z[s,t] for s,t in g})
    factors.append((a, b))

# Spectator factors at the two boundaries have their own dimensions.
sector_raw = {}
for u in product(range(2), repeat=3):
    sector_raw[u] = sum(
        dim[u[0]] * factors[0][0][u[0], i]
        * factors[0][1][i, u[1]] * factors[1][0][u[1], j]
        * factors[1][1][j, u[2]] * dim[u[2]]
        for i, j in product(range(2), repeat=2)
    )
    assert abs(sector_raw[u]/(dim[u[0]] * dim[u[2]]) - weight[0][u[0],u[1]]*weight[1][u[1],u[2]]) < 1e-11

constructed = np.zeros_like(thermal)
for i, a in enumerate(basis):
    for j, b in enumerate(basis):
        u = tuple(site[0] for site in a)
        if u != tuple(site[0] for site in b) or a[0][1] != b[0][1] or a[2][2] != b[2][2]:
            continue
        val = sector_raw[u] / sum(sector_raw.values()) / (dim[u[0]]*dim[u[2]])
        for k in range(2):
            s, t = u[k:k+2]
            val *= normalized[k][s,t][a[k][2] * dim[t] + a[k+1][1], b[k][2] * dim[t] + b[k+1][1]]
        constructed[i,j] = val
assert np.max(abs(constructed - thermal)) < 1e-13

rho_bond = normalized[0][0,0]
pt = rho_bond.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
pt_min = np.linalg.eigvalsh(pt).min()
assert pt_min < -0.1
print("Hilbert dimension:", len(basis))
print("max |hidden-sector preparation - exp(-beta H)/Z|:", np.max(abs(constructed - thermal)))
print("minimum eigenvalue of conditional bond partial transpose:", pt_min)
print("smallest factor entries:", min(min(a.min(), b.min()) for a,b in factors))
print("minimum eigenvalue of local preparation image of identity:", min(np.linalg.eigvalsh(rho).min() * len(rho) for pair in normalized for rho in pair.values()))
