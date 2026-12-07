# Markov stability of commuting Gibbs chains under local noise

A one-dimensional, finite-temperature Gibbs state of a commuting nearest-neighbor Hamiltonian retains exponentially decaying spatial conditional mutual information after a bounded-depth circuit of uniformly faithful local channels. A final layer of arbitrary independent one-site CPTP maps is allowed, including complete dephasing or reset.

## Positive hidden Markov preparations

Consider a finite open chain with site dimension at most $`d\ge2`$. Let $`h_i`$ be hidden labels on edges, with at most $`q`$ values per edge. They form a possibly inhomogeneous Markov chain with each transition probability at least $`\mu\gt0`$. Deterministic boundary labels are permitted. Site $`i`$ has a conditional density matrix $`\omega_i(h_{i-1},h_i)\ge\delta I_i`$, with $`0\lt\delta\le1/d`$. The physical input is the mixture of these product states over the hidden chain. The circuit acts on the physical sites without access to the hidden labels.

The circuit has depth at most $`D\ge1`$, range at most $`r\ge1`$, independent gate environments, and $`\Phi_g(I)\ge\alpha I`$ for all gates, with $`0\lt\alpha\le1`$. A product of arbitrary one-site CPTP maps can follow it. Set

```math
w=Dr,\qquad K=4w+1,\qquad p=\mu\delta^K\alpha^{KD},
\qquad m(b)=\max\{0,\lfloor b/K\rfloor-2\}.
```

For every consecutive tripartition $`A:B:C`$ of the physical output,

```math
I(A:C\mid B)\le (4w\log d+2\log q)(1-p)^{m(|B|)} .
```

The constants are uniform in volume and endpoint sizes. Two-sided shielding has the same prefactor multiplying the sum of the two buffer decay terms.

## Conditional contraction with two memories

The [circuit regrouping](circuit-regrouping.md) is an identity of channels, so it applies before averaging over hidden labels. Conditional on the full hidden chain, the first coarse layer produces a product of block states with spectral floor $`\delta^K\alpha^{KD}`$. Given the hidden incoming label $`s`$ at the start of a block, the future labels are independent of past labels. The fresh block input is therefore independent of the previously emitted outputs and quantum memory, conditioned on $`s`$.

Write the incoming state as $`\omega_{ABXS}`$, classical on $`S`$. Systems $`A`$ and $`B`$ are the emitted prefix and the already emitted buffer. The register $`X`$ is the retained physical strip. Given $`S=s`$, the fresh block resource is

```math
W_s=\sum_t \Pr(S'=t\mid S=s)\,
 \sigma_{LMR}^{s,t}\otimes |t\rangle\langle t|_{S'} .
```

