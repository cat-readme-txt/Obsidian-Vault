# Proofs: level 1.
q('P','LN08 | Uniqueness and extensionality',r'''Prove that if $E$ and $F$ are empty sets, then $E=F$. Use Extensionality and the definition of emptiness.''',
r'''Let $E,F$ be empty. For an arbitrary set $x$, both statements $x\in E$ and $x\in F$ are false by the definition of emptiness. Therefore $x\in E\Leftrightarrow x\in F$. Since $x$ was arbitrary, $\forall x(x\in E\Leftrightarrow x\in F)$. The Axiom of Extensionality now gives $E=F$.''')
q('P','LN08 | The subset partial order',r'''Using the definition of $\subseteq$ and Extensionality, prove reflexivity, antisymmetry, and transitivity of the subset relation.''',
r'''**Reflexivity.** Let $A$ be arbitrary. For every $x$, the implication $x\in A\Rightarrow x\in A$ holds. Hence $A\subseteq A$ by the subset definition.

**Antisymmetry.** Suppose $A\subseteq B$ and $B\subseteq A$. For every $x$, the first inclusion gives $x\in A\Rightarrow x\in B$, and the second gives the reverse implication. Thus the sets have the same elements, so $A=B$ by Extensionality.

**Transitivity.** Suppose $A\subseteq B$ and $B\subseteq C$. Let $x\in A$. The first inclusion gives $x\in B$ and the second gives $x\in C$. Since $x$ was arbitrary, $A\subseteq C$. These are precisely the three required properties.''')
q('P','LN08 | Distributivity',r'''Prove $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$ for arbitrary sets $A,B,C$.''',
r'''Let $x$ be arbitrary. By the definitions of intersection and union and by propositional distributivity,
$$\begin{aligned}
x\in A\cap(B\cup C)
&\Leftrightarrow x\in A\land(x\in B\lor x\in C)\\
&\Leftrightarrow(x\in A\land x\in B)\lor(x\in A\land x\in C)\\
&\Leftrightarrow x\in(A\cap B)\cup(A\cap C).
\end{aligned}$$
The two sets have exactly the same elements, so they are equal by Extensionality.''')
q('P','LN08 | Difference and inclusion',r'''Prove $A\setminus B=\varnothing$ if and only if $A\subseteq B$.''',
r'''Suppose $A\setminus B=\varnothing$. Let $x\in A$. If $x\notin B$, the difference definition would give $x\in A\setminus B=\varnothing$, a contradiction. Thus $x\in B$, and $A\subseteq B$.

Conversely, suppose $A\subseteq B$. Any $x\in A\setminus B$ would satisfy both $x\in A$ and $x\notin B$. The inclusion gives $x\in B$, a contradiction. Hence $A\setminus B$ has no elements and equals $\varnothing$ by uniqueness of the empty set. Both implications establish the equivalence.''')
q('P','LN08 | Symmetric difference',r'''Prove $A\triangle B=\varnothing$ if and only if $A=B$. You may use $A\triangle B=(A\setminus B)\cup(B\setminus A)$.''',
r'''Suppose $A\triangle B=\varnothing$. If $x\in A$ but $x\notin B$, then $x\in A\setminus B\subseteq A\triangle B$, a contradiction. Therefore $A\subseteq B$. Interchanging $A$ and $B$ gives $B\subseteq A$. Antisymmetry of inclusion, equivalently Extensionality, yields $A=B$.

Conversely, if $A=B$, neither $A\setminus B$ nor $B\setminus A$ has an element. Their union is empty, and the allowed identity gives $A\triangle B=\varnothing$.''')
q('P','LN08 | Power sets and intersections',r'''Prove $\mathcal P(A\cap B)=\mathcal P(A)\cap\mathcal P(B)$.''',
r'''For an arbitrary set $S$, expand the definitions:
$$\begin{aligned}
S\in\mathcal P(A\cap B)
&\Leftrightarrow S\subseteq A\cap B\\
&\Leftrightarrow(\forall x\in S)(x\in A\land x\in B)\\
&\Leftrightarrow S\subseteq A\land S\subseteq B\\
&\Leftrightarrow S\in\mathcal P(A)\cap\mathcal P(B).
\end{aligned}$$
The equivalence for every $S$ proves equality by Extensionality.''')
q('P','LN08 | Detecting inclusion with power sets',r'''Prove $A\subseteq B$ if and only if $\mathcal P(A)\subseteq\mathcal P(B)$.''',
r'''If $A\subseteq B$ and $S\in\mathcal P(A)$, then $S\subseteq A$. Transitivity gives $S\subseteq B$, so $S\in\mathcal P(B)$. This proves inclusion of power sets.

Conversely, suppose $\mathcal P(A)\subseteq\mathcal P(B)$. Reflexivity gives $A\subseteq A$, so $A\in\mathcal P(A)$. The assumed inclusion gives $A\in\mathcal P(B)$, which means $A\subseteq B$.''')
q('P','LN08 | Unions and intersections of power sets',r'''Prove $\bigcup\mathcal P(A)=A$ and $\bigcap\mathcal P(A)=\varnothing$ for every set $A$.''',
r'''If $x\in\bigcup\mathcal P(A)$, some $S\in\mathcal P(A)$ contains $x$. Since $S\subseteq A$, we have $x\in A$. Conversely, if $x\in A$, the set $A$ itself is a member of $\mathcal P(A)$ and contains $x$, so $x\in\bigcup\mathcal P(A)$. Extensionality gives the first equality.

For the second, $\varnothing\subseteq A$, so $\varnothing\in\mathcal P(A)$. An element of $\bigcap\mathcal P(A)$ would belong to every member of $\mathcal P(A)$, in particular to $\varnothing$, which is impossible. Thus the intersection is empty. This intersection is legitimate even for $A=\varnothing$, because $\mathcal P(A)$ is always a nonempty family.''')
q('P','LN10 | Cartesian product distributivity',r'''Prove $A\times(B\cup C)=(A\times B)\cup(A\times C)$ using the Cartesian-product definition and the characteristic property of ordered pairs.''',
r'''Let $p$ be any object. If $p\in A\times(B\cup C)$, the product definition supplies $a\in A$ and $b\in B\cup C$ with $p=(a,b)$. Either $b\in B$ or $b\in C$, so $p\in A\times B$ or $p\in A\times C$. Thus $p$ is in the right side.

Conversely, if $p$ belongs to the right side, it belongs to one of the two products. In either case it is an ordered pair $(a,b)$ with $a\in A$ and $b\in B\cup C$, so it belongs to the left side. Extensionality gives equality. The coordinate property ensures the same ordered-pair interpretation throughout; arbitrary non-pairs belong to neither side.''')
q('P','LN10 + PS06 | Composing injections',r'''Let $f:A\to B$ and $g:B\to C$ be injective. Prove $g\circ f:A\to C$ is injective.''',
r'''Let $a,a'\in A$ and suppose $(g\circ f)(a)=(g\circ f)(a')$. By the composition definition, $g(f(a))=g(f(a'))$. The values $f(a),f(a')$ lie in $B$, so injectivity of $g$ gives $f(a)=f(a')$. Injectivity of $f$ then gives $a=a'$. This is precisely the equal-output formulation of injectivity for $g\circ f$.''')
q('P','LN10 + PS06 | Composing surjections',r'''Let $f:A\to B$ and $g:B\to C$ be surjective. Prove $g\circ f:A\to C$ is surjective.''',
r'''Let $c\in C$ be arbitrary. Surjectivity of $g$ supplies $b\in B$ such that $g(b)=c$. Surjectivity of $f$ supplies $a\in A$ such that $f(a)=b$. Hence
$$(g\circ f)(a)=g(f(a))=g(b)=c.$$
Thus every codomain element has a preimage under the composite, proving surjectivity. When $C$ is empty, the same universal condition holds vacuously.''')
q('P','LN10 + PS06 | Consequences of a left inverse',r'''Let $f:A\to B$ and $g:B\to A$ satisfy $g\circ f=\operatorname{id}_A$. Prove $f$ is injective and $g$ is surjective. Do not assume either property in advance.''',
r'''For injectivity, let $a,a'\in A$ with $f(a)=f(a')$. Applying $g$ and using the assumed identity gives
$$a=g(f(a))=g(f(a'))=a'.$$
Thus $f$ is injective.

For surjectivity of $g$, let $a\in A$. The point $f(a)\in B$ satisfies $g(f(a))=a$, so $a$ has a preimage. Since every element of $A$ is hit, $g$ is surjective. These arguments apply without any nonemptiness hypothesis, provided the two displayed functions exist.''')

