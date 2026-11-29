# Proofs: level 3.
q('P','LN10 + PS06 | Constructing a left inverse',r'''Let $A,B$ be nonempty sets and $f:A\to B$ injective. Prove that $f$ has a left inverse $g:B\to A$. Make the definition on points outside the range explicit.''',
r'''Choose one fixed $a_0\in A$, possible because $A\ne\varnothing$. Define
$$g(b)=\begin{cases}a&\text{if }b=f(a)\text{ for some }a\in A,\\a_0&\text{if }b\notin\operatorname{ran}(f).\end{cases}$$
The first case specifies exactly one $a$: existence follows from being in the range, and uniqueness follows from injectivity of $f$. The two cases are disjoint and cover $B$, and both values lie in $A$. Thus $g:B\to A$ is well defined.

For every $a\in A$, its image $f(a)$ falls in the first case, so $g(f(a))=a$. Both $g\circ f$ and $\operatorname{id}_A$ have domain and codomain $A$ and agree at every input. Hence $g\circ f=\operatorname{id}_A$, as required. The nonemptiness of $A$ is used exactly to choose $a_0$.''')
q('P','LN10 + PS06 | Constructing a right inverse',r'''Let $A,B$ be nonempty sets and $f:A\to B$ surjective. Prove that $f$ has a right inverse $h:B\to A$. You may use the theorem on existence of choice functions; identify the family to which it applies.''',
r'''For each $b\in B$, let $F_b=\{a\in A\mid f(a)=b\}$. Every fiber is a set by Separation and is nonempty by surjectivity. The family
$$\mathcal F=\{S\in\mathcal P(A)\mid\exists b\in B\ (S=F_b)\}$$
is a set by Power and Separation. It is nonempty because $B$ is nonempty. The choice-function theorem therefore supplies $\tau:\mathcal F\to\bigcup\mathcal F$ with $\tau(S)\in S$ for every $S\in\mathcal F$.

Define $h:B\to A$ by $h(b)=\tau(F_b)$. This lies in $F_b\subseteq A$, so $f(h(b))=b$. The composite $f\circ h$ and $\operatorname{id}_B$ have the same domain and codomain $B$ and agree everywhere. Thus $f\circ h=\operatorname{id}_B$. Choosing separately for an arbitrary family is the exact step justified by the permitted choice theorem.''')
q('P','LN10 | Left and right inverses coincide',r'''Suppose $f:A\to B$, $g:B\to A$, and $h:B\to A$ satisfy $g\circ f=\operatorname{id}_A$ and $f\circ h=\operatorname{id}_B$. Prove $g=h$, and deduce uniqueness of a two-sided inverse.''',
r'''All of the following composites have domain $B$ and codomain $A$. Using the identity laws, the two assumed inverse equations, and associativity of composition,
$$\begin{aligned}
g&=g\circ\operatorname{id}_B\\
&=g\circ(f\circ h)\\
&=(g\circ f)\circ h\\
&=\operatorname{id}_A\circ h=h.
\end{aligned}$$
Since the functions coincide, this one function satisfies both inverse equations. If $u$ and $v$ were two two-sided inverses of $f$, use $u$ as a left inverse and $v$ as a right inverse in the same argument to obtain $u=v$. Thus a two-sided inverse is unique.''')
q('P','LN10 | Inverse of a composite',r'''For bijections $f:A\to B$ and $g:B\to C$, prove $(g\circ f)^{-1}=f^{-1}\circ g^{-1}$. Explicitly verify both inverse equations and the function types.''',
r'''The proposed inverse $t=f^{-1}\circ g^{-1}$ has type $C\to A$, opposite to $g\circ f:A\to C$. Associativity and the inverse equations for $f,g$ give
$$\begin{aligned}
t\circ(g\circ f)
&=f^{-1}\circ(g^{-1}\circ g)\circ f\\
&=f^{-1}\circ\operatorname{id}_B\circ f=\operatorname{id}_A,
\end{aligned}$$
and
$$\begin{aligned}
(g\circ f)\circ t
&=g\circ(f\circ f^{-1})\circ g^{-1}\\
&=g\circ\operatorname{id}_B\circ g^{-1}=\operatorname{id}_C.
\end{aligned}$$
These are equalities of typed functions: each first composite is $A\to A$ and each second composite is $C\to C$. Thus $t$ is a two-sided inverse of $g\circ f$. By uniqueness of a two-sided inverse, $t=(g\circ f)^{-1}$.''')
q('P','LN10 | Recovering injectivity of an outer map',r'''Let $f:A\to B$ be surjective. If $g\circ f:A\to C$ is injective, prove $g:B\to C$ is injective.''',
r'''Let $b,b'\in B$ and suppose $g(b)=g(b')$. Since $f$ is surjective, choose $a,a'\in A$ with $f(a)=b$ and $f(a')=b'$. Then
$$(g\circ f)(a)=g(b)=g(b')=(g\circ f)(a').$$
Injectivity of the composite gives $a=a'$. Applying $f$ yields $b=f(a)=f(a')=b'$. This proves injectivity of $g$. Surjectivity of $f$ ensures that the argument tests every input of $g$, including those that might otherwise be outside $f(A)$.''')
q('P','LN10 | Recovering surjectivity of an inner map',r'''Let $g:B\to C$ be injective. If $g\circ f:A\to C$ is surjective, prove $f:A\to B$ is surjective.''',
r'''Let $b\in B$. Its image $g(b)$ is in $C$. By surjectivity of $g\circ f$, there is $a\in A$ such that $g(f(a))=g(b)$. Since $f(a)$ and $b$ both lie in $B$ and $g$ is injective, $f(a)=b$. Thus the arbitrary point $b$ has a preimage under $f$, which is surjectivity.''')
q('P','LN10 | Cancellation characterizes injections',r'''Prove that $f:A\to B$ is injective if and only if the following property holds: for every set $T$ and functions $u,v:T\to A$, the equation $f\circ u=f\circ v$ implies $u=v$.''',
r'''Suppose $f$ is injective and $f\circ u=f\circ v$. For every $t\in T$, equality of the composites gives $f(u(t))=f(v(t))$, so injectivity gives $u(t)=v(t)$. Since $u,v$ both have domain $T$ and codomain $A$, pointwise agreement proves $u=v$.

Conversely, assume the cancellation property. Let $a,a'\in A$ with $f(a)=f(a')$. On a singleton $T=\{t\}$ define $u(t)=a$ and $v(t)=a'$. Their composites with $f$ have equal values and the same domain and codomain, so $f\circ u=f\circ v$. Cancellation gives $u=v$ and hence $a=a'$. This is injectivity. If $A$ is empty, injectivity holds vacuously, and the forward argument still establishes cancellation.''')
q('P','LN10 | Cancellation characterizes surjections',r'''Prove that $f:A\to B$ is surjective if and only if the following property holds: for every set $T$ and functions $u,v:B\to T$, the equation $u\circ f=v\circ f$ implies $u=v$.''',
r'''Suppose $f$ is surjective and $u\circ f=v\circ f$. Given $b\in B$, choose $a\in A$ with $f(a)=b$. Then
$$u(b)=u(f(a))=v(f(a))=v(b).$$
Thus $u$ and $v$ agree everywhere and have the same types, so they are equal.

For the converse, argue by contrapositive. Suppose $f$ is not surjective, and choose $b_0\in B\setminus\operatorname{ran}(f)$. Let $T=\{0,1\}$, let $u$ be constantly $0$, and define $v(b)=1$ when $b=b_0$ and $v(b)=0$ otherwise. These are different functions because they disagree at $b_0$. Nevertheless, $f(a)\ne b_0$ for every $a\in A$, so $u(f(a))=v(f(a))=0$ for every input. Hence $u\circ f=v\circ f$, contradicting cancellation. The cancellation property therefore implies surjectivity.''')
q('P','LN10 | A copy inside the codomain',r'''Prove that $|A|\le|B|$ implies there is a subset $C\subseteq B$ with $|A|=|C|$. Construct $C$ and the bijection.''',
r'''The cardinal inequality supplies an injection $f:A\to B$. By Separation on $B$, the range
$$C=\{b\in B\mid\exists a\in A\ (f(a)=b)\}$$
exists and is a subset of $B$. Define $\bar f:A\to C$ by the same rule $\bar f(a)=f(a)$. Each value is in $C$, so this new declared codomain is valid. Equal outputs of $\bar f$ are equal outputs of $f$, and therefore have equal inputs; hence $\bar f$ is injective. Each $c\in C$ has a preimage by the defining condition of $C$, so $\bar f$ is surjective. It is a bijection, and the definition of equal cardinality gives $|A|=|C|$.''')
q('P','LN10 | Transitivity of cardinal comparison',r'''Using the definition in terms of injections, prove that $|A|\le|B|$ and $|B|\le|C|$ imply $|A|\le|C|$. Do not use numerical subtraction of cardinalities.''',
r'''The assumptions provide injections $f:A\to B$ and $g:B\to C$. These functions are compatible, so $g\circ f:A\to C$ exists. To check injectivity, if $g(f(a))=g(f(a'))$, injectivity of $g$ gives $f(a)=f(a')$, and injectivity of $f$ gives $a=a'$. Thus an injection $A\to C$ exists, which is exactly the definition of $|A|\le|C|$. No finite-set hypothesis is needed.''')
q('P','LN11 | Infinitude of the naturals',r'''Prove $\mathbb N$ is infinite. You may use the characterization that every finite set is bijective with some $n=\{0,\ldots,n-1\}$ and elementary facts about finite sums of natural numbers. Do not cite infinitude of $\mathbb N$ itself.''',
r'''Suppose, towards a contradiction, that $\mathbb N$ is finite. Then there is a bijection $f:n\to\mathbb N$ for some $n\in\mathbb N$. If $n=0$, its empty domain cannot map onto the nonempty set $\mathbb N$, already a contradiction. Thus $n\ge1$.

Form the natural number $S=\sum_{i=0}^{n-1}f(i)$. Since every summand is nonnegative, $f(i)\le S$ for every $i\in n$. But $S+1\in\mathbb N$, so surjectivity supplies $k\in n$ with $f(k)=S+1$. This contradicts $f(k)\le S$, since $S<S+1$.

Therefore no such finite representation exists, and $\mathbb N$ is infinite.''')
q('P','LN11 + PS07 | Cofinite sets and infinitude',r'''Prove (a) every cofinite subset of $\mathbb N$ is infinite; and (b) there are infinitely many cofinite subsets of $\mathbb N$. You may use infinitude of $\mathbb N$ and finiteness of unions of two finite sets.''',
r'''**(a)** Let $Y\subseteq\mathbb N$ be cofinite, so $\mathbb N\setminus Y$ is finite. If $Y$ were finite as well, then $\mathbb N=Y\cup(\mathbb N\setminus Y)$ would be a union of two finite sets, hence finite. This contradicts infinitude of $\mathbb N$. Therefore $Y$ is infinite.

**(b)** Let $\mathcal C=\{Y\in\mathcal P(\mathbb N)\mid\mathbb N\setminus Y\text{ is finite}\}$, which is a set by Separation. Define $F:\mathbb N\to\mathcal C$ by $F(n)=\mathbb N\setminus\{n\}$. Each value is cofinite because its complement is the finite singleton $\{n\}$. If $n\ne m$, then $n\notin F(n)$ but $n\in F(m)$, so $F(n)\ne F(m)$. Thus $F$ is injective. If $\mathcal C$ were finite, composing this injection with an injection from $\mathcal C$ into a finite initial segment would make $\mathbb N$ finite by definition. This is impossible, so $\mathcal C$ is infinite.''')

