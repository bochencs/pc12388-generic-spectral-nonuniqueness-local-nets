# Continuous duals for gauge invariant square plaquette Hamiltonians

## 1. Statements and conventions

Use the definition of equivalence in PC-12388. Sites are vertices. A regional algebra acts on links with **both** endpoints in the region, commutes with the gauge transformations, and is then restricted to the gauge invariant Hilbert space. This convention is important for the independence axiom.

We give two families of pure \(\mathbb Z_2\) gauge nets. In both families an open dense set, the complement of a proper real algebraic subset of the local Hamiltonian space, has exactly continuum many inequivalent duals **with the same net**. This applies to every size in the indicated ranges.

1. Use an open strip of square lattice plaquettes. Take all four unit squares incident to each \((i,i)\) for \(1\le i\le L\), retaining each square once, \(L\ge1\). Use all their vertices and sides. Take every square as an interaction. Impose Gauss law at the interior vertices, with gauge transformations fixed to the identity at the boundary. This is a bounded degree family with local gauge links. The interaction algebras generate the full physical matrix algebra.
2. Use all unit square plaquettes of a rectangular grid of at least three by three vertices. Use a gauge link between **every pair** of vertices and impose Gauss law everywhere. This gauge graph has long links. Only the four-vertex plaquettes are used for the Hamiltonian. A related four-uniform interaction family in §5 also generates the full physical matrix algebra.

In both families different vertices have different sets of incident interactions. Thus identifying sites with identical maximal-region membership leaves the example unchanged. The mechanism here uses two links seen together by one interaction. It concerns the net on vertex regions and depends on which observables are assigned to a smaller region.

## 2. Gauge constraints and independence on disjoint regions

Let \(D\) be the link graph with edge set \(E\), vertex set \(S\), and \(I\) the set of constrained vertices. Use a qubit on every link. Put \(X_e,Z_e\) for its Pauli matrices and
\[
 G_v=\prod_{e\ni v}X_e,\qquad K=\{\psi:G_v\psi=\psi\text{ for all }v\in I\}.
\]
For \(U\subseteq S\) the regional algebra \(\mathcal A(U)\) is the restriction to \(K\) of the commutant of the \(G_v\) among operators supported in \(E[U]\). It is unital and isotone. Its span has a basis of distinct restricted Pauli classes. In fact only Pauli words commuting with each \(G_v\) survive averaging over the gauge group. For such words, the normalized trace on \(K\) vanishes unless the word is, up to phase, a product of \(G_v\)'s. This follows by inserting the orthogonal projection, the average over the group. Thus distinct classes modulo that group and phases are mutually orthogonal. In particular \(\mathcal A(S)=\mathcal L(K)\), also seen by extending an arbitrary physical operator by zero on \(K^\perp\).

Suppose every group element supported in \(E[U]\cup E[V]\), \(U\cap V=\varnothing\), factors into group elements supported in the two individual sets. Multiplying the two regional Pauli bases gives distinct classes by this hypothesis. The product map from the tensor product is therefore injective. The two algebras commute before restriction, and injectivity gives trivial intersection.

For the open strip the interior vertices are precisely \((i,i)\). To check this, the lower left corners of the squares are exactly
\[
 (j,j)\quad(0\le j\le L),\qquad (j,j-1),(j-1,j)\quad(1\le j\le L).
\]
All four neighboring squares occur precisely at the stated interior vertices. These vertices are pairwise nonadjacent. The supports of their stars are disjoint. If a product of stars is supported in the indicated union, each star is supported entirely in one part, determined by its center. This proves the hypothesis.

For the complete graph a product of stars is a cut. For nonempty disjoint \(U,V\), every cross link between \(U\) and \(V\) lies outside \(E[U]\cup E[V]\). A cut supported in the union must assign the same side to all their vertices. Vertices outside also have links to this set, so the cut is empty. This proves the hypothesis again.

## 3. A criterion for continuous duals

Let \(P_W\) be the Hilbert–Schmidt projection to \(\mathcal A(W)\) with normalized trace on \(K\). The multiset of values
\[
             \|P_W H\|_2^2,\qquad W\subseteq S
\]
is invariant under presentation equivalence. Antiunitaries preserve these norms as well. Let \(B\) be a physical Hermitian involution for which conjugation by \(U_t=\exp(itB)\) preserves the local space. Suppose for some fixed \(W\) and local \(H_0\),
\[
      \|P_W H_0\|_2^2\ne \|P_W U_{\pi/4}H_0U_{\pi/4}^*\|_2^2 .
\]
The difference for a variable \(H\) is a nonzero real quadratic polynomial. Off its zero set the continuous function \(\|P_W U_tHU_t^*\|_2^2\) ranges over a nondegenerate interval. Each equivalence class contributes only finitely many values. Thus this isospectral family has continuum many inequivalent presentations. Removing the class of the initial presentation has no effect on this cardinality. There are at most continuum many presentations even if one varies the net, by finite dimensionality.

## 4. The two applications

In the open strip let \(e,f\) be the two sides at the corner \((0,0)\) of the first square. Both have boundary endpoints. They occur together in the first square and occur in no other square. Put
\[
                B=X_e X_f,\qquad H_0=Z_e,\qquad W=\text{endpoints of }e .
\]
Both words commute with every star. The unitary belongs to the first interaction algebra and commutes with every other one. It conjugates \(H_0\) at \(t=\pi/4\) to \(iBH_0\). The latter has zero projection to \(\mathcal A(W)\), because no Gauss generator touches \(f\). Section 3 applies.

