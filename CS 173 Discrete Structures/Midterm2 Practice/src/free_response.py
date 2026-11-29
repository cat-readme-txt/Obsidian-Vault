# Free response: give calculations, constructions, counterexamples, or short explanations.
# None of these prompts requests a formal proof.

q('F','LN08 | Set operations',r'''Let $A=\{0,1,3,5\}$ and $B=\{1,2,3,4\}$. Compute $A\cup B$, $A\cap B$, $A\setminus B$, $B\setminus A$, and $A\triangle B$.''',
r'''The union keeps every element occurring in either roster; the intersection keeps only the common elements. Removing the common elements from each side gives the two differences:
$$A\cup B=\{0,1,2,3,4,5\},\qquad A\cap B=\{1,3\},$$
$$A\setminus B=\{0,5\},\qquad B\setminus A=\{2,4\}.$$
The symmetric difference keeps elements belonging to exactly one set, so
$$A\triangle B=(A\setminus B)\cup(B\setminus A)=\{0,2,4,5\}.$$''')
q('F','LN08 | Families of sets',r'''Let $\mathcal A=\{\{0,1,2\},\{1,2,3\},\{2,4\}\}$. Compute $\bigcup\mathcal A$ and $\bigcap\mathcal A$. Then compute the union and intersection of $\mathcal A\cup\{\varnothing\}$.''',
r'''Taking elements that occur anywhere gives $\bigcup\mathcal A=\{0,1,2,3,4\}$. Only $2$ occurs in all three members, so $\bigcap\mathcal A=\{2\}$. Adding an empty member contributes no new element to the union, which stays $\{0,1,2,3,4\}$. It makes the intersection empty, because no element belongs to that empty member.''')
q('F','LN08 | Power sets',r'''List $\mathcal P(\{0,2\})$. Also compute $\#\mathcal P(\{0,2\})$ and $\#\mathcal P(\mathcal P(\{0,2\}))$.''',
r'''A two-element set has the empty subset, two singleton subsets, and itself:
$$\mathcal P(\{0,2\})=\{\varnothing,\{0\},\{2\},\{0,2\}\}.$$
Thus its power set has $4$ elements. A power set of a four-element set has $2^4=16$ elements, so the second requested cardinality is $16$.''')
q('F','LN09 | Natural numbers as sets',r'''Write $0,1,2,3$ entirely using braces and $\varnothing$, with no numeral inside any brace. Then evaluate $\bigcup3$.''',
r'''Repeatedly apply $s(x)=x\cup\{x\}$:
$$0=\varnothing,\qquad1=\{\varnothing\},\qquad2=\{\varnothing,\{\varnothing\}\},$$
$$3=\{\varnothing,\{\varnothing\},\{\varnothing,\{\varnothing\}\}\}.$$
Since $3=\{0,1,2\}$, its union is $0\cup1\cup2=\{0,1\}=2$. The operation removes one level of set brackets, rather than computing an arithmetical sum.''')
q('F','LN09 | Successor of an arbitrary set',r'''Let $x=\{\{\varnothing\}\}$. Compute $s(x)$ and $\#s(x)$. Is $x$ a natural number in the set-theoretic encoding? Give a short explanation.''',
r'''Here $x=\{1\}$, so
$$s(x)=x\cup\{x\}=\{1,\{1\}\}=\{\{\varnothing\},\{\{\varnothing\}\}\}.$$
The two members are different, so $\#s(x)=2$. The set $x$ is not a natural number: it contains $1$ but not $0$, whereas every natural number containing $1$ is an initial segment and also contains $0$. Being a set with one element does not make it the particular natural number $1$.''')
q('F','LN10 | Cartesian products',r'''(a) Let $A=\{0,1\}$ and $B=\{2,3,4\}$. List $A\times B$ and compute $\#(A\times B)$. Is $(2,0)$ in $A\times B$? (b) For the encoded pair $p=(0,2)$, compute $\bigcap p$, $\bigcup p$, $\bigcup\bigcap p$, and $\bigcup((\bigcup p)\setminus(\bigcap p))$.''',
r'''Choose the first coordinate from $A$ and the second from $B$:
$$A\times B=\{(0,2),(0,3),(0,4),(1,2),(1,3),(1,4)\}.$$
There are $2\cdot3=6$ pairs. The pair $(2,0)$ is not included: $2\notin A$ and $0\notin B$, so it violates both coordinate requirements.

(b) Since $p=\{\{0\},\{0,2\}\}$, the intersection is $\{0\}$ and the union is $\{0,2\}$. Thus $\bigcup\bigcap p=\bigcup\{0\}=0$, while $\bigcup((\bigcup p)\setminus(\bigcap p))=\bigcup\{2\}=2$. These operations recover the two coordinates; recall that $0$ is itself the empty set.''')
q('F','LN10 | Testing function definitions',r'''Let $A=\{0,1,2\}$ and $B=\{a,b\}$, where $a\ne b$. Decide which of the following relations are functions $A\to B$, and state the failed requirement for each that is not:
$$R_1=\{(0,a),(1,b)\},\quad R_2=\{(0,a),(1,a),(2,b)\},$$
$$R_3=\{(0,a),(0,b),(1,a),(2,b)\}.$$''',
r'''Only $R_2$ is a function $A\to B$: all three inputs occur, each with one output. The relation $R_1$ fails existence of an output for input $2$. The relation $R_3$ fails uniqueness for input $0$, which has the two different outputs $a$ and $b$. Reusing an output for different inputs, as $R_2$ does, is allowed.''')
q('F','LN10 | Range and fibers',r'''A function $f:\{0,1,2,3,4\}\to\{a,b,c,d\}$ has values $a,c,a,c,b$ in input order. Find its range, the set of preimages of $c$, and the set of preimages of $d$. Classify injectivity and surjectivity.''',
r'''The actual outputs are $a,b,c$, so $\operatorname{ran}(f)=\{a,b,c\}$. The fiber over $c$ is $\{1,3\}$, while the fiber over $d$ is $\varnothing$. Repetition, for example $f(0)=f(2)$, shows that $f$ is not injective. The missing output $d$ shows that it is not surjective onto its declared codomain.''')
q('F','LN10 | Composition tables',r'''Let $f:\{0,1,2\}\to\{a,b,c\}$ satisfy $f(0)=b,f(1)=a,f(2)=c$. Let $g:\{a,b,c\}\to\{u,v\}$ satisfy $g(a)=v,g(b)=u,g(c)=v$. List $g\circ f$ as ordered pairs and state its domain and codomain.''',
r'''Following each input through $f$ and then $g$ gives $0\mapsto b\mapsto u$, $1\mapsto a\mapsto v$, and $2\mapsto c\mapsto v$. Thus
$$g\circ f=\{(0,u),(1,v),(2,v)\}:\{0,1,2\}\to\{u,v\}.$$
The domain comes from $f$ and the codomain from $g$.''')
q('F','LN10 | Inverse tables',r'''Let $f:\{0,1,2\}\to\{a,b,c\}$ have $f(0)=c,f(1)=a,f(2)=b$. Write the inverse as a typed function and as a set of ordered pairs. Compute $(f^{-1}\circ f)(2)$.''',
r'''Each output occurs exactly once, so reversing each input-output pair gives
$$f^{-1}:\{a,b,c\}\to\{0,1,2\},\qquad f^{-1}=\{(a,1),(b,2),(c,0)\}.$$
Since $f(2)=b$ and $f^{-1}(b)=2$, the composition evaluated at $2$ is $2$, as required for $\operatorname{id}_{\{0,1,2\}}$.''')
q('F','LN10 | Floor, ceiling, absolute value',r'''Evaluate $\lfloor-7/3\rfloor$, $\lceil-7/3\rceil$, $\lfloor7/3\rfloor$, $\lceil7/3\rceil$, and $|-7/3|$.''',
r'''Since $-3<-7/3<-2$, the greatest integer below it is $-3$ and the least integer above it is $-2$. Since $2<7/3<3$, the positive floor and ceiling are $2$ and $3$. Absolute value removes the negative sign. In order, the results are
$$-3,\quad-2,\quad2,\quad3,\quad7/3.$$''')
q('F','LN09 | Algebraic structures',r'''For each structure, state whether it is a monoid and whether it is a group: $(\mathbb N,+)$, $(\mathbb Z,+)$, $(\mathbb Z,\cdot)$, and $(\mathbb Q\setminus\{0\},\cdot)$. Give a short reason for each group decision. Also classify $\mathbb N,\mathbb Z,\mathbb Q,\mathbb R$ under their usual addition and multiplication as a semiring, ring, or field, and explain why zero has no multiplicative inverse.''',
r'''All four are monoids: their operations are closed and associative, with identity $0$ for addition and $1$ for multiplication. Their group status is:

| Structure | Group? | Reason |
|---|---|---|
| $(\mathbb N,+)$ | No | $1$ has no additive inverse in $\mathbb N$. |
| $(\mathbb Z,+)$ | Yes | Each $z$ has the inverse $-z$. |
| $(\mathbb Z,\cdot)$ | No | $2$ has no integer multiplicative inverse; $0$ also has none. |
| $(\mathbb Q\setminus\{0\},\cdot)$ | Yes | Each $q$ has inverse $1/q$ in this set. |

With their usual addition and multiplication, $\mathbb N$ is a commutative semiring, $\mathbb Z$ is a commutative ring, and $\mathbb Q$ and $\mathbb R$ are fields. Passing from the naturals to the integers supplies additive inverses; passing to the rationals supplies multiplicative inverses for nonzero elements. Zero cannot have a multiplicative inverse, because $0\cdot y=0\ne1$ for every $y$.''')

