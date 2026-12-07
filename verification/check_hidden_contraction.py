"""Finite checks of the conditional contraction with hidden and quantum memory."""

import numpy as np

rng = np.random.default_rng(82)

def random_state(d):
    a = rng.normal(size=(d,d)) + 1j*rng.normal(size=(d,d))
    rho = a @ a.T.conj()
    return rho/np.trace(rho)

def reduce(rho, axes, total):
    a = rho.reshape((2,)*(total*2))
    for i in sorted(set(range(total))-set(axes), reverse=True):
        a = np.trace(a, axis1=i, axis2=i+total)
        total -= 1
    return a.reshape((2**total, 2**total))

def ent(rho):
    s = np.linalg.eigvalsh(rho)
    s = s[s>1e-15]
    return -s @ np.log(s)

def cmi(rho, A, B, C, total):
    return ent(reduce(rho,A+B,total)) + ent(reduce(rho,B+C,total)) - ent(reduce(rho,B,total)) - ent(rho)

def reorder(rho, order):
    n = len(order)
    return rho.reshape((2,)*(2*n)).transpose(order + [i+n for i in order]).reshape((2**n,2**n))

def emit(omega, resource, unitary):
    # Input ABX times LMRT. Unitary mixes X,L. Their second output is discarded.
    u = np.kron(np.kron(np.eye(4),unitary),np.eye(8))
    v = u @ np.kron(omega,resource) @ u.T.conj()
    return reduce(v, (0,1,2,4,5,6), 7)

def reset_output(rho):
    """Completely reset Y and keep the other five qubits."""
    rest = reduce(rho, (0, 1, 3, 4, 5), 6)
    pure_zero = np.array([[1.0, 0.0], [0.0, 0.0]])
    reset = reorder(np.kron(rest, pure_zero), [0, 1, 5, 2, 3, 4])
    assert np.linalg.matrix_rank(reset, tol=1e-10) <= 32
    return reset

max_emission_error = 0
max_ratio = 0
for sample in range(40):
    # R and T are outgoing quantum and classical memory. T is diagonal.
    core = []
    for s in range(2):
        x, y = random_state(8), random_state(8)
        a = rng.uniform(0.05,0.95)
        core.append(reorder(np.block([[a*x, np.zeros_like(x)],[np.zeros_like(y),(1-a)*y]]),[1,2,3,0]))
    rho = [random_state(8) for _ in range(2)]
    s = rng.uniform(0.05,0.95)
    omega = reorder(np.block([[s*rho[0], np.zeros_like(rho[0])],
                    [np.zeros_like(rho[1]),(1-s)*rho[1]]]), [1,2,3,0])
    unitary, _ = np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))
    pin = cmi(omega, (0,), (1,), (2,3), 4)
    p = rng.uniform(0.1,0.7)
    prod = [np.kron(reduce(c,(0,1),4), np.eye(4)/4) for c in core]
    output_ok = s*emit(rho[0],prod[0],unitary)+(1-s)*emit(rho[1],prod[1],unitary)
    output_other = s*emit(rho[0],core[0],unitary)+(1-s)*emit(rho[1],core[1],unitary)
    output = p*output_ok + (1-p)*output_other
    for apply_output_map in (lambda matrix: matrix, reset_output):
        replacement = apply_output_map(output_ok)
        remainder = apply_output_map(output_other)
        mixed = apply_output_map(output)
        replacement_marginal = reduce(replacement, (0, 1, 2, 3), 6)
        remainder_marginal = reduce(remainder, (0, 1, 2, 3), 6)
        error = np.max(np.abs(replacement_marginal - remainder_marginal))
        max_emission_error = max(max_emission_error, error)
        assert abs(cmi(replacement, (0,), (1, 2, 3), (4, 5), 6)) < 1e-12
        pout = cmi(mixed, (0,), (1, 2, 3), (4, 5), 6)
        assert pout <= (1-p)*pin + 1e-12
        max_ratio = max(max_ratio, pout / ((1-p)*pin))
print("tested random cq steps, each with and without a final pure reset:", sample+1)
print("maximum branch emission mismatch:", max_emission_error)
print("maximum CMI to guaranteed bound ratio:", max_ratio)

# Negative control: independent fair coin R enters the emitted Y=A xor R.
# Both conditional channels have independent (fixed) R, but the emitted
# correlations differ. The averaged CMI reaches log(2).
counterexample = np.zeros((8,8))
for a in range(2):
    for r in range(2):
        y = a ^ r
        i = 4*a+2*y+r
        counterexample[i,i] = 1/4
assert abs(cmi(counterexample,(0,),(1,),(2,),3)-np.log(2)) < 1e-12
print("unequal emission negative control CMI [nats]:", cmi(counterexample,(0,),(1,),(2,),3))
