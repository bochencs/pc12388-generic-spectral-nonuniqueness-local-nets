# Fermionic inputs against general admissible nets

## 1. Quantifiers

For every one-mode-per-site fermion system on \(N\ge3\) sites in the full Fock representation, every local Hamiltonian has exactly continuum many inequivalent presentations under the unrestricted comparison of PC-12388. This includes connected square lattice bond and plaquette Hamiltonians. The construction preserves the entire net on regions of size at most \(N-2\). In the dimension regime of the question each interaction has size at most \(N-2\), so its algebra is preserved too. The construction enlarges the global observable algebra.

Section 3 keeps the global even algebra. Its first version applies if two sites occur in no common interaction and are not designated singleton interactions. It keeps all interaction algebras unchanged. Its second version gives a general sufficient condition for continuum many duals for generic inputs, applicable even with complete pair interactions. For graphs with a cut vertex, §4 keeps the global algebra and *every connected regional algebra* unchanged, including all singletons.

All these competing nets satisfy the stated net axioms. They are allowed by the clause on other admissible types. They need not be canonical parity-even fermion nets. The result within a fixed gauge theory is given separately in [GAUGE](GAUGE.md).

Use Majoranas \(c_{j1},c_{j2}\) at each vertex \(j\), pairwise anticommuting self-adjoint involutions. Put \(Z_j=i c_{j1}c_{j2}\) and \(P=\prod_j Z_j\). Write \(\mathcal F(U)\) for the full CAR algebra on \(U\), and \(\mathcal A(U)\) for its even part. The Majorana words give a Hilbert–Schmidt orthonormal basis with normalized trace. Indeed each nonidentity word anticommutes with some Majorana and all pairwise products are words up to phases. The even algebras form an admissible net since even words on disjoint supports commute and their products are distinct. Also \(\mathcal F(U)\) and \(\mathcal A(V)\) commute and multiply injectively for disjoint \(U,V\). A region of size \(r\ge1\) has even Hermitian space of dimension \(2^{2r-1}\). Hence \(2^{2r-1}<2^N\) requires \(r\le\lfloor N/2\rfloor\le N-2\).

## 2. A continuum for every Hamiltonian

Keep all regions of size at most \(N-2\) unchanged. On \(U_i=S\setminus\{i\}\) and on \(S\) set
\[
  \mathcal B(U_i)=e^{it_iP}\mathcal F(U_i)e^{-it_iP},
    \qquad \mathcal B(S)=\mathcal L(K).
\]
Every even operator is fixed by the conjugation. Thus these algebras contain all required smaller regions and all original local terms. Any nonempty region disjoint from \(U_i\) is the singleton \(i\), whose algebra is fixed under the same conjugation. Commutation and tensor injectivity therefore follow from the corresponding facts for \(\mathcal F(U_i)\) and \(\mathcal A(\{i\})\).

Here is an invariant of the nets alone. For \(k\ne i\), take the subspace \(D_{ik}\) of \(\mathcal B(U_i)\) which anticommutes with the traceless line of \(\mathcal B(\{k\})\) and commutes with all **original even** pair algebras away from \(k\). These pair algebras are determined intrinsically even at \(N=3\). Indeed \(P\) is the product of the normalized singleton generators up to sign. The even part of every pair algebra is exactly the original even pair algebra. For a singleton away from \(k\) we can equally add its algebra to the commutation conditions.

Before the conjugation the commutation conditions force a Majorana word to use either all Majoranas away from \(k\) or none. For every pair of such Majoranas its incidence bits must agree, by commuting with their bilinear. This works word by word by orthogonality. The first possibility is excluded by the missing site \(i\). Anticommutation with \(Z_k\) leaves exactly the two single Majoranas at \(k\). Consequently
\[
   D_{ik}=\operatorname{span}_{\mathbb C}
       \{\cos(2t_i)c_{k\alpha}+i\sin(2t_i)Pc_{k\alpha}
                      :\alpha=1,2\}.
\]
The four underlying words are orthonormal up to phases. For distinct \(i,j,k\) the trace of the product of the orthogonal projections onto \(D_{ik},D_{jk}\) is \(2\cos^2(2t_i-2t_j)\). The multiset over triples is invariant under the permitted permutations and both kinds of isometry. Fix every angle but one at zero and vary the remaining angle from zero to \(\pi/4\). This gives continuum many inequivalent nets even without using a Hamiltonian. The same \(H\) on the same space works in all of them. There can be no more presentations by finite dimensionality.

## 3. Keeping the global even algebra