# Free response: level 2.
q('F','LN08 | Translating definitions',r'''Rewrite the following using quantifiers, $\in$, $=$, and logical connectives, without $\subseteq$, $\cap$, or $\setminus$: (a) $A\subseteq B$; (b) $A\cap B=\varnothing$; (c) $A\setminus B\ne\varnothing$.''',
r'''Expand each operation by its membership condition:

(a) $\forall x(x\in A\Rightarrow x\in B)$.

(b) $\forall x\neg(x\in A\land x\in B)$, or equivalently $\neg\exists x(x\in A\land x\in B)$.

(c) $\exists x(x\in A\land x\notin B)$.

The first two are universal requirements; the last asks for one witness in $A$ outside $B$.''')
q('F','LN10 | Negating injectivity',r'''For $f:X\to Y$, write a quantified formula for "$f$ is not injective." Then give witnesses for $f:\mathbb Z\to\mathbb N$, $f(n)=n^2$.''',
r'''Negating the universal injectivity condition gives
$$\exists x\in X\ \exists x'\in X\ (x\ne x'\land f(x)=f(x')).$$
For the displayed squaring function, take $x=1$ and $x'=-1$. They are distinct integers but both have output $1$.''')
q('F','LN10 | Negating surjectivity',r'''For $f:X\to Y$, write a quantified formula for "$f$ is not surjective." Then give a missing output for $f:\mathbb Z\to\mathbb Z$, $f(n)=2n+1$.''',
r'''Negating $\forall y\in Y\ \exists x\in X\ (f(x)=y)$ yields
$$\exists y\in Y\ \forall x\in X\ (f(x)\ne y).$$
Choose $y=0$: solving $2n+1=0$ would require $n=-1/2$, which is not an integer. Thus $0$ is a codomain element with no preimage.''')
q('F','LN10 | Unique existence',r'''Expand $(\forall x\in X)(\exists!y\in Y)((x,y)\in f)$ without the $\exists!$ symbol. Explain in one sentence what the two parts inside the expansion do.''',
r'''One expansion is
$$\forall x\bigl(x\in X\Rightarrow\exists y\bigl[y\in Y\land(x,y)\in f\ \land\ \forall z((z\in Y\land(x,z)\in f)\Rightarrow z=y)\bigr]\bigr).$$
The existential clause supplies an output for each input, and the universal clause says that every candidate output equals that one, establishing uniqueness. For the full definition of $f:X\to Y$, also require $f\subseteq X\times Y$.''')
q('F','LN08 | Separation templates',r'''For each desired set, give a known ambient set and a filtering property that constructs it by Separation: $A\cap B$, $A\setminus B$, and $A\triangle B$. You may assume $A\cup B$ exists.''',
r'''Use the following bounded comprehensions:
$$A\cap B=\{x\in A\mid x\in B\},\qquad A\setminus B=\{x\in A\mid x\notin B\},$$
$$A\triangle B=\{x\in A\cup B\mid\neg(x\in A\land x\in B)\}.$$
The first two filter $A$. The last filters $A\cup B$, keeping exactly the elements that do not lie in both sets. Each displayed ambient set is already known to exist.''')
q('F','LN08 | Axiom-based constructions',r'''Given arbitrary sets $a,b,c$, describe a sequence of Pairing and Union applications that constructs $\{a,b,c\}$. Do not use a general finite-set existence theorem.''',
r'''Pairing first constructs $p=\{a,b\}$ and $r=\{c,c\}=\{c\}$. Pairing again constructs $t=\{p,r\}$. The Union axiom then constructs
$$\bigcup t=p\cup r=\{a,b,c\}.$$
This recipe works even if some of $a,b,c$ coincide, because repeated entries do not alter a set.''')
q('F','LN08 + LN09 + LN10 | Comprehension pitfalls',r'''A student writes: "By Separation, $R=\{x\mid x\notin x\}$ is a set." Identify the missing ingredient. For an actual set $A$, what does $R_A=\{x\in A\mid x\notin x\}$ equal when Regularity is available? Finally, contrast Separation with Replacement: what kind of collection does Replacement guarantee, and what uniqueness requirement does it impose?''',
r'''The unbounded expression has no previously existing ambient set from which Separation can filter elements. Separation therefore does not justify that assertion. The bounded expression $R_A$ is legitimate. Regularity implies $x\notin x$ for every set $x$, so its filtering condition removes nothing: $R_A=A$.

Separation keeps selected members of an existing ambient set. Replacement instead collects the outputs of a definable rule on an existing domain $X$, provided every input in $X$ has exactly one output in the universe. Formally, if $(\forall x\in X)\exists!y\,\varphi(x,y)$, it gives a set $Y=\{y\mid\exists x\in X\,\varphi(x,y)\}$. Its outputs need not have been supplied inside a preselected output set.''')
q('F','LN10 | Bounds and extrema',r'''For each set below, give its real infimum and supremum and say whether it has a minimum and a maximum: $S=(0,1)$, $T=\{1/n\mid n\in\mathbb N,\ n\ge1\}$, and $U=\{z\in\mathbb Z\mid-3\le z\le4\}$.''',
r'''For $S$, the endpoints are bounds but are absent; for $T$, its values approach $0$ without reaching it and its largest value is $1$; $U$ contains both endpoints.

| Set | Infimum | Supremum | Minimum | Maximum |
|---|---|---|---|---|
| $S$ | $0$ | $1$ | None | None |
| $T$ | $0$ | $1$ | None | $1$ |
| $U$ | $-3$ | $4$ | $-3$ | $4$ |

An extremum must belong to the set; a supremum or infimum need not.''')
q('F','LN10 | Infinite-set counterexamples',r'''Give (a) an injective function $\mathbb N\to\mathbb N$ that is not surjective, and (b) a surjective function $\mathbb N\to\mathbb N$ that is not injective. State a missing output in (a) and a collision in (b).''',
r'''(a) Take $f(n)=n+1$. Distinct inputs give distinct outputs, and output $0$ is missing.

(b) Take $g(n)=\lfloor n/2\rfloor$. Every $k\in\mathbb N$ is hit by $2k$, but $g(0)=g(1)=0$ gives a collision. Infinite sets therefore allow either one of injectivity and surjectivity without the other for a self-map.''')
q('F','LN11 | Counting functions',r'''How many functions are there from $\{0,1,2,3,4\}$ to $\{a,b,c\}$? How many satisfy $f(0)=a$ and $f(1)=b$?''',
r'''With no restrictions, each of five inputs has three output choices, giving $3^5=243$. With two outputs fixed, only the other three inputs are free, each with three choices, so the count is $3^3=27$. Repeated output values are allowed in both counts.''')
q('F','LN11 | Counting injections',r'''How many injections exist from a four-element set into a six-element set? How many bijections exist between these sets?''',
r'''For the four inputs in a fixed order, choose distinct outputs in $6,5,4,3$ ways. Thus the number of injections is
$$6\cdot5\cdot4\cdot3=360.$$
There are no bijections: four distinct outputs cannot cover a six-element codomain.''')
q('F','LN11 | Counting onto maps',r'''Count the surjections from a four-element set onto $\{0,1\}$. Then count those surjections satisfying $f(a)=0$ for one fixed domain element $a$.''',
r'''There are $2^4=16$ functions in all; remove the two constant functions to get $14$ surjections. If $f(a)=0$ is fixed, the remaining three inputs have $2^3=8$ assignments. The only one that is not onto sends all of them to $0$. Hence the restricted count is $8-1=7$.''')