# Proofs: level 2.
q('P','LN08 | Restricted axioms: binary union',r'''Prove that $A\cup B$ exists for arbitrary sets $A,B$. Allowed: Pairing, the unary Union axiom, Extensionality, and the definitions of roster notation and unions. Do not invoke the binary-union existence theorem.''',
r'''By Pairing there is a set $p=\{A,B\}$. The Union axiom gives a set $U=\bigcup p$. For an arbitrary $x$,
$$\begin{aligned}
x\in U
&\Leftrightarrow\exists T(T\in\{A,B\}\land x\in T)\\
&\Leftrightarrow x\in A\lor x\in B\\
&\Leftrightarrow x\in A\cup B.
\end{aligned}$$
The middle equivalence uses that a member of the pair is $A$ or $B$, and conversely either choice supplies a witness. Extensionality gives $U=A\cup B$. Since $U$ exists by the axioms, so does $A\cup B$.''')
q('P','LN08 | Restricted axioms: intersections and differences',r'''Prove existence of $A\cap B$ and $A\setminus B$ using Separation and Extensionality. Do not invoke a theorem already asserting their existence.''',
r'''Apply Separation to the known set $A$ with the property $x\in B$. It produces a set $I$ satisfying
$$x\in I\Leftrightarrow x\in A\land x\in B.$$
The right side is exactly the membership definition of $A\cap B$, so Extensionality identifies $I$ with that intersection.

Apply Separation again to $A$, now with property $x\notin B$. It gives a set $D$ with $x\in D\Leftrightarrow x\in A\land x\notin B$. This is the defining condition for $A\setminus B$, so Extensionality gives $D=A\setminus B$. Both desired sets have therefore been constructed from an existing ambient set.''')
q('P','LN09 | Regularity and self-membership',r'''Prove that $x\notin x$ for every set $x$. Use Regularity and Pairing, without assuming this conclusion as a known theorem.''',
r'''Let $x$ be arbitrary. Towards a contradiction, suppose $x\in x$. Pairing constructs the nonempty singleton $S=\{x\}$. By Regularity, some $y\in S$ satisfies $S\cap y=\varnothing$. Singleton membership forces $y=x$, so $S\cap x=\varnothing$.

However, $x\in S$ by roster notation and $x\in x$ by the contradiction hypothesis. Thus $x\in S\cap x$, contradicting its emptiness. Therefore $x\notin x$. Since $x$ was arbitrary, the conclusion holds for every set.''')
q('P','LN09 | No three-cycles of membership',r'''Prove that there do not exist sets $a,b,c$ with $a\in b$, $b\in c$, and $c\in a$. Use Regularity. You may assume finite sets exist; do not assume $a,b,c$ are distinct.''',
r'''Suppose, towards a contradiction, that such $a,b,c$ exist. Let $S=\{a,b,c\}$, a nonempty set. Regularity supplies $y\in S$ with $S\cap y=\varnothing$. Roster notation gives three exhaustive possibilities. If $y=a$, then $c\in S\cap a$. If $y=b$, then $a\in S\cap b$. If $y=c$, then $b\in S\cap c$. In every case $S\cap y$ has an element, contradicting its required emptiness. The case analysis remains valid if some of the named sets coincide. Hence no such configuration exists.''')
q('P','LN09 + PS04 | Injectivity of successor',r'''Assume no two sets can contain each other: $\neg(a\in b\land b\in a)$ for all $a,b$. Prove that $s(x)=x\cup\{x\}$ is injective on all sets.''',
r'''Let $x,y$ satisfy $s(x)=s(y)$. Since $x\in\{x\}\subseteq s(x)$, we obtain $x\in y\cup\{y\}$, so either $x\in y$ or $x=y$. Similarly, $y\in s(y)=s(x)$ gives either $y\in x$ or $y=x$.

If $x\ne y$, both equality alternatives are excluded; therefore $x\in y$ and $y\in x$. This contradicts the assumed no-two-cycle theorem. Thus $x=y$. Equal successor values have equal inputs, which is injectivity.''')
q('P','LN09 | Uniqueness of the least inductive set',r'''Call $I$ inductive when $\varnothing\in I$ and $x\in I\Rightarrow s(x)\in I$. Suppose $N$ and $N'$ are inductive and each is a subset of every inductive set. Prove $N=N'$.''',
r'''Because $N'$ is inductive and $N$ is contained in every inductive set, $N\subseteq N'$. Because $N$ is inductive and $N'$ has the same leastness property, $N'\subseteq N$. Antisymmetry of inclusion, proved from Extensionality, gives $N=N'$. The induction-closure clauses ensure the leastness condition can be applied in both directions.''')
q('P','LN09 | Deriving induction from Infinity',r'''Suppose $\mathbb N$ is inductive and is contained in every inductive set, as in the lecture's Infinity axiom. Given a formula $\varphi$ with $\varphi(0)$ and $(\forall n\in\mathbb N)(\varphi(n)\Rightarrow\varphi(s(n)))$, prove $(\forall n\in\mathbb N)\varphi(n)$. Use Separation and leastness; do not assume induction itself.''',
r'''By Separation, the set $S=\{n\in\mathbb N\mid\varphi(n)\}$ exists. Since $0\in\mathbb N$ and $\varphi(0)$, we have $0\in S$.

Let $n\in S$. Then $n\in\mathbb N$ and $\varphi(n)$. The assumed implication gives $\varphi(s(n))$, and inductivity of $\mathbb N$ gives $s(n)\in\mathbb N$. Hence $s(n)\in S$. Thus $S$ is inductive.

Leastness now gives $\mathbb N\subseteq S$. Therefore every $n\in\mathbb N$ belongs to $S$ and satisfies $\varphi(n)$ by its defining property. This establishes induction without using it in the argument.''')
q('P','LN09 + PS04 | Transitive natural numbers',r'''A set $X$ is $\in$-transitive when $y\in X$ and $z\in y$ imply $z\in X$. Prove by weak induction that every set-theoretic natural number is $\in$-transitive.''',
r'''We induct on $n\in\mathbb N$.

**Base.** The condition for $n=0=\varnothing$ holds vacuously, since no $y$ belongs to $0$.

**Step.** Let $k\in\mathbb N$ and assume $k$ is $\in$-transitive. Let $y\in s(k)=k\cup\{k\}$ and $z\in y$. If $y\in k$, the induction hypothesis gives $z\in k$, hence $z\in s(k)$. Otherwise roster and union definitions give $y=k$, so $z\in y$ directly gives $z\in k\subseteq s(k)$. These cases exhaust $y\in k\cup\{k\}$. Thus $s(k)$ is $\in$-transitive.

By weak induction, all $n\in\mathbb N$ have the stated property.''')
q('P','LN08 + PS04 | Existence of finite sets',r'''Prove by induction that for every $n\in\mathbb N$ and every list of $n$ sets $x_1,\ldots,x_n$, the roster set $\{x_1,\ldots,x_n\}$ exists. Allowed: existence of $\varnothing$, Pairing, binary-union existence, and Extensionality.''',
r'''Let the induction statement quantify over every list of the indicated length.

**Base.** A list of length $0$ has no entries, so its roster set is $\varnothing$, which exists by assumption.

**Step.** Assume every $k$-term list has an existing roster set. Given any $(k+1)$-term list, the hypothesis constructs $A=\{x_1,\ldots,x_k\}$. Pairing constructs the singleton $\{x_{k+1}\}$, and binary-union existence constructs $A\cup\{x_{k+1}\}$. An arbitrary $z$ belongs to this union iff it equals one of $x_1,\ldots,x_k$ or equals $x_{k+1}$. This is exactly the roster definition for $\{x_1,\ldots,x_{k+1}\}$, so Extensionality identifies the sets.

Weak induction proves the result. The entries need not be distinct: repeated entries do not change the membership equivalence.''')
q('P','LN10 + PS05 | Characteristic property of ordered pairs',r'''For $(a,b)=\{\{a\},\{a,b\}\}$, prove $(a,b)=(c,d)$ if and only if $a=c$ and $b=d$. Do not take the characteristic property of ordered pairs for granted.''',
r'''First observe directly from roster notation that
$$\bigcap(a,b)=\{a\},\qquad\bigcup(a,b)=\{a,b\}.$$
Indeed, belonging to every member of the pair means belonging to both $\{a\}$ and $\{a,b\}$, which means equality to $a$; belonging to at least one member means equality to $a$ or $b$. These observations remain true when $a=b$.

Now assume $(a,b)=(c,d)$. Equal intersections give $\{a\}=\{c\}$, whence $a=c$ by singleton membership. Equal unions then give $\{a,b\}=\{a,d\}$. If $b=a$, the left set is $\{a\}$; membership of $d$ in the right set forces $d=a=b$. If $b\ne a$, membership of $b$ in $\{a,d\}$ forces $b=d$. Thus both coordinates agree in every case.

Conversely, if $a=c$ and $b=d$, substituting those equalities into the defining expression gives $(a,b)=(c,d)$.''')
q('P','LN10 + PS05 | Restricted axioms: product existence',r'''Prove that $A\times B$ exists. You may use binary-union existence, Power, Separation, Extensionality, and the ordered-pair definition. Exhibit the ambient set to which you apply Separation.''',
r'''Let $U=A\cup B$, which exists by assumption. Apply Power twice to obtain the ambient set $\mathcal P(\mathcal P(U))$. If $a\in A$ and $b\in B$, then $\{a\}\subseteq U$ and $\{a,b\}\subseteq U$. Hence both sets are members of $\mathcal P(U)$, so
$$(a,b)=\{\{a\},\{a,b\}\}\subseteq\mathcal P(U).$$
Thus every such ordered pair belongs to $\mathcal P(\mathcal P(U))$.

Separation now constructs
$$P=\{p\in\mathcal P(\mathcal P(U))\mid\exists a\in A\ \exists b\in B\ (p=(a,b))\}.$$
Every $p\in P$ satisfies the Cartesian-product membership definition. Conversely, every $p\in A\times B$ has the displayed coordinates and lies in the ambient set by the preceding argument, so belongs to $P$. Extensionality gives $P=A\times B$, establishing its existence.''')
q('P','LN10 | Existence of a function collection',r'''Prove that the collection of all functions $A\to B$, with fixed domain and codomain, is a set. You may assume $A\times B$ exists, and may use Power and Separation.''',
r'''Power constructs $\mathcal P(A\times B)$. Every function graph from $A$ to $B$ is a subset of $A\times B$, so belongs to this existing ambient set. Apply Separation using the function condition:
$$\mathcal F=\{R\in\mathcal P(A\times B)\mid(\forall a\in A)(\exists!b\in B)((a,b)\in R)\}.$$
Each member $R$ is already a subset of the product and supplies exactly one output in $B$ for every input in $A$, so it is a function $A\to B$. Conversely, every function with these fixed types satisfies the filter and lies in the power set, so is in $\mathcal F$. Therefore $\mathcal F$ is precisely the desired collection, and Separation proves it is a set. Fixing both types avoids ambiguity about a graph's declared codomain.''')
