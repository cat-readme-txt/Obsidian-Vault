# Proofs: level 5, including graph material from the uploaded PS07.
q('P','PS07 | Reversing walks and paths',r'''Let $f:P_k\to G$ be a walk from $v$ to $w$. Define $r(i)=f(k-i)$ for $0\le i\le k$. Prove that $r$ is a walk from $w$ to $v$. Prove also that $r$ is a path whenever $f$ is a path.''',
r'''For $0\le i<k$, the pair of original indices $k-i-1,k-i$ is consecutive in $P_k$. Since $f$ is a graph homomorphism,
$$\{r(i),r(i+1)\}=\{f(k-i),f(k-i-1)\}\in E(G).$$
Thus $r$ preserves every edge of $P_k$ and is a walk. Its endpoints are $r(0)=f(k)=w$ and $r(k)=f(0)=v$.

If $f$ is a path and $r(i)=r(j)$, injectivity of $f$ gives $k-i=k-j$, hence $i=j$. Thus $r$ is injective and therefore a graph monomorphism, which is the definition of a path. When $k=0$, the edge condition is vacuous and the same endpoint and injectivity arguments remain valid.''')
q('P','PS07 | Composing graph maps',r'''Prove that the composite of graph homomorphisms $f:G\to H$ and $h:H\to K$ is a graph homomorphism. Deduce that applying $h$ to a walk in $H$ gives a walk in $K$, and that applying an injective $h$ to a path gives a path.''',
r'''The composite vertex function has type $V(G)\to V(K)$. If $\{u,v\}\in E(G)$, preservation by $f$ gives $\{f(u),f(v)\}\in E(H)$. Preservation by $h$ then gives
$$\{h(f(u)),h(f(v))\}\in E(K).$$
This is precisely the homomorphism condition for $h\circ f$.

A walk $w:P_k\to H$ is a homomorphism, so the first result applied to $h\circ w$ makes it a walk in $K$. If $w$ is a path and $h$ is injective, equality $h(w(i))=h(w(j))$ first gives $w(i)=w(j)$ and then $i=j$. Thus $h\circ w$ is also injective, making it a path. Its endpoints are the $h$-images of the original endpoints.''')
q('P','PS07 | Adjacent vertices cannot collapse',r'''Let $f:G\to H$ be a homomorphism between simple loopless graphs. Prove adjacent vertices of $G$ have different images. Deduce that if every two distinct vertices of $G$ are adjacent, then $f$ is injective.''',
r'''Let $u,v$ be adjacent in $G$. The homomorphism condition gives $\{f(u),f(v)\}\in E(H)$. Every edge of $H$ is a two-element set. If $f(u)=f(v)$, its image set would be a singleton, contradicting that requirement. Hence adjacent vertices have different images.

Now suppose every two distinct vertices of $G$ are adjacent. Given $u\ne v$, the first conclusion gives $f(u)\ne f(v)$. This is the distinct-input formulation of injectivity. It also shows why a homomorphism from a complete graph into a smaller complete graph is impossible.''')
q('P','PS07 | Cycle parity',r'''For $n\ge3$, prove that a homomorphism $C_n\to K_2$ exists if and only if $n$ is even. Here $K_2$ has vertices $0,1$ and the single edge $\{0,1\}$.''',
r'''Suppose $f:C_n\to K_2$ is a homomorphism. The images of adjacent vertices must differ, so once $f(0)$ is fixed, induction along the edges $\{i,i+1\}$ forces $f(i)=f(0)$ at even $i$ and the other target vertex at odd $i$. If $n$ were odd, then $n-1$ would be even, giving $f(n-1)=f(0)$. The closing edge $\{n-1,0\}$ would collapse to a singleton, contradicting the homomorphism condition. Hence $n$ is even.

Conversely, if $n$ is even, define $f(i)=0$ for even $i$ and $f(i)=1$ for odd $i$. Every edge $\{i,i+1\}$ has one even and one odd endpoint. The closing edge also does, because $n-1$ is odd and $0$ is even. Every edge therefore maps to $\{0,1\}$, so this is a homomorphism.''')
q('P','PS07 | Strong induction: every walk contains a path',r'''Prove that for every graph $G$ and vertices $v,w\in V(G)$, existence of a walk from $v$ to $w$ implies existence of a path from $v$ to $w$. Use strong induction on the walk length. If you delete a repeated segment, define the new vertex map and justify its edge condition and endpoints.''',
r'''We prove by strong induction on $k$ that every length-$k$ walk, in every graph and with any endpoints, can be replaced by a path with the same endpoints.

**Base $k=0$.** The vertex set of $P_0$ is a singleton. Every function on a singleton is injective, so every length-zero walk is already a path.

**Step.** Let $k>0$ and assume the statement for every length less than $k$. Let $f:P_k\to G$ be a walk from $v$ to $w$. If $f$ is injective, it is a path. Otherwise choose indices $0\le i<j\le k$ with $f(i)=f(j)$. Put
$$\ell=k-(j-i)=k-j+i.$$
Since $j>i$ and $j\le k$, we have $0\le i\le\ell<k$. Define
$$q:\{0,\ldots,\ell\}\to\{0,\ldots,k\},\qquad
q(t)=\begin{cases}t&t\le i,\\t+j-i&t>i,\end{cases}$$
and set $p(t)=f(q(t))$. The bounds on $\ell$ show $q$ takes values in the old index set.

We check that $p$ is a walk. For an edge $\{t,t+1\}$ of $P_\ell$, there are three cases. If $t<i$, its images are $f(t),f(t+1)$, an old walk edge. If $t=i<\ell$, its images are $f(i),f(j+1)$; these form an edge because $f(i)=f(j)$ and $\{f(j),f(j+1)\}$ is an old walk edge. If $t>i$, the old indices $q(t)$ and $q(t+1)$ are consecutive, so their images again form an edge. These cases exhaust all $t<\ell$.

For endpoints, $p(0)=f(0)=v$. If $\ell>i$, then $q(\ell)=k$, so $p(\ell)=f(k)=w$. If $\ell=i$, then $j=k$, and $p(\ell)=f(i)=f(j)=f(k)=w$. Thus $p$ is a length-$\ell$ walk with the desired endpoints, including when the deleted segment reaches the old endpoint.

Since $\ell<k$, the strong induction hypothesis supplies a path from $v$ to $w$. This completes the step and proves the statement for all walk lengths. Notice that $q$ itself need not be a graph homomorphism; the edge check is for $p=f\circ q$.''')
q('P','PS07 + LN11 | A path-length bound',r'''Let $G$ have $n\ge1$ vertices. Prove that if a walk from $v$ to $w$ exists, then a path from $v$ to $w$ of length at most $n-1$ exists. Also prove a walk of minimum possible length between these endpoints is already a path. You may use P53 and its repeated-segment deletion construction.''',
r'''By P53, a path $p:P_\ell\hookrightarrow G$ exists. It is an injective map from $\ell+1$ vertices into the $n$ vertices of $G$. The finite pigeonhole principle gives $\ell+1\le n$, so $\ell\le n-1$.

Now take a walk of minimum length between $v$ and $w$; such a minimum exists because the set of available lengths is a nonempty subset of $\mathbb N$. If its vertex map repeated a value at indices $i<j$, the deletion construction verified in P53 would remove $j-i>0$ edges and give a strictly shorter walk with the same endpoints. This contradicts minimality. The minimum-length walk is therefore injective, hence a path. When $v=w$, a length-zero walk exists and the corresponding singleton path satisfies the same bound.''')
q('P','PS07 + LN11 | Edge injection induced by a monomorphism',r'''Suppose $h:G\hookrightarrow H$ is an injective graph homomorphism. Prove that $\psi:E(G)\to E(H)$ defined by $\psi(\{u,v\})=\{h(u),h(v)\}$ is well defined and injective. Deduce bounds on the numbers of vertices and edges.''',
r'''Because $h$ is a homomorphism, the image of every edge of $G$ is an edge of $H$. Changing the order used to name $u,v$ does not change the unordered image set, so $\psi$ is well defined.

Suppose $\psi(e)=\psi(e')$ for $e,e'\in E(G)$. Let $u\in e$. Then $h(u)\in\psi(e')$, so some $u'\in e'$ satisfies $h(u)=h(u')$. Injectivity of $h$ gives $u=u'$, proving $e\subseteq e'$. Interchanging $e,e'$ gives the reverse inclusion, hence $e=e'$ by Extensionality. Thus $\psi$ is injective.

The vertex injection $h$ and edge injection $\psi$, together with the finite pigeonhole principle, imply
$$\#V(G)\le\#V(H),\qquad\#E(G)\le\#E(H).$$
Both graphs are finite under the handout definition, so these are inequalities of natural numbers.''')
q('P','PS07 + LN11 | Counting all labeled graphs',r'''Fix a vertex set $V$ with $\#V=n$. Prove that the maximum number of edges of a simple graph on $V$ is $\binom n2$, and that the number of distinct such graphs is $2^{\binom n2}$. Graphs are counted on the fixed vertex set, rather than up to relabeling.''',
r'''Let $\mathcal E=\{S\subseteq V\mid\#S=2\}$. By the definition of binomial coefficients, $\#\mathcal E=\binom n2$. The graph definition requires its edge set to be a subset of $\mathcal E$, so no graph can have more than $\binom n2$ edges. The bound is achieved by the graph with edge set $\mathcal E$, which includes every possible edge.

For the count, assigning a graph on this fixed vertex set is exactly the same as choosing its edge subset $E\subseteq\mathcal E$. Every such choice gives a valid simple graph, and different choices give different graphs. Thus the collection of graphs is in bijection with $\mathcal P(\mathcal E)$ and has $2^{\#\mathcal E}=2^{\binom n2}$ members. This also covers $n=0,1$, when there is one graph and it has no edges.''')
q('P','PS07 + LN11 | Repeated degrees',r'''For a vertex $v$ in a simple graph $G$, define $\deg(v)$ to be the number of vertices adjacent to $v$. Prove that a graph with $n\ge2$ vertices has two distinct vertices of the same degree.''',
r'''Every degree is an integer between $0$ and $n-1$, because there are no loops. A degree-$0$ vertex and a degree-$(n-1)$ vertex cannot coexist: the latter would have to be adjacent to every other vertex, including the isolated one, a contradiction.

If there is no degree-$(n-1)$ vertex, all $n$ degrees lie in the $n-1$ possible values $0,1,\ldots,n-2$. If there is such a vertex, then no degree is $0$, and all degrees lie in the $n-1$ values $1,2,\ldots,n-1$. In either case the degree function maps $n$ vertices into only $n-1$ possible values. The pigeonhole principle gives distinct vertices with the same degree.''')
q('P','LN08 + LN10 | Stretch: a diagonal argument',r'''Using only power sets, Separation, and the definitions of injection and surjection, prove $|A|<|\mathcal P(A)|$ for every set $A$. This is an advanced synthesis problem, rather than a theorem stated in the uploaded notes. Do not cite Cantor's theorem.''',
r'''Define $i:A\to\mathcal P(A)$ by $i(a)=\{a\}$. Since $a\in A$, the singleton is a subset of $A$, so the map is well typed. If $\{a\}=\{a'\}$, singleton membership gives $a=a'$. Thus $i$ is injective and $|A|\le|\mathcal P(A)|$.

Suppose, towards a contradiction, that a surjection $s:A\to\mathcal P(A)$ exists. Separation constructs
$$D=\{a\in A\mid a\notin s(a)\}.$$
As $D\subseteq A$, we have $D\in\mathcal P(A)$. Surjectivity supplies $d\in A$ with $s(d)=D$. By the defining condition of $D$,
$$d\in D\quad\Leftrightarrow\quad d\notin s(d)\quad\Leftrightarrow\quad d\notin D,$$
which is impossible in classical logic. Therefore no such surjection exists, and in particular no bijection exists. Together with the injection, this is exactly $|A|<|\mathcal P(A)|$. The bounded definition of $D$ is legitimate; no unrestricted comprehension is used.''')
q('P','LN10 | Stretch: an infinite product',r'''Prove $|\mathbb N\times\mathbb N|=|\mathbb N|$ by giving injections both ways and applying Cantor-Schroder-Bernstein. You may use ordinary integer arithmetic, parity, and exponent laws. A useful candidate is $(a,b)\mapsto2^a(2b+1)$.''',
r'''The map $j:\mathbb N\to\mathbb N\times\mathbb N$ given by $j(n)=(n,0)$ is injective by the characteristic property of ordered pairs.

In the other direction define $e:\mathbb N\times\mathbb N\to\mathbb N$ by $e(a,b)=2^a(2b+1)$. Its values are positive natural numbers, hence in the declared codomain. Suppose
$$2^a(2b+1)=2^{a'}(2b'+1).$$
If $a<a'$, cancel the nonzero factor $2^a$ and use the exponent laws to obtain $2b+1=2^{a'-a}(2b'+1)$. The left side is odd, while the right side is even because $a'-a\ge1$, a contradiction. If $a'<a$, interchange the two pairs and apply the same argument to get a contradiction. Thus $a=a'$. Cancel $2^a$, then cancel the added $1$ and the nonzero factor $2$ to get $b=b'$. Therefore $e$ is injective.

There are injections in both directions, so Cantor-Schroder-Bernstein yields $|\mathbb N\times\mathbb N|=|\mathbb N|$. It is not necessary that the particular map $e$ be onto all of $\mathbb N$.''')
q('P','LN10 | Stretch: splitting an idempotent',r'''Let $p:X\to X$ satisfy $p\circ p=p$, and put $R=\operatorname{ran}(p)$. Prove that $p$ factors as $X\xrightarrow{r}R\xrightarrow{i}X$ with $r\circ i=\operatorname{id}_R$ and $i\circ r=p$, where $i$ is inclusion. Deduce that if $p$ is injective or surjective, then $p=\operatorname{id}_X$.''',
r'''Define $r:X\to R$ by $r(x)=p(x)$ and $i:R\to X$ by $i(y)=y$. Both are well defined: every $p(x)$ is in its range, and $R\subseteq X$.

If $y\in R$, choose $x\in X$ with $p(x)=y$. Idempotence gives
$$p(y)=p(p(x))=p(x)=y.$$
Therefore $(r\circ i)(y)=p(y)=y$ for every $y\in R$. Both functions have domain and codomain $R$, so $r\circ i=\operatorname{id}_R$. Also $(i\circ r)(x)=i(p(x))=p(x)$ for every $x\in X$; both sides have type $X\to X$, so $i\circ r=p$.

If $p$ is injective, the equality $p(p(x))=p(x)$ compares the outputs at inputs $p(x)$ and $x$, so injectivity gives $p(x)=x$ for all $x$. If $p$ is surjective, every $y\in X$ lies in $R$ and the earlier fixed-point calculation gives $p(y)=y$ for all $y$. In either case $p$ agrees everywhere with $\operatorname{id}_X$ and has the same domain and codomain, hence equals it. Empty $X$ causes no exception.''')