# Free response: level 3.
q('F','LN10 | Composite inverses',r'''Let $f,g:\mathbb R\to\mathbb R$ satisfy $f(x)=3x-2$ and $g(x)=x^3$. Find $h=g\circ f$ and a formula for $h^{-1}$, including domain and codomain.''',
r'''First apply the affine map and then cube:
$$h(x)=(3x-2)^3,\qquad h:\mathbb R\to\mathbb R.$$
Solve $y=(3x-2)^3$ for $x$: take the real cube root, add $2$, and divide by $3$. Therefore
$$h^{-1}(y)=\frac{\sqrt[3]{y}+2}{3},\qquad h^{-1}:\mathbb R\to\mathbb R.$$
These operations are defined for every real $y$ and undo the operations of $h$ in reverse order.''')
q('F','PS06 | All left inverses',r'''Let $f:\{0,1\}\to\{a,b,c\}$ satisfy $f(0)=b$ and $f(1)=a$. List every left inverse $g:\{a,b,c\}\to\{0,1\}$.''',
r'''The equation $g\circ f=\operatorname{id}_{\{0,1\}}$ forces $g(b)=0$ and $g(a)=1$. The value at $c$, which is outside the range of $f$, is free. Consequently there are exactly two left inverses:
$$g_0=\{(a,1),(b,0),(c,0)\},\qquad g_1=\{(a,1),(b,0),(c,1)\}.$$
Each satisfies both forced equalities, so each really is a left inverse.''')
q('F','PS06 | All right inverses',r'''Let $f:\{0,1,2,3\}\to\{a,b\}$ have $f(0)=f(1)=a$ and $f(2)=f(3)=b$. List every right inverse $h:\{a,b\}\to\{0,1,2,3\}$.''',
r'''The equation $f\circ h=\operatorname{id}_{\{a,b\}}$ requires $h(a)\in\{0,1\}$ and $h(b)\in\{2,3\}$. Choosing independently gives four functions:
$$\{(a,0),(b,2)\},\quad\{(a,0),(b,3)\},$$
$$\{(a,1),(b,2)\},\quad\{(a,1),(b,3)\}.$$
Each chosen value lies in the correct fiber, which verifies the right-inverse equation.''')
q('F','LN10 | Compatibility',r'''Let $A,B,C$ be pairwise distinct sets, and let $f:A\to B$, $g:B\to C$, and $h:C\to B$. Under the lecture rule requiring exact equality of intermediate domain and codomain, list all well-typed compositions of two maps chosen from $f,g,h$, allowing a map to be repeated. Give their domains and codomains.''',
r'''A composite $v\circ u$ is allowed exactly when the codomain of $u$ equals the domain of $v$. The complete list is
$$g\circ f:A\to C,\qquad h\circ g:B\to B,\qquad g\circ h:C\to C.$$
No map has codomain $A$, so no composition can have $f$ as its outer map. The distinctness assumptions eliminate all remaining potential matches, including self-compositions.''')
q('F','PS05 | Empty and singleton universal properties',r'''Find sets $I,T$ such that there is exactly one function $I\to Y$ for every set $Y$, and exactly one function $X\to T$ for every set $X$. Give the actual function in each case, including when the other set is empty. A short explanation is sufficient.''',
r'''Take $I=\varnothing$. For every $Y$, the empty relation is the only function $\varnothing\to Y$, because there are no inputs or possible ordered pairs.

Take any singleton $T=\{t\}$. For every $X$, the only possible function is $x\mapsto t$, with graph $\{(x,t)\mid x\in X\}$. If $X=\varnothing$, this is again the empty relation. A nonempty $I$ could not map to $Y=\varnothing$, and a target $T$ with zero or multiple elements would give zero or multiple functions from a singleton.''')
q('F','LN11 | Restricted subsets',r'''Let $X$ have eight elements. Fix disjoint subsets $R,F\subseteq X$ with $\#R=2$ and $\#F=3$. Count (a) all $S\subseteq X$ with $R\subseteq S$ and $S\cap F=\varnothing$; (b) those such $S$ with $\#S=4$.''',
r'''The two required elements are fixed in, the three forbidden elements are fixed out, and the remaining $8-2-3=3$ elements are free. Thus (a) has $2^3=8$ choices. In (b), the subset already contains two elements, so exactly two of the three free elements must be selected. The count is $\binom32=3$.''')

