1. For each $n\in\mathbb N$, define $A_n=\mathbb N\setminus\{n\}$. Then $\mathbb N\setminus A_n=\{n\}$, which is finite. Hence $A_n$ is cofinite by the definition of cofinite.

   If $m\ne n$, then $m\in A_n$ and $m\notin A_m$ by the definition of set difference. Thus $A_n\ne A_m$ by set extensionality. Suppose, towards a contradiction, that there are only finitely many cofinite subsets of $\mathbb N$, say exactly $r$. However, $A_0,\ldots,A_r$ are $r+1$ distinct cofinite subsets, contradicting the pigeonhole principle. Therefore, there are infinitely many cofinite subsets of $\mathbb N$.

2. Let
   $$
   \begin{aligned}
   B_1&=\{2,6,60\}, & B_2&=\{8,10,50\},\\
   B_3&=\{3,32,33\}, & B_4&=\{19,24,25\}.
   \end{aligned}
   $$
   These pairwise disjoint triples partition $\mathcal S$, and each sums to $68$.

   Since $X\subseteq\mathcal S$ and $|X|\ge9$, the generalized pigeonhole principle gives some $i\in\{1,2,3,4\}$ such that
   $$
   |X\cap B_i|\ge\left\lceil\frac{|X|}{4}\right\rceil
   \ge\left\lceil\frac94\right\rceil=3.
   $$
   Since $B_i$ has exactly three elements, $B_i\subseteq X$. Its three distinct elements therefore satisfy the required sum. $\square$

3. We know that a walk is a path when its vertex map is injective, by the definitions of path and graph monomorphism. We will proceed with strong induction on the walk length $k$.

   For $k=0$, the domain is $V(P_0)=\{0\}$ by the definition of $P_0$. Every function on a singleton is injective, so every length-$0$ walk is a path.

   Let $k>0$ and assume the claim for all shorter walks. Let $f:P_k\to G$ be a walk from $v$ to $w$; thus $f(0)=v$ and $f(k)=w$ by the definition of walk. If $f$ is injective, it is a path. Otherwise, the definition of injectivity gives $0\le i<j\le k$ with $f(i)=f(j)$. Set $\ell=k-j+i$. Since $j\le k$ and $j>i$, we have $0\le i\le\ell<k$.
   
   Define $q:V(P_\ell)\to V(G)$ by
   $$
   q(t)=
   \begin{cases}
   f(t), & 0\le t\le i,\\
   f(t+j-i), & i<t\le\ell.
   \end{cases}
   $$
   All input indices lie in $\{0,\ldots,k\}$, so $q$ is well-defined.

   By the definition of a path graph, every edge of $P_\ell$ joins consecutive indices. Except at $i$, consecutive inputs of $q$ correspond to consecutive inputs of $f$, so their images are adjacent because $f$ is a graph homomorphism. If $i<\ell$, then $j<k$ and
   $$
   \{q(i),q(i+1)\}
   =\{f(i),f(j+1)\}
   =\{f(j),f(j+1)\}\in E(G).
   $$
   The second equality uses $f(i)=f(j)$; membership follows from $f$ preserving the edge $\{j,j+1\}$. Thus $q$ is a graph homomorphism by definition. Moreover, $q(0)=f(0)=v$. If $j<k$, then $q(\ell)=f(k)=w$; if $j=k$, then $\ell=i$ and $q(\ell)=f(i)=f(j)=w$. Hence $q$ is a walk from $v$ to $w$ of length $\ell<k$, by the definition of walk.

   The induction hypothesis therefore supplies a path from $v$ to $w$, completing the strong induction. $\square$