Suppose two vertices \(i,j\) occur in no common interaction, and neither singleton is a designated interaction. On the two singletons take scalars. On \(\{i,j\}\) use the unital span of the involution
\[
          Q_t=\cos t\, Z_i+\sin t\, i c_{i1}c_{j1}.
\]
Leave all other regions unchanged. This gives subalgebras of the original algebras, preserves isotony, and inherits disjoint independence. The Hilbert–Schmidt projection between the traceless part of the changed pair algebra and the traceless part of the unchanged algebra on \(\{i,k\}\) for a third site \(k\) has squared norm \(\cos^2 t\). The multiset over pairs of regions of this numerical invariant distinguishes continuum many nets, independently of \(H\). In particular both original and competing nets have the same global even algebra and the same interaction algebras for square lattice bonds or plaquettes whenever such a pair is available.

A second construction works for any admissible net, including a gauge net, satisfying the following hypothesis. Let \(e,f\) be distinct maximal interactions, and let \(Z\) be a Hermitian operator in \(\mathcal A(e)\cap\mathcal A(f)\) noncentral in \(\mathcal A(e)\). Keep all regions except \(e\) and its subsets unchanged. Use scalars on strict subsets of \(e\). Denote \(D=P_{\mathcal A(e)}H\). We use the additional condition that \(D\) can serve as \(H_e\). Equivalently \(H-D\) is a sum from other maximal interactions. This holds for the fermionic net by the Majorana word basis, and for the gauge nets of [GAUGE](GAUGE.md) by the restricted Pauli basis. The projection of any word class is the same class or zero.

Set \(\mathcal B_t(e)\) equal to the commutant of \(D+tZ\) **inside** \(\mathcal A(e)\). The resulting subnets are isotone and inherit disjoint independence. Use \(D+tZ\) and compensate by subtracting \(tZ\) at \(f\). Hence the original Hamiltonian is local for every \(t\). For generic \(H\) the commutator \([D,Z]\) is nonzero and the linear map \([D,\cdot]\) on \(\mathcal A(e)\) has maximal attainable rank among Hermitian \(D\) in that algebra. Indeed \(D\) ranges over the whole Hermitian part, and both conditions exclude only proper algebraic sets. Near zero the kernel projection varies continuously by the constant rank condition. The squared Hilbert–Schmidt norm of \(H\) projected to \(\mathcal B_t(e)\) is the squared norm of \(D\) projected there. It equals \(\|D\|_2^2\) at zero and is strictly smaller for \(t\ne0\), by the commutator. The multiset argument of [GAUGE](GAUGE.md) §3 proves the claim.

For parity-even fermions any two overlapping distinct maximal interactions meet the hypothesis. Take \(Z=Z_i\) at a common site and a bilinear joining that site to another site of \(e\). In particular this argument does not require a pair missed by the cover.

## 4. All connected regions unchanged

Form the ordinary graph joining sites in a common interaction. Suppose this graph is connected and deleting \(k\) disconnects it. Take \(T=S\setminus\{k\}\) and one connected component \(C\) of the induced graph on \(T\). Define
\[
          R=Z_k\prod_{v\in C} Z_v,\qquad
          \mathcal B_t(T)=e^{itR}\mathcal A(T)e^{-itR}.
\]
On every other region \(U\) take the algebra generated by the original even algebras of the connected components of the induced graph on \(U\). On connected regions this agrees exactly with the original net, so the global and all interaction algebras stay fixed.

For a proper subset of \(T\) each connected component lies inside or outside \(C\), hence its even algebra commutes with \(R\). This gives isotony at \(T\), and elsewhere it follows from containment of connected components and the evenness of \(R\). The only disjoint partner of \(T\) other than the empty set is \(\{k\}\), fixed under the same conjugation. All remaining disjoint pairs inherit the axioms from the original net.

Choose neighbors \(i\in C\) and \(j\in T\setminus C\) of \(k\). Consider the local Hamiltonian
\[
            H_0=i c_{i1}c_{k1}+i c_{k2}c_{j1}.
\]
The two Hermitian involutions commute. Its square is twice the identity plus twice their product \(M\). Up to phase \(M\) consists of \(Z_k c_{i1}c_{j1}\). It is orthogonal to \(\mathcal A(T)\), anticommutes with \(R\), and \(RM\) belongs to \(\mathcal A(T)\). Thus at zero and \(\pi/4\) the squared norms of the projections of \(H_0^2\) onto \(\mathcal B_t(T)\) differ. For variable local \(H\) the difference for \(H^2\) is a nonzero real polynomial. The same multiset argument gives continuum many inequivalent presentations of each generic \(H\), preserving every connected region.

## 5. Relation to the earlier example

The public record of #6607 gives a generic continuum inside the parity-even type for a two-leg plaquette ladder with repeated memberships. Its review distinguishes that result from generic nearest-neighbor uniqueness within a fixed type and from the path observation in footnote 14 of Cotler, Penington and Ranard. Sections 2–4 address the unrestricted admissible-net comparison specified in PC-12388. In particular none of these sections proves a same-type continuum for a fixed parity-even nearest-neighbor square lattice. The gauge constructions in [GAUGE](GAUGE.md) keep the net fixed.