q('F','LN11 | Three-set inclusion-exclusion',r'''In a universe of $80$ people, sets $A,B,C$ have sizes $35,30,28$. The pairwise intersection sizes are $\#(A\cap B)=12$, $\#(A\cap C)=10$, and $\#(B\cap C)=9$. Exactly $4$ people belong to all three. How many belong to at least one set, and how many to none?''',
r'''Use inclusion-exclusion, where each pairwise intersection includes the triple intersection:
$$\#(A\cup B\cup C)=35+30+28-12-10-9+4=66.$$
The triple intersection is added back because the earlier additions and subtractions give its members total weight zero. The number outside all three sets is $80-66=14$.''')
q('F','LN11 | Exactly-one and exactly-two counts',r'''Using the data in F31, compute the numbers of people belonging to exactly two sets and to exactly one set.''',
r'''First remove the triple intersection from each pairwise intersection. The three exactly-two regions have sizes $12-4=8$, $10-4=6$, and $9-4=5$, so their total is $19$. The union has $66$ members, of whom $19$ are in exactly two sets and $4$ are in all three. Thus the exactly-one count is $66-19-4=43$. As a cross-check, the sum of individual sizes is $93=43+2\cdot19+3\cdot4$.''')
q('F','LN11 | Binary strings',r'''How many binary strings of length eight (a) contain exactly three ones, and (b) contain at least one one? Interpret a string as a function from an eight-element position set to $\{0,1\}$.''',
r'''(a) Choose the three positions containing ones; all other positions are then zeros. This gives $\binom83=56$ strings.

(b) There are $2^8=256$ functions in all. Exactly one is the all-zero string, so $256-1=255$ strings contain at least one one.''')
q('F','LN11 | Permutations with a block',r'''Six distinct books, including books A and B, are placed in a row. Count arrangements in which A and B are adjacent. Then count arrangements in which A is immediately to the left of B.''',
r'''Treat the adjacent pair as one block. The block and the four other books make five distinct objects, with $5!$ orders. Within the block there are two orders, AB or BA, so adjacency gives $2\cdot5!=240$. If A must immediately precede B, only AB is allowed inside the block, leaving $5!=120$ arrangements.''')
q('F','LN11 | Generalized pigeonhole principle',r'''What is the smallest number of people needed to guarantee that at least six share a birth month? Assume twelve possible months. Explain why one fewer person does not suffice.''',
r'''With at most five people in each of twelve months, the total can be $12\cdot5=60$. One additional person forces some month to have at least six, so the threshold is $61$. The guarantee fails for $60$ people: put exactly five in each month. Equivalently, $\lceil61/12\rceil=6$.''')
q('F','LN11 | Pairing pigeonholes',r'''What is the smallest number of distinct integers selected from $\{1,2,\ldots,40\}$ that guarantees two selected integers sum to $41$? Describe the pigeonholes and an example showing sharpness.''',
r'''Partition the set into twenty pairs $\{1,40\},\{2,39\},\ldots,\{20,21\}$. Selecting $21$ numbers forces both members of some pair to be selected, giving sum $41$. Selecting only $20$ need not work: $\{1,2,\ldots,20\}$ has no pair with sum $41$. Thus the exact threshold is $21$.''')