In the complete graph take the diagonals \(e=ac,\ f=bd\) of one unit square \(abcd\) in cyclic order. Again both occur only in that interaction. Put
\[
               B=X_e X_f,\qquad H_0=Z_{ab}Z_{bc}Z_{ca},
                  \qquad W=\{a,b,c\}.
\]
The triangle commutes with every star. Its conjugate \(iBH_0\) has zero projection to \(\mathcal A(W)\). Otherwise a cut could remove \(X_f\) without introducing any other support outside \(E[W]\). All three links from \(d\) to \(a,c\) and to any fifth vertex would have to be absent from the cut, and that fifth vertex has a link to \(b\) also absent. This excludes \(bd\) from the cut. The criterion applies again.

The site membership assertion for the rectangular grid follows by taking the Cartesian products of incident unit intervals along each axis. For the strip, the diagonal vertices inside belong to four squares, and its two diagonal ends to one each. Each vertex at distance one from the diagonal in coordinate difference belongs to a unique diagonal square and one or two off-diagonal squares. The two such vertices of that diagonal square belong to opposite sides of the diagonal, distinguished by their off-diagonal squares. Vertices at coordinate difference two are each incident to just their respective off-diagonal square. These lists distinguish every vertex.

For the strip the \(4L\) interior star links are disjoint, while the other \(4L+4\) links have both endpoints on the boundary. Indeed the \(3L+1\) squares share \(4L\) pairs of sides. The physical dimension is \(2^{7L+4}\). Each square contributes at most \(4^4\) real parameters to a Hermitian Hamiltonian. Thus \((3L+1)4^4<2^{7L+4}\), starting at \(L=1\). For \(N\ge9\) vertices of the complete graph, the independent star rank is \(N-1\) and
\[
         N4^6<2^{(N-1)(N-2)/2}=\dim K .
\]
There are fewer than \(N\) squares. Both examples satisfy the required strict dimension inequality.

In the strip each boundary-to-boundary link contributes both Pauli generators to some square. For a constrained star all individual electric \(X_e\) and all neighboring products \(Z_eZ_{e'}\) in cyclic order appear in squares. These generate every invariant Pauli word on the star, since the \(Z\) exponents must sum to zero modulo two. The star supports and the remaining links are independent. This proves generation on \(K\). The construction also admits at least \(2L\) independent continuous parameters. Take the two outside sides at the unique outer corner of each off-diagonal square. The pairs are disjoint and the corresponding unitaries commute. Each measured side algebra commutes with all but its own unitary, so its projected norm depends only on the corresponding parameter. Apply the polynomial test simultaneously to the finitely many pairs.

## 5. Full generation with Gauss law at every vertex

On \(K_N\), \(N\ge9\), fix disjoint pairs \(ac,bd\). Use their four endpoints together as one interaction. Add every four-set containing neither complete pair. The same test with \(W=abc\) works since only the distinguished interaction contains either pair. All sites have distinct memberships, as one can choose a four-set through any one vertex and avoiding any prescribed second vertex and both forbidden pairs. The dimension bound is \(\binom N4 4^6<2^{(N-1)(N-2)/2}\), true at nine and preserved on increasing \(N\).

All electric \(X\)'s occur. Every triangle not containing a forbidden pair extends to an allowed four-set. For a triangle \(acx\) with \(x\) outside the distinguished four, its magnetic word is the product of those on \(acb,abx,bcx\). The other pair works the same way. Thus all triangle words are generated. They generate every even-incidence edge set by triangulating cycles in the complete graph. Together with the electric words this gives the full physical algebra.

These examples give a negative answer to generic uniqueness in the sense of the requested open-set alternative. They impose no claim on a different prescription for assigning links to sites. In particular imposing Gauss law on arbitrary graphs can violate the disjoint-product axiom. The factorization check in §2 is part of each example.

## 6. Every Hamiltonian under unrestricted comparisons

There is an additional statement for the open strip, the complete graph in §§1 and 5, and the [bounded-degree rectangle](KING.md). The number of duals against all admissible types is the continuum for **every** local Hamiltonian. Here the competitors have different regional algebras. The physical Hilbert space, global algebra, Hamiltonian and all interaction algebras are fixed.

In the complete graph and bounded-degree rectangle take three corners \(a,b,c\) in cyclic order in one square, or three vertices of the distinguished interaction in §5. Set
\[
   T=\{a,b,c\},\qquad Q_t=\cos t\,Z_{ab}Z_{bc}Z_{ca}+\sin t\,X_{ab}.
\]
The two words anticommute. Replace the algebra on \(T\) by the unital span of \(Q_t\) and those of all strict subsets of \(T\) by scalars. All others are unchanged. The replacements give isotone subnets inheriting disjoint independence, and affect no interaction. On \(W=\{a,b,d\}\) with \(d\) distinct from \(a,b,c\), the squared norm of the projection of \(Q_t\) is \(\sin^2 t\). Indeed the magnetic triangle cannot move into \(W\) modulo electric cuts. The operator \(Q_t\) spans the traceless line on \(T\) and has norm one. The multiset of squared projection norms between traceless spaces, over pairs of regions with a one-dimensional source, is invariant. It distinguishes continuum many equivalence classes.

In the strip let \(e,f\) be the two sides at the first corner as in §4. Use the union of their endpoints for \(T\) and set \(Q_t=\cos t\, Z_e+\sin t\,X_e X_f\). Take \(W\) to consist of the endpoints of \(e\) and one vertex outside \(T\). The same construction works, with squared projection norm \(\cos^2 t\) since no Gauss generator touches \(f\).