# Proofs: level 4.
q('P','LN11 | Generalized pigeonhole principle',r'''Let $A,B$ be finite sets with $B\ne\varnothing$ and $f:A\to B$. Prove that some $b\in B$ has at least $\lceil\#A/\#B\rceil$ preimages. You may use the sum rule for a finite disjoint partition, but not the generalized pigeonhole principle itself.''',
r'''Let $m=\#A$, $n=\#B>0$, and $t=\lceil m/n\rceil$. For each $b\in B$, let $F_b=\{a\in A\mid f(a)=b\}$. These fibers are pairwise disjoint and their union is $A$, because a function supplies exactly one output per input. Thus
$$m=\sum_{b\in B}\#F_b.$$
Suppose no fiber has at least $t$ members. Since fiber sizes are integers, every $\#F_b\le t-1$. Summing gives $m\le n(t-1)$. However, $t-1<m/n$ by the definition of ceiling; multiplying by positive $n$ gives $n(t-1)<m$. The two inequalities contradict one another. Therefore some fiber has size at least $t$. This reasoning also covers $m=0$: the conclusion then asks only for a fiber of size at least zero, and $B$ has an element.''')
q('P','LN11 | Finite self-maps',r'''For a finite set $A$ and $f:A\to A$, prove that injectivity and surjectivity are equivalent. You may use the finite pigeonhole principle: there is no injection from a larger finite set into a smaller one, and no surjection from a smaller finite set onto a larger one.''',
r'''If $A=\varnothing$, its only self-map is both injective and surjective, so suppose $\#A=n\ge1$.

Suppose $f$ is injective but not onto. Choose $b\in A\setminus\operatorname{ran}(f)$. The same value rule gives an injection $A\to A\setminus\{b\}$, from a set of size $n$ into one of size $n-1$, contradicting the allowed pigeonhole principle. Thus injectivity implies surjectivity.

Conversely, suppose $f$ is surjective but not injective. Choose distinct $a,a'\in A$ with $f(a)=f(a')$. Restrict $f$ to $A\setminus\{a\}$. It remains surjective: if a desired output was hit by $a$, it is still hit by $a'$, and all other preimages remain available. This is a surjection from a set of size $n-1$ onto a set of size $n$, again impossible. Thus surjectivity implies injectivity.''')
q('P','LN11 | Inclusion-exclusion from a partition',r'''For finite sets $A,B$, prove $\#(A\cup B)=\#A+\#B-\#(A\cap B)$. Use a disjoint partition and the sum rule, rather than citing inclusion-exclusion.''',
r'''The sets $A\setminus B$, $A\cap B$, and $B\setminus A$ are pairwise disjoint, and their union is $A\cup B$, by the definitions of difference, intersection, and union. Set their sizes to $r,s,t$, respectively. The disjoint sum rule yields
$$\#(A\cup B)=r+s+t.$$
Also $A=(A\setminus B)\cup(A\cap B)$ and $B=(A\cap B)\cup(B\setminus A)$ are disjoint decompositions. Hence $\#A=r+s$, $\#B=s+t$, and $\#(A\cap B)=s$. Substitution gives
$$\#A+\#B-\#(A\cap B)=(r+s)+(s+t)-s=r+s+t=\#(A\cup B).$$''')
q('P','LN11 | Power-set size by induction',r'''Prove by induction that a set with $n$ elements has exactly $2^n$ subsets. Do not cite the formula for the number of functions or power sets.''',
r'''**Base.** A set of size zero is empty. Its only subset is $\varnothing$, so it has $1=2^0$ subsets.

**Step.** Assume every $n$-element set has $2^n$ subsets. Let $X$ have $n+1$ elements, choose $a\in X$, and put $Y=X\setminus\{a\}$, which has $n$ elements. Partition the subsets of $X$ according to whether they contain $a$.

The subsets omitting $a$ are exactly the subsets of $Y$, so there are $2^n$. The subsets containing $a$ correspond bijectively to subsets $S\subseteq Y$ by $S\mapsto S\cup\{a\}$, with inverse $T\mapsto T\setminus\{a\}$. There are therefore another $2^n$. The two classes are disjoint and exhaust the subsets, giving $2^n+2^n=2^{n+1}$ subsets.

Weak induction establishes the formula for every $n\in\mathbb N$.''')
q('P','LN11 | Pascal recurrence',r'''For $n\ge0$ and $1\le k\le n+1$, give a combinatorial proof of
$$\binom{n+1}{k}=\binom nk+\binom n{k-1}.$$
Use the convention that a binomial coefficient is zero when its lower index exceeds its upper index.''',
r'''Let $X$ be an $(n+1)$-element set and fix $a\in X$. Partition its $k$-element subsets into those omitting $a$ and those containing $a$.

A subset in the first class is simply a $k$-element subset of the $n$-element set $X\setminus\{a\}$, so that class has $\binom nk$ members. Removing $a$ gives a bijection from the second class to the $(k-1)$-element subsets of $X\setminus\{a\}$, so it has $\binom n{k-1}$ members. The two classes are disjoint and exhaust all $k$-element subsets, whose count is $\binom{n+1}{k}$. The sum rule proves the recurrence, including the endpoint $k=n+1$.''')
q('P','LN11 | Complement symmetry',r'''Give a bijective proof that $\binom nk=\binom n{n-k}$ for $0\le k\le n$.''',
r'''Fix an $n$-element set $X$. For each $k$-element subset $S$, define $c(S)=X\setminus S$. This has $n-k$ elements by the finite difference formula. Taking the complement again gives $c(c(S))=S$.

Thus complementation has itself as inverse, interpreted between the collection of $k$-element subsets and the collection of $(n-k)$-element subsets. It is a bijection between these collections. Their cardinalities are respectively $\binom nk$ and $\binom n{n-k}$, so these numbers agree.''')
q('P','LN11 | Summing binomial coefficients',r'''Prove $\sum_{k=0}^{n}\binom nk=2^n$ by counting subsets. Do not substitute into the binomial theorem.''',
r'''Let $X$ have $n$ elements, and for each $0\le k\le n$ let $\mathcal S_k=\{S\subseteq X\mid\#S=k\}$. Every subset has exactly one possible size in this range, so these families are pairwise disjoint and partition $\mathcal P(X)$. The definition of binomial coefficients gives $\#\mathcal S_k=\binom nk$. Therefore the sum rule gives
$$\sum_{k=0}^{n}\binom nk=\sum_{k=0}^{n}\#\mathcal S_k=\#\mathcal P(X)=2^n,$$
where the final equality is the power-set size theorem, which may be established independently by P40.''')
q('P','LN11 | A weighted binomial identity',r'''For $n\ge1$, prove
$$\sum_{k=0}^{n}k\binom nk=n2^{n-1}$$
by counting pairs $(x,S)$ where $S\subseteq X$, $x\in S$, and $\#X=n$.''',
r'''Let $\mathcal D=\{(x,S)\mid S\subseteq X\land x\in S\}$. First count by the size $k$ of $S$. There are $\binom nk$ choices of $S$ with that size and $k$ choices of $x$ inside it, giving
$$\#\mathcal D=\sum_{k=0}^{n}k\binom nk.$$
Alternatively, choose $x$ first in $n$ ways. A subset containing this fixed $x$ is determined by an arbitrary subset of the remaining $n-1$ elements. There are $2^{n-1}$ such choices. Hence $\#\mathcal D=n2^{n-1}$. Both calculations count the same finite set, so the stated identity follows. The assumption $n\ge1$ makes the second exponent a nonnegative integer.''')
q('P','LN11 | Subsets as characteristic functions',r'''For any set $X$, prove there is a bijection between $\mathcal P(X)$ and the set of functions $X\to\{0,1\}$. Give the map and establish both injectivity and surjectivity.''',
r'''Let $\mathcal F$ be the set of functions $X\to\{0,1\}$. For $S\subseteq X$, define its characteristic function by
$$\chi_S(x)=\begin{cases}1&x\in S,\\0&x\notin S.\end{cases}$$
This assigns exactly one codomain value to every $x\in X$, so define $\Phi:\mathcal P(X)\to\mathcal F$ by $\Phi(S)=\chi_S$.

If $\Phi(S)=\Phi(T)$, then for every $x\in X$, $x\in S$ iff $\chi_S(x)=1$ iff $\chi_T(x)=1$ iff $x\in T$. As both subsets lie inside $X$, this proves $S=T$ by Extensionality, so $\Phi$ is injective.

Given $f\in\mathcal F$, Separation constructs $S=\{x\in X\mid f(x)=1\}$. If $x\in S$, then $f(x)=1=\chi_S(x)$. If $x\notin S$, then $f(x)\ne1$ and its codomain is $\{0,1\}$, so $f(x)=0=\chi_S(x)$. Thus $f=\chi_S$ as typed functions, proving surjectivity. Hence $\Phi$ is a bijection.''')
q('P','LN11 | Deriving the combination formula',r'''Prove $\binom nk=n!/[k!(n-k)!]$ for $0\le k\le n$ by counting permutations according to the set of their first $k$ entries. You may use the count $n!$ for permutations.''',
r'''Fix an $n$-element set $X$. A permutation can be written as an ordered list of all elements of $X$, each appearing exactly once. Partition these lists according to the $k$-element set $S$ appearing in their first $k$ positions.

There are $\binom nk$ choices for $S$. For a fixed choice, the first $k$ entries can be ordered in $k!$ ways, and the remaining $n-k$ entries can independently be ordered in $(n-k)!$ ways. These choices determine a unique permutation and recover uniquely from it. Therefore
$$n!=\binom nk\,k!(n-k)!.$$
The two factorials are positive, including when one is $0!=1$, so division gives the desired formula.''')
q('P','LN08 + LN11 | Cofinite closure',r'''Let $Y,Z$ be cofinite subsets of an arbitrary set $X$. Prove that both $Y\cap Z$ and $Y\cup Z$ are cofinite in $X$. You may use finiteness of a finite union and of a subset of a finite set.''',
r'''Cofiniteness means that $X\setminus Y$ and $X\setminus Z$ are finite. By the membership definitions and De Morgan's laws,
$$X\setminus(Y\cap Z)=(X\setminus Y)\cup(X\setminus Z).$$
The right side is a union of two finite sets, so it is finite. Thus $Y\cap Z$ is cofinite.

Similarly,
$$X\setminus(Y\cup Z)=(X\setminus Y)\cap(X\setminus Z)\subseteq X\setminus Y.$$
It is a subset of a finite set and therefore finite. Hence $Y\cup Z$ is cofinite as well. Each resulting set is a subset of $X$, as required by the cofinite definition.''')
q('P','LN11 + PS07 | A general triple pigeonhole argument',r'''Let $X$ be partitioned into $m\ge1$ disjoint three-element blocks. Prove that every subset $Y\subseteq X$ with $\#Y\ge2m+1$ contains an entire block. Show that the bound $2m+1$ cannot be lowered in this general statement.''',
r'''Write the blocks as $T_1,\ldots,T_m$. Since they partition $X$, the intersections $Y\cap T_i$ are disjoint and their union is $Y$. Suppose no block is entirely contained in $Y$. Each block has three elements, so $\#(Y\cap T_i)\le2$ for every $i$. The disjoint sum rule then gives
$$\#Y=\sum_{i=1}^{m}\#(Y\cap T_i)\le\sum_{i=1}^{m}2=2m,$$
contradicting $\#Y\ge2m+1$. Thus a full block is present.

For sharpness, choose exactly two elements from each of the finitely many blocks and let $Y$ be their union. The blocks are disjoint, so $\#Y=2m$, yet no block is fully contained in $Y$. Hence $2m$ does not suffice in general.''')