# Free response: level 4.
q('F','LN11 | Combinations with spacing',r'''How many three-element subsets of $\{1,2,\ldots,9\}$ contain no consecutive integers? Describe a transformation that turns this into an ordinary combination count.''',
r'''Write the subset uniquely as $a_1<a_2<a_3$, with $a_{i+1}\ge a_i+2$. Set $b_1=a_1$, $b_2=a_2-1$, and $b_3=a_3-2$. Then $1\le b_1<b_2<b_3\le7$. Conversely, from such a triple recover $(a_1,a_2,a_3)=(b_1,b_2+1,b_3+2)$, so no choices are lost or repeated. The count is therefore $\binom73=35$.''')
q('F','LN11 | Surjections by inclusion-exclusion',r'''Count the surjections from a five-element set onto a three-element set. Explain each term in your calculation.''',
r'''Start with all $3^5$ functions. For each of the three codomain elements, there are $2^5$ functions omitting it, so subtract $3\cdot2^5$. A function omitting two specified elements has only one available output, and has been subtracted twice; add these $\binom32 1^5$ cases back. Omitting all three is impossible for a nonempty domain. The result is
$$3^5-3\cdot2^5+3\cdot1^5=243-96+3=150.$$''')
q('F','LN11 | Preserving versus fixing a subset',r'''Let $X$ have eight elements and $S\subseteq X$ have three elements. Count permutations $p:X\to X$ satisfying (a) $p(S)=S$; (b) $p(s)=s$ for every $s\in S$.''',
r'''(a) Setwise preservation allows any permutation inside $S$ and independently any permutation of its five-element complement, giving $3!5!=720$.

(b) Pointwise fixing leaves no choice on $S$, while the complement can still be permuted arbitrarily. The count is $5!=120$. The distinction is whether the three points may move among themselves.''')
q('F','LN11 | Binomial theorem with signs',r'''Find the coefficient of $x^3$ in $(2x-3)^5$ and the constant term of this polynomial.''',
r'''To obtain $x^3$, choose $2x$ in three factors and $-3$ in the other two. Its coefficient is
$$\binom53 2^3(-3)^2=10\cdot8\cdot9=720.$$
The constant term chooses $-3$ from every factor and is $(-3)^5=-243$. Keeping the sign inside the power prevents a sign error.''')
q('F','LN11 | Counting divisibility unions',r'''How many integers in $\{1,2,\ldots,180\}$ are divisible by at least one of $2,3,5$? How many by none of them?''',
r'''The separate counts are $90,60,36$. Pairwise intersections are multiples of $6,10,15$, with counts $30,18,12$, and the triple intersection consists of multiples of $30$, with count $6$. Hence
$$90+60+36-30-18-12+6=132$$
integers are divisible by at least one. The complement has $180-132=48$ integers. Each floor division is exact for this endpoint.''')
q('F','LN11 | Boundedness and finiteness',r'''Classify each set as finite or infinite, and say whether it is bounded above and below in $\mathbb R$: $\{n\in\mathbb N\mid n\le12\}$, $\mathbb Z_{\le0}$, and $\{1/n\mid n\ge1\}$. Explain briefly why the bounded-discrete-set corollary does not make the last set finite.''',
r'''The first set has $13$ members and is bounded below by $0$ and above by $12$. The nonpositive integers are infinite and bounded above by $0$, but have no lower bound. The reciprocals are infinite and bounded below by $0$ and above by $1$.

The corollary applies to a bounded subset of $\mathbb Z$ (or an above-bounded subset of $\mathbb N$). The reciprocal set is not a subset of either discrete number set; infinitely many distinct real values can fit inside a bounded interval.''')
q('F','LN10 | Explicit infinite bijections',r'''Give an explicit bijection $b:\mathbb Z\to\mathbb N$ that sends $0,1,-1,2,-2,3,-3$ to $0,1,2,3,4,5,6$, respectively. Give its inverse formula and use it to find the preimage of $17$. Does this explicit construction require the Dichotomy axiom? State what that axiom asserts.''',
r'''The required formula is
$$b(z)=\begin{cases}2z-1&z>0,\\-2z&z\le0.\end{cases}$$
Positive integers supply the odd natural outputs; nonpositive integers supply the even ones, including zero. Thus
$$b^{-1}(n)=\begin{cases}(n+1)/2&n\text{ odd},\\-n/2&n\text{ even}.\end{cases}$$
These two rules undo each other on both parity classes. Since $17$ is odd, its preimage is $9$.

This explicit construction does not require Dichotomy. That axiom says any two sets have comparable cardinalities: $|A|\le|B|$ or $|B|\le|A|$, meaning an injection exists in at least one direction. Comparability alone does not assert equal cardinality or supply a particular bijection.''')
q('F','LN10 + LN11 | Idempotent maps',r'''A function $p:X\to X$ is called idempotent when $p\circ p=p$. Count the idempotent functions on a three-element set $X$. Hint: classify them by the size of their range.''',
r'''If $y=p(x)$ is in the range, then $p(y)=p(p(x))=p(x)=y$; every range element is fixed. Conversely, choose a nonempty range $R$, fix each point of $R$, and send each remaining point to any member of $R$. This gives all idempotents exactly once. For a three-element set, the count is
$$\binom31 1^2+\binom32 2^1+\binom33 3^0=3+6+1=10.$$
The range cannot be empty because the domain is nonempty.''')
q('F','PS07 | Walk, path, circuit, cycle',r'''Let $G$ have vertex set $\{0,1,2,3\}$ and edges $\{0,1\},\{1,2\},\{2,0\},\{2,3\}$. For each sequence, decide whether it gives a walk; if so, give its length and say whether it is a path: $(0,1,2,3)$, $(0,2,0,1)$, $(0,3)$. Also classify the map $C_3\to G$ taking $i$ to $i$ for $i=0,1,2$.''',
r'''The first sequence uses three edges and has no repeated vertex, so it is a length-three path and hence a walk. The second also uses three valid edges, so it is a length-three walk, but vertex $0$ repeats and it is not a path. The third fails because $\{0,3\}$ is not an edge.

The $C_3$ map preserves the three edges $\{0,1\},\{1,2\},\{2,0\}$ and is injective. It is therefore a cycle of length three and, in particular, a circuit.''')
q('F','PS07 | Constructing a graph map',r'''Give a graph homomorphism $f:P_4\to P_2$ whose image contains every vertex of $P_2$. List its five values in order. Is it a monomorphism?''',
r'''Use the vertex sequence $(0,1,2,1,0)$, so $f(0)=0,f(1)=1,f(2)=2,f(3)=1,f(4)=0$. Each consecutive pair is either $\{0,1\}$ or $\{1,2\}$, an edge of $P_2$, and all three target vertices occur. It is not a monomorphism because $f(0)=f(4)$ and $f(1)=f(3)$ repeat values. Thus it is a surjective vertex homomorphism but not a path in $P_2$.''')
q('F','PS07 | Counting cycle homomorphisms',r'''How many graph homomorphisms $C_4\to K_2$ are there? How many of them are monomorphisms?''',
r'''Choose the image of vertex $0$ in two ways. Every later image is forced to alternate, and the closing edge works because the cycle length is even. The two value lists are $(0,1,0,1)$ and $(1,0,1,0)$. Thus there are two homomorphisms. Neither is injective: four source vertices cannot inject into two target vertices. The monomorphism count is zero.''')
q('F','PS07 + LN11 | Counting paths',r'''Let $K_5$ be the complete graph on five vertices, and fix a starting vertex $v$. How many paths of length three start at $v$? Count vertex maps $P_3\hookrightarrow K_5$, so different vertex sequences are counted separately.''',
r'''A path must use four distinct vertices. Starting at $v$, choose the next vertex in $4$ ways, the next in $3$, and the last in $2$. Completeness guarantees all consecutive pairs are edges. The count is $4\cdot3\cdot2=24$. There is no division by reversal because the starting vertex is fixed and the question counts maps.''')