The conditional state $`\sigma_{LMR}^{s,t}`$ averages over the internal hidden labels. A product of positive stochastic matrices retains the terminal factor's entrywise floor, and averaging preserves the block spectral floor. Thus $`W_s\ge p I_{LMRS'}`$. Let $`W_{s,LM}=\operatorname{Tr}_{RS'}W_s`$ and let $`\kappa_{RS'}`$ be the normalized identity. Then

```math
W_s\ge p\,W_{s,LM}\otimes\kappa_{RS'}.
```

Decompose $`W_s`$ into the replacement product with weight $`p`$ and the normalized positive remainder with weight $`1-p`$. Each branch is a CPTP operation controlled by the incoming classical label. Both apply the same boundary map $`XL\to Y`$, emit $`M`$, and discard the old hidden label. The two output states agree on $`ABYM`$ because their $`LM`$ marginals agree for every $`s`$. In the replacement branch $`RS'`$ is independent of the entire emitted state. In the remainder branch, the chain rule and data processing give

```math
I(A:RS'\mid BYM)
\le I(A:YMRS'\mid B)
\le I(A:XS\mid B).
```

By conditional-entropy concavity and the agreement on $`ABYM`$, the averaged step obeys

```math
I(A:RS'\mid BYM)_{\rm out}
\le(1-p)I(A:XS\mid B)_{\rm in}.
```

Apply trailing one-site channels when their physical sites are emitted. These maps leave both memories untouched and preserve the equality of the two emitted marginals, so the same proof applies.

At the start of a complete-cell buffer, the incoming memory has dimension at most $`d^w q`$. At the end the full suffix is produced by a channel on the live quantum memory and outgoing hidden label. After $`k`$ complete cells, CMI is at most $`(2w\log d+2\log q)(1-p)^k`$. For an arbitrary buffer with complete cells, use the [chain-rule inequality](spatial-decay.md#3-arbitrary-positions-of-the-cuts) to move its two partial cells into the endpoints. There are at least $`m(|B|)`$ complete cells. Independent padding is consistent with this hidden model by using deterministic padding labels, independent at the joins, and padding site states $`I/d`$.

For short buffers with no complete cell, the input mutual information across the physical cut is at most $`\log q`$. Each half is generated independently from the shared classical cut label, whose entropy is at most $`\log q`$. The [gate cut bound](spatial-decay.md#1-a-cut-mutual-information-bound) adds at most $`4w\log d`$. Trailing product channels cannot increase the cut mutual information. The theorem's prefactor covers both cut cases. The two-sided result follows from the same [two-cut chain rule](spatial-decay.md#4-two-sided-shielding-on-a-line). Fixed finite-region CMI is continuous under local thermodynamic limits, so the same bounds hold for every such limit. Macroscopic endpoints with finite buffers can be included by monotone enlargement of endpoint intervals.

## Commuting nearest-neighbor Gibbs states

Take $`H=\sum_i h_{i,i+1}+\sum_i v_i`$ with pairwise commuting terms of norm at most $`J`$, and $`\beta\ge0`$ with $`\beta J`$ finite. The local algebra decomposition underlying [Bravyi and Vyalyi](../references/sources.md#bv05) yields

```math
\mathcal H_i=\bigoplus_{u_i}\mathcal H_{i,u_i}^L\otimes\mathcal H_{i,u_i}^R\otimes\mathcal H_{i,u_i}^F.
```

Expand each adjacent bond term in an independent operator basis on its other site. Commutativity implies that their respective coefficient algebras on the shared site commute. Decompose the left algebra into full matrix algebras with multiplicities. The right algebra acts on the multiplicities and admits the same decomposition there. The common commutant acts on $`F`$ in each joint sector. The on-site term $`v_i`$ lies in that commutant. In a given pair of sectors, a bond acts on $`R_iL_{i+1}`$ only.

Conditional on a sector string, the Gibbs state is a product over independent bond and remaining site factors. The sector weights are proportional to

```math
\prod_i W_i(u_i,u_{i+1})\prod_i a_i(u_i),\qquad
W_i(u,v)=\operatorname{Tr}e^{-\beta h_{i,i+1}^{u,v}}.
```

Here $`a_i`$ is the remaining on-site partition function, including the dimension of any unused boundary factors. With $`m_0=e^{-\beta J}`$ and $`M_0=d^2 e^{\beta J}`$, the bond weights lie in $`[m_0,M_0]`$ and the site weights in $`[m_0,d e^{\beta J}]`$.

Factor each positive, possibly rectangular $`W_i=A_iB_i`$. If the left sector count is $`q_i\le d`$, use

```math
e=\frac{m_0}{2M_0},\qquad
A_i=(1-e)I+e\,\frac{\boldsymbol 1\boldsymbol 1^{\mathsf T}}{q_i},\qquad
B_i=A_i^{-1}W_i .
```

The inverse subtracts $`e`$ times each column mean and divides by $`1-e`$. Thus each entry of $`B_i`$ lies between $`m_0/2`$ and $`2M_0`$, and every entry of $`A_i`$ is at least $`e/d`$. The intermediate index of this multiplication is the hidden edge label. Given its neighboring hidden labels $`s,t`$, site $`i`$ has independent sector weights $`g_i(u\mid s,t)=a_i(u)B_{i-1}(s,u)A_i(u,t)`$. Omitted endpoint factors equal one. Put

```math
\ell=\min\{1,e/d,m_0/2\},\quad U=\max\{1,2M_0\},\quad
g_-=m_0\ell^2,\quad g_+=d e^{\beta J} U^2,\quad \Gamma=d g_+/g_- .
```

The weights $`g_i`$ lie in $`[g_-,g_+]`$. The hidden transfer weights $`T_i(s,t)=\sum_u g_i(u\mid s,t)`$ lie in $`[g_-,d g_+]`$. The normalized transition from $`s`$ to $`t`$ is proportional to $`T_i(s,t)`$ times the backward partition weight at $`t`$. These backward weights vary by at most a factor $`\Gamma`$ across $`t`$, since their defining sum starts with another uniformly positive transfer matrix. At the terminal sentinel their ratio is one. Therefore $`\mu=1/(d\Gamma^2)`$ suffices uniformly.

Prepare each physical site in its maximally mixed state within the sampled sector. After averaging over the site sector conditioned on $`s,t`$, its density matrix is bounded below by $`\delta I_i`$ with $`\delta=g_-/(d^2g_+)`$. Each sector probability is at least $`g_-/(dg_+)`$, and its dimension is at most $`d`$. Summing over hidden labels reproduces the exact Gibbs sector probabilities.

Now use two layers of sector-controlled bond replacement on alternating bonds and one layer of sector-controlled site replacement on the remaining factors. Each bond map projects onto the two site sectors, then replaces $`R_iL_{i+1}`$ by its conditional Gibbs state. The site map acts analogously. These maps are CPTP and preserve the sector weights. In each block the identity maps to $`m\rho_{\rm Gibbs}\otimes I_{\rm untouched}`$, where $`m`$ is the replaced dimension. The norm bound on the Hamiltonian gives $`m\rho_{\rm Gibbs}\ge e^{-2\beta J}I`$. Each preparation gate is therefore uniformly faithful, and the three layers prepare the exact Gibbs density from the correlated hidden Markov input.

Prepend these layers to the given circuit and apply the hidden Markov theorem with $`q\le d`$, the displayed $`\mu,\delta`$, the given depth plus three, range at least two, and the minimum of the given faithfulness floor and $`e^{-2\beta J}`$.

## Boundary of the conclusion

The decay length may increase as temperature tends to zero, depth increases or the faithfulness floor vanishes. Intermediate pure resets can produce a different outcome. From maximally mixed sites, reset all qubits to a pure state, create Bell links on neighboring site halves in alternating layers, then perform on-site Bell measurements of both halves at each interior site. Retain every record. Conditioned on the record the endpoint qubits are maximally entangled, giving $`I(A:C\mid B)=2\log 2`$ at any separation. The intermediate reset lacks a positive identity-image floor.

For the relationship to clean Gibbs-state bounds, weak stabilizer-mixing dynamics and inherited conditional contraction, see the [literature comparison](../references/comparison.md#correlated-thermal-inputs-under-local-noise). The [finite verifier](../verification/README.md#commuting-gibbs-and-hidden-memory-checks) checks numerical instances of the construction and the equality of emitted marginals.