# Free response: level 5.
q('F','PS07 | Cofinite subsets',r'''Give two different explicit infinite families of distinct cofinite subsets of $\mathbb N$: one whose complements are singletons and one whose complements have sizes $0,1,2,\ldots$. State the complement of the $n$th member of each family.''',
r'''For the first family, use $A_n=\mathbb N\setminus\{n\}$ for $n\in\mathbb N$, so $\mathbb N\setminus A_n=\{n\}$. Distinct indices omit different points.

For the second, use $B_n=\{m\in\mathbb N\mid m\ge n\}$, so $\mathbb N\setminus B_n=\{0,1,\ldots,n-1\}=n$. At $n=0$, this complement is empty. The complements have different finite sizes, so the family members are distinct and cofinite.''')
q('F','LN10 + LN11 | Relations versus functions',r'''For a two-element set $X$, count (a) all relations $R\subseteq X\times X$, (b) all functions $X\to X$, (c) all injections $X\to X$, and (d) all surjections $X\to X$. Explain why the counts differ.''',
r'''The product $X\times X$ has four pairs, so an arbitrary relation chooses any subset of those pairs: $2^4=16$. A function independently picks one output per input, giving $2^2=4$. Injections must use two distinct outputs, giving $2!=2$. On a finite two-element set, surjections are exactly the bijections, so there are also $2$ surjections. General relations need not supply exactly one output per input, which explains their larger count.''')
q('F','LN11 | Recovering a cardinality',r'''A finite set $X$ satisfies $\#\mathcal P(\mathcal P(X))=65536$. Find $\#X$ and the number of permutations of $X$.''',
r'''Let $n=\#X$. The equation is $2^{2^n}=65536=2^{16}$, so $2^n=16=2^4$ and $n=4$. Therefore $X$ has $4!=24$ permutations. There are two successive power-set operations, so two exponent comparisons are needed.''')
q('F','LN11 | Partitions into three blocks',r'''How many partitions of a six-element set into exactly three nonempty blocks are there? First count onto functions to three labeled outputs, then account for the fact that the blocks of a partition have no labels.''',
r'''An onto function to $\{0,1,2\}$ assigns each element to one of three nonempty labeled fibers. Inclusion-exclusion gives
$$3^6-3\cdot2^6+3\cdot1^6=729-192+3=540.$$
Each partition into three nonempty blocks produces exactly $3!=6$ such functions by labeling its three distinct blocks. Thus the desired count is $540/6=90$. Nonemptiness is what ensures three actual blocks exist to label.''')
q('F','LN10 | Counterexamples for composites',r'''Construct explicit functions on finite nonempty sets showing that a bijective composite $g\circ f:A\to C$ need not make $f$ surjective or $g$ injective. Then give a separate example showing $g\circ f\ne f\circ g$ even when both are well typed.''',
r'''For the first request, take $A=C=\{0\}$, $B=\{0,1\}$, $f(0)=0$, and $g(0)=g(1)=0$. Then $g\circ f$ is the identity on a singleton, but $f$ misses $1$ and $g$ identifies its two inputs.

For noncommutativity, use maps on $\{0,1\}$: let $u$ swap $0$ and $1$, and let $v$ be constantly $0$. The composite $u\circ v$ is constantly $1$, while $v\circ u$ is constantly $0$. Their domains and codomains agree but their values do not.''')
q('F','LN09 | Finding a Regularity witness',r'''Let $X=\{1,2,\{2\}\}$, using the set-theoretic natural numbers. Find every $y\in X$ for which $X\cap y=\varnothing$. Show the three intersections explicitly.''',
r'''Recall $1=\{0\}$ and $2=\{0,1\}$. None of the three elements of $X$ is $0$, but $1$ and $2$ are elements of $X$. Consequently
$$X\cap1=\varnothing,\qquad X\cap2=\{1\},\qquad X\cap\{2\}=\{2\}.$$
Only $y=1$ is disjoint from $X$, so it is the unique Regularity witness in this example. An element being a member of $X$ does not by itself mean it intersects $X$.''')
q('F','LN10 | Repairing a definition',r'''A proposed definition is $\lceil r\rceil=\sup\{m\in\mathbb Z\mid r\le m\}$. Identify the problem and give a corrected definition using $\inf$. Evaluate it at $r=-5/2$.''',
r'''The integer set $\{m\in\mathbb Z\mid r\le m\}$ is unbounded above, so it has no real supremum. The desired value is its least member, not an upper bound. The corrected formula is
$$\lceil r\rceil=\inf\{m\in\mathbb Z\mid r\le m\}.$$
For $r=-5/2$, the admissible integers are $-2,-1,0,1,\ldots$, whose least member is $-2$.''')
q('F','PS07 | Deleting a repeated segment',r'''A walk has value sequence $(a,b,c,d,b,e,f)$, with $a,b,c,d,e,f$ distinct. Delete the segment between the two occurrences of $b$ using indices $i=1,j=4$. Give the new sequence, its length, the index map $q$, and the shortened walk's endpoints.''',
r'''The original walk has length $k=6$. The repeated indices differ by $j-i=3$, so the new length is $\ell=k-j+i=3$. Keep the first $b$ and jump to the point after its repeated occurrence, obtaining $(a,b,e,f)$. The new index map is
$$q:\{0,1,2,3\}\to\{0,1,\ldots,6\},\qquad q(0)=0,\ q(1)=1,\ q(2)=5,\ q(3)=6.$$
Although $q$ jumps from $1$ to $5$, the new edge is valid: writing $w$ for the old walk, $w(1)=w(4)=b$, and the old edge from index $4$ to index $5$ joins $b$ to $e$. The endpoints stay $a$ and $f$.''')
q('F','PS07 + LN11 | Counting graph homomorphisms',r'''Count graph homomorphisms (a) $K_3\to K_4$ and (b) $P_3\to K_3$. In (b), also count monomorphisms. The graph $K_m$ is complete and loopless on $m$ vertices.''',
r'''(a) Every two vertices of $K_3$ are adjacent, so their images must be different. Choose three distinct vertices of $K_4$ in order: $4\cdot3\cdot2=24$ homomorphisms.

(b) The four vertices of $P_3$ are ordered along the path. Choose the first image in $3$ ways; each subsequent image may be either target vertex different from the preceding image. This gives $3\cdot2^3=24$ homomorphisms. There are no monomorphisms, because four distinct source vertices cannot inject into three target vertices.''')
q('F','PS07 + LN11 | Counting labeled graphs',r'''On one fixed six-element vertex set, count (a) simple graphs with exactly five edges; (b) such graphs that contain three specified distinct edges and avoid two other specified distinct edges. Assume all five specified edges are distinct possible edges.''',
r'''There are $\binom62=15$ possible edges. For (a), choose any five, giving $\binom{15}{5}=3003$ graphs. For (b), three edges are already included and two are forbidden, leaving $15-3-2=10$ undecided edges. Choose two of those to reach five edges in total, giving $\binom{10}{2}=45$. The vertices are fixed and labeled, so no quotient by graph symmetries is taken.''')
q('F','PS07 | A family of path and cycle maps',r'''For $n\in\mathbb N$, give the number of homomorphisms $P_n\to K_2$ and the number that are monomorphisms. For $n\ge3$, give the number of homomorphisms $C_n\to K_2$ as a function of the parity of $n$.''',
r'''There are two homomorphisms $P_n\to K_2$ for every $n\ge0$: choose the image of $0$, and every subsequent value must alternate. For $n=0$ and $n=1$, both maps are injective. For $n\ge2$, the domain has at least three vertices, so no map into two vertices is injective.

For a cycle, the same alternating rule must also preserve the closing edge. That works for even $n$ and fails for odd $n$. Thus the cycle homomorphism count is $2$ for even $n$ and $0$ for odd $n$.''')
q('F','LN11 + PS07 | Sharp triple threshold',r'''Let
$$S=\{1,2,3,4,5,6,7,8,15,19,23,27\}.$$
Find the smallest integer $t$ such that every $t$-element subset of $S$ contains three distinct elements summing to $30$. Give a partition useful for the guarantee and a subset of size $t-1$ showing sharpness. A concise counting explanation suffices.''',
r'''Partition $S$ into the four disjoint triples
$$\{1,2,27\},\quad\{3,4,23\},\quad\{5,6,19\},\quad\{7,8,15\}.$$
Every triple sums to $30$. A subset avoiding all four complete triples can contain at most two elements per triple, hence at most $8$ elements. Thus every $9$-element subset contains a complete triple and works. For sharpness, the subset $\{1,2,3,4,5,6,7,8\}$ has size $8$ and its largest three-element sum is $8+7+6=21<30$. Therefore $t=9$.''')
