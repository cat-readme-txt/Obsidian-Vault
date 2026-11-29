from pathlib import Path
import json
import math
import re

BANK = []

def q(kind, topic, prompt, solution, options=None, answer=None):
    n = 1 + sum(x['kind'] == kind for x in BANK)
    record = dict(id=f'{kind}{n:02}', kind=kind, level=(n-1)//12+1,
                  topic=topic, prompt=prompt.strip(), solution=solution.strip())
    if options is not None:
        assert len(options) == 4 and answer in range(4)
        record.update(options=options, answer=answer)
    BANK.append(record)

# Multiple choice: level 1.
q('M','LN08 | Empty sets',r'''Which statement holds for every set $A$?''',
  r'''**C.** By definition, $\varnothing\subseteq A$ means $\forall x(x\in\varnothing\Rightarrow x\in A)$. Each antecedent is false, so the implication is true. In contrast, $\varnothing\in A$ requires $A$ to contain a particular element; $A=\varnothing$ refutes it. The same example refutes A and D.''',
  [r'$\varnothing\in A$',r'$A\in\varnothing$',r'$\varnothing\subseteq A$',r'$\{\varnothing\}\subseteq A$'],2)
q('M','LN08 | Nested sets',r'''Let $A=\{\varnothing,\{\varnothing\},\{\varnothing,\{\varnothing\}\}\}$. What is $\#A$?''',
  r'''**C.** The three displayed elements have respectively zero, one, and two elements, so they are distinct. Counting elements of $A$, rather than symbols or elements inside its elements, gives $3$.''',
  ['$1$','$2$','$3$','$4$'],2)
q('M','LN08 | Elementhood',r'''Let $A=\{\{0\},\{2\}\}$. Which statement is true?''',
  r'''**B.** The set $\{0\}$ is one of the two elements explicitly listed in $A$. The empty set $0$ is not a listed element; $2=\{0,1\}$ is neither of the two listed singletons. The set $\{0,2\}$ has two elements, so it is not one of those singletons either.''',
  [r'$0\in A$',r'$\{0\}\in A$',r'$2\in A$',r'$\{0,2\}\in A$'],1)
q('M','LN08 | Unary union',r'''If $\mathcal A=\{\{0,2\},\{2,4\},\varnothing\}$, what is $\bigcup\mathcal A$?''',
  r'''**A.** An object belongs to $\bigcup\mathcal A$ exactly when it belongs to at least one member of $\mathcal A$. The empty member contributes nothing, and duplicate occurrences of $2$ do not create extra elements.''',
  [r'$\{0,2,4\}$',r'$\{\{0,2\},\{2,4\}\}$',r'$\{2\}$',r'$\varnothing$'],0)
q('M','LN08 | Extensionality',r'''Which axiom directly lets us conclude $A=B$ after proving $\forall x(x\in A\Leftrightarrow x\in B)$?''',
  r'''**B.** Extensionality states that two sets are equal exactly when they have the same elements. Pairing, Union, and Power assert the existence of particular sets; they do not supply this equality criterion.''',
  ['Pairing','Extensionality','Union','Power'],1)
q('M','LN08 | Separation',r'''Which collection is directly guaranteed to be a set by applying Separation to a known set $A$? Here $\varphi$ is a formula with the displayed free variable, with any other parameters fixed.''',
  r'''**D.** Separation filters a previously existing set: $\{x\in A\mid\varphi(x)\}$. Unrestricted comprehension does not follow from this axiom. The other choices omit the required ambient bound.''',
  [r'$\{x\mid\varphi(x)\}$ for every formula',r'$\{x\mid x=x\}$',r'$\{x\mid x\notin x\}$',r'$\{x\in A\mid\varphi(x)\}$'],3)
q('M','LN08 | Power sets',r'''What is $\mathcal P(\varnothing)$?''',
  r'''**B.** The empty set has exactly one subset, namely itself. Thus its power set contains one element, $\varnothing$, rather than containing no elements.''',
  [r'$\varnothing$',r'$\{\varnothing\}$',r'$\{\{\varnothing\}\}$',r'$\{\varnothing,\{\varnothing\}\}$'],1)
q('M','LN09 | Set-theoretic naturals',r'''With $0=\varnothing$ and $s(x)=x\cup\{x\}$, what is $s(2)$?''',
  r'''**A.** Since $2=\{0,1\}$, its successor is $2\cup\{2\}=\{0,1,2\}=3$. It is essential to add $2$ as one new element.''',
  [r'$\{0,1,2\}$',r'$\{2\}$',r'$\{0,1\}$',r'$\{\{0,1,2\}\}$'],0)
q('M','LN09 | Membership versus inclusion',r'''For the set-theoretic natural numbers, which statement is false?''',
  r'''**D.** The number $4$ is $\{0,1,2,3\}$, so $2\in4$ and $2=\{0,1\}\subseteq4$. Every set is a subset of itself. But $4\notin4$, both by the displayed roster and by Regularity.''',
  [r'$2\in4$',r'$2\subseteq4$',r'$4\subseteq4$',r'$4\in4$'],3)
q('M','LN10 | Functions',r'''Which relation is a function from $\{0,1\}$ to $\{a,b\}$, where $a\ne b$?''',
  r'''**C.** Each input must occur with exactly one output in the codomain. C gives both inputs the single output $a$, which is allowed. A omits input $1$; B gives $0$ two outputs and omits $1$; D omits $0$.''',
  [r'$\{(0,a)\}$',r'$\{(0,a),(0,b)\}$',r'$\{(0,a),(1,a)\}$',r'$\{(1,b)\}$'],2)
q('M','LN10 | Range',r'''For every function $f:X\to Y$, which statement must hold?''',
  r'''**A.** Every actual output is an element of the declared codomain, so $\operatorname{ran}(f)\subseteq Y$. Equality need not hold unless $f$ is surjective. There is no general requirement that outputs lie in $X$.''',
  [r'$\operatorname{ran}(f)\subseteq Y$',r'$\operatorname{ran}(f)=Y$',r'$Y\subseteq\operatorname{ran}(f)$',r'$\operatorname{ran}(f)\subseteq X$'],0)
q('M','LN10 | Identity',r'''Which equation holds for every function $f:X\to Y$?''',
  r'''**D.** Both displayed compositions are well typed, with domain $X$ and codomain $Y$. At every $x\in X$, they produce $f(x)$. The alternatives either confuse identity maps on different sets or assert a property not possessed by arbitrary functions.''',
  [r'$f=\operatorname{id}_X$',r'$f\circ f=f$ for every $f$',r'$\operatorname{id}_X=\operatorname{id}_Y$',r'$\operatorname{id}_Y\circ f=f=f\circ\operatorname{id}_X$'],3)

# Multiple choice: level 2.
q('M','LN10 | Ordered pairs',r'''Under $(a,b)=\{\{a\},\{a,b\}\}$, what is $(a,a)$?''',
  r'''**B.** Both would-be members become $\{a\}$, and a set lists a repeated member only once. Hence $(a,a)=\{\{a\}\}$.''',
  [r'$\{a\}$',r'$\{\{a\}\}$',r'$\{\varnothing,\{a\}\}$',r'$\varnothing$'],1)
q('M','LN10 | Cartesian products',r'''Which identity holds for all sets $A,B,C$?''',
  r'''**C.** A pair belongs to the left side exactly when its first coordinate is in $A$ and its second is in $B$ or $C$, which is precisely membership in the right side. Coordinate order prevents the other proposed identities in general.''',
  [r'$A\times B=B\times A$',r'$A\times\varnothing=A$',r'$A\times(B\cup C)=(A\times B)\cup(A\times C)$',r'$A\times B=A\cup B$'],2)
q('M','LN10 | Empty functions',r'''How many functions $\varnothing\to\varnothing$ exist?''',
  r'''**B.** The only subset of $\varnothing\times\varnothing=\varnothing$ is the empty relation. Its requirement of one output for each input is vacuously satisfied. Thus there is exactly one function; it is also bijective.''',
  ['$0$','$1$','$2$','Infinitely many'],1)
q('M','LN10 | Empty functions',r'''For $B\ne\varnothing$, the unique function $f:\varnothing\to B$ is:''',
  r'''**A.** Injectivity quantifies over pairs of inputs, and there are none, so it holds vacuously. Every $b\in B$ lacks a preimage, so surjectivity fails.''',
  ['Injective but not surjective','Surjective but not injective','Bijective','Neither injective nor surjective'],0)
q('M','LN10 | Injections',r'''For $\mathbb N=\{0,1,2,\ldots\}$, classify $f:\mathbb N\to\mathbb N$ given by $f(n)=n^2$.''',
  r'''**C.** Squaring is strictly increasing on nonnegative integers, so distinct inputs have distinct squares. The codomain element $2$ is not a square, so $f$ is not surjective.''',
  ['Bijective','Surjective but not injective','Injective but not surjective','Neither'],2)
q('M','LN10 | Floor function',r'''Classify $f:\mathbb R\to\mathbb Z$ given by $f(x)=\lfloor x\rfloor$.''',
  r'''**D.** Every integer $m$ is hit by the input $m$. However, $\lfloor0\rfloor=\lfloor1/2\rfloor=0$ although the inputs differ, so injectivity fails.''',
  ['Injective but not surjective','Bijective','Neither','Surjective but not injective'],3)
q('M','LN10 | Typed functions',r'''Let $f:\mathbb N\to\mathbb N$ and $g:\mathbb N\to\mathbb Z$ both send $n$ to $n$. Using the lecture convention that a function includes its declared codomain, which is correct?''',
  r'''**B.** Their domains and value rules agree, but their codomains differ, so they are different typed functions. The function $f$ is surjective and $g$ misses every negative integer.''',
  [r'$f=g$ because their formulas agree',r'$f\ne g$ because their codomains differ',r'$g$ is surjective',r'$f$ is not injective'],1)
q('M','LN09 | Algebraic structures',r'''Why is $(\mathbb N,+)$ not a group?''',
  r'''**A.** For example, there is no $n\in\mathbb N$ with $1+n=0$. Addition does have an identity, is associative, and is closed on $\mathbb N$; the missing requirement is an additive inverse for each element.''',
  [r'Some elements have no additive inverse in $\mathbb N$','Addition has no identity','Addition is not associative','Addition is not closed'],0)
q('M','LN09 | Algebraic structures',r'''Which set with the displayed operation is a group?''',
  r'''**D.** Nonzero rationals are closed under multiplication, multiplication is associative, $1$ is an identity, and each nonzero rational $q$ has a nonzero rational inverse $1/q$. Zero prevents $\mathbb Q$ under multiplication from being a group; the other options lack inverses.''',
  [r'$(\mathbb N,+)$',r'$(\mathbb Z,\cdot)$',r'$(\mathbb Q,\cdot)$',r'$(\mathbb Q\setminus\{0\},\cdot)$'],3)
q('M','LN09 | Cancellation',r'''Which extra hypothesis makes $xz=yz\Rightarrow x=y$ valid for natural numbers?''',
  r'''**C.** Multiplicative cancellation requires $z\ne0$. If $z=0$, both products are zero regardless of $x,y$; for instance, $1\cdot0=2\cdot0$ does not imply $1=2$.''',
  [r'$x\ne0$',r'$y\ne0$',r'$z\ne0$','No extra hypothesis is needed'],2)
q('M','LN10 | Composition',r'''Let $f:\mathbb Z\to\mathbb Z$, $f(n)=n+1$, and $g:\mathbb Z\to\mathbb Z$, $g(n)=2n$. What is $(g\circ f)(n)$?''',
  r'''**B.** Apply $f$ first: $g(f(n))=g(n+1)=2(n+1)=2n+2$. The expression $2n+1$ instead describes $f\circ g$.''',
  ['$2n+1$','$2n+2$','$3n+1$','$n+2$'],1)
q('M','LN10 | Relative cardinality',r'''What does $|A|\le |B|$ mean by definition in the notes?''',
  r'''**A.** The definition is existence of an injection from $A$ into $B$. Inclusion implies this comparison but is not necessary: distinct singleton sets have the same size without either being a subset of the other.''',
  [r'There exists an injection $A\to B$',r'$A\subseteq B$',r'There exists a bijection $A\to B$',r'Every function $A\to B$ is injective'],0)

# Multiple choice: level 3.
q('M','LN10 | Composition implications',r'''If $f:A\to B$ and $g:B\to C$ satisfy that $g\circ f$ is injective, what must follow?''',
  r'''**C.** If $f(a)=f(a')$, applying $g$ gives $(g\circ f)(a)=(g\circ f)(a')$, so $a=a'$. Thus $f$ is injective. The map $g$ may identify points outside $f(A)$, and neither map need be surjective.''',
  ['$g$ is injective','$f$ is surjective','$f$ is injective','$g$ is surjective'],2)
q('M','LN10 | Composition implications',r'''If $g\circ f:A\to C$ is surjective, what must follow?''',
  r'''**D.** Every $c\in C$ equals $g(f(a))$ for some $a$, so $f(a)\in B$ is a preimage of $c$ under $g$. Hence $g$ is surjective. Surjectivity of $f$ onto all of $B$ is not forced.''',
  ['$f$ is surjective','$f$ is injective','$g$ is injective','$g$ is surjective'],3)
q('M','LN10 | Left inverses',r'''If $g:B\to A$ and $g\circ f=\operatorname{id}_A$, which pair of conclusions follows?''',
  r'''**B.** Equal $f$-outputs become equal inputs after applying $g$, so $f$ is injective. Also every $a\in A$ is $g(f(a))$, so $g$ is surjective. These arguments also work for empty sets when the functions exist.''',
  ['$f$ surjective; $g$ injective','$f$ injective; $g$ surjective','Both functions bijective','Neither property is forced'],1)
q('M','LN10 | Right inverses',r'''If $h:B\to A$ and $f\circ h=\operatorname{id}_B$, which pair of conclusions follows?''',
  r'''**A.** Each $b$ has $h(b)$ as an $f$-preimage, so $f$ is surjective. If $h(b)=h(b')$, apply $f$ to obtain $b=b'$, so $h$ is injective.''',
  ['$f$ surjective; $h$ injective','$f$ injective; $h$ surjective','Both functions bijective','Neither property is forced'],0)
q('M','LN10 | Infinite cardinality',r'''Let $E=\{2n\mid n\in\mathbb N\}$. Which statement is correct?''',
  r'''**D.** The function $n\mapsto2n$ is an injection onto $E$ and is surjective onto $E$ by its definition, so $|E|=|\mathbb N|$. Nevertheless, $1\notin E$, so $E$ is a proper subset. Proper inclusion does not force smaller infinite cardinality.''',
  [r'$E=\mathbb N$',r'$|E|<|\mathbb N|$',r'$|E|>|\mathbb N|$',r'$E\subsetneq\mathbb N$ and $|E|=|\mathbb N|$'],3)
q('M','LN10 | Cantor-Schroder-Bernstein',r'''If there are injections $A\to B$ and $B\to A$, which conclusion is justified?''',
  r'''**B.** Cantor-Schroder-Bernstein gives a bijection between $A$ and $B$. It does not say the sets are equal or finite, and the particular injections supplied need not themselves be surjective.''',
  ['$A=B$','$|A|=|B|$','Both sets are finite','Both given injections are surjective'],1)
q('M','LN11 | Finite sets',r'''Let $A$ be finite and $f:A\to A$ injective. Which statement must be true?''',
  r'''**C.** An injection on a finite set uses $\#A$ distinct outputs inside a set of that same size, so it hits them all and is bijective. The result fails without finiteness: $n\mapsto n+1$ on $\mathbb N$ misses $0$.''',
  [r'$f=\operatorname{id}_A$','$f$ has a fixed point','$f$ is bijective',r'$A=\varnothing$'],2)
q('M','LN11 | Characteristic functions',r'''If $X$ is finite with $\#X=5$, how many functions $X\to\{0,1\}$ are there?''',
  r'''**A.** Each of the five inputs independently chooses one of two outputs, giving $2^5=32$. Equivalently, each such function specifies the subset of inputs that map to $1$.''',
  ['$32$','$10$','$25$','$120$'],0)
q('M','LN11 | Counting functions',r'''How many functions are there from a four-element set to a three-element set?''',
  r'''**D.** There are three independent output choices for each of four inputs, so the number is $3^4=81$. Repeated outputs are allowed.''',
  ['$12$','$64$','$24$','$81$'],3)
q('M','LN11 | Counting injections',r'''How many injections are there from a three-element set into a five-element set?''',
  r'''**B.** The first input has $5$ output choices, the second must avoid that output and has $4$, and the third has $3$. The product is $5\cdot4\cdot3=60$.''',
  ['$10$','$60$','$125$','$15$'],1)
q('M','LN11 | Counting surjections',r'''How many surjections are there from a three-element set onto a two-element set?''',
  r'''**C.** There are $2^3=8$ functions. Exactly two are not surjective, the two constant functions. Therefore there are $8-2=6$ surjections.''',
  ['$8$','$4$','$6$','$2$'],2)
q('M','LN11 | Pigeonhole principle',r'''Seventeen objects are placed in four boxes. What is the largest integer $t$ such that some box is guaranteed to contain at least $t$ objects?''',
  r'''**A.** The generalized pigeonhole principle gives $\lceil17/4\rceil=5$. This is sharp because a distribution of $5,4,4,4$ has no box with six objects.''',
  ['$5$','$4$','$6$','$8$'],0)

# Multiple choice: level 4.
q('M','LN11 | Iterated power sets',r'''If $\#A=3$, what is $\#\mathcal P(\mathcal P(A))$?''',
  r'''**D.** First $\#\mathcal P(A)=2^3=8$. Applying the power-set counting formula again gives $2^8=256$, not $2^{3\cdot2}$.''',
  ['$6$','$64$','$16$','$256$'],3)
q('M','LN11 | Inclusion-exclusion',r'''In a group of $50$ people, $28$ take course A, $24$ take course B, and $10$ take both. How many take neither?''',
  r'''**B.** The union has $28+24-10=42$ people. Its complement in the group therefore has $50-42=8$ people.''',
  ['$2$','$8$','$18$','$12$'],1)
q('M','LN11 | Combinations with restrictions',r'''A committee of four is chosen from ten people. Two specified people must be on it and a third specified person must not be on it. How many committees are possible?''',
  r'''**C.** After fixing the two required people and removing the forbidden person, choose the remaining two members from the other seven: $\binom72=21$. Committee order does not matter.''',
  ['$42$','$35$','$21$','$28$'],2)
q('M','LN11 | Binomial coefficients',r'''What is the coefficient of $x^2$ in $(1+3x)^4$?''',
  r'''**A.** Choose the $3x$ term from two of the four factors and the $1$ term from the other two. The coefficient is $\binom42 3^2=6\cdot9=54$.''',
  ['$54$','$36$','$18$','$81$'],0)
q('M','LN11 | Binomial identities',r'''For an integer $n\ge1$, what is $\sum_{k=0}^{n}(-1)^k\binom nk$?''',
  r'''**B.** The binomial theorem with $x=1,y=-1$ gives $(1-1)^n=0$ when $n\ge1$. The condition excludes $n=0$, for which the sum is $1$.''',
  ['$1$','$0$','$2^n$','$(-1)^n$'],1)
q('M','LN11 | Proper finite subsets',r'''Let $A\subseteq B$, where $B$ is finite. Which statement is necessarily true?''',
  r'''**D.** A proper subset of a finite set has strictly fewer elements. Thus equal finite cardinalities together with inclusion force equality. Inclusion alone does not imply equal cardinalities.''',
  ['$A=B$','$|A|=|B|$',r'$A\subsetneq B$',r'$\#A=\#B$ implies $A=B$'],3)
q('M','PS07 | Path graphs',r'''How many vertices and edges does $P_7$ have under the handout definition?''',
  r'''**C.** Its vertices are $0,1,\ldots,7$, which gives eight vertices. Its edges are $\{i,i+1\}$ for $0\le i<7$, which gives seven edges. The subscript denotes length.''',
  ['7 vertices, 7 edges','7 vertices, 6 edges','8 vertices, 7 edges','8 vertices, 8 edges'],2)
q('M','PS07 | Walks and paths',r'''In the graph with vertices $\{0,1\}$ and sole edge $\{0,1\}$, the sequence $(0,1,0,1)$ determines:''',
  r'''**A.** Each consecutive pair is an edge, so this is a length-three walk. Its vertex map repeats both vertices, so it is not injective and hence is not a path.''',
  ['A walk of length 3 that is not a path','A path of length 3','A cycle of length 4','No walk'],0)
q('M','PS07 | Graph homomorphisms',r'''Let $K_2$ be the graph on $\{0,1\}$ with its sole possible edge. Which map is a homomorphism $C_6\to K_2$?''',
  r'''**B.** Alternating $0,1,0,1,0,1$ makes every consecutive cycle edge cross the edge of $K_2$; the closing edge $\{5,0\}$ also crosses it. A constant map collapses edges to a singleton, and the other choices have equal outputs on some adjacent vertices.''',
  [r'$f(i)=0$ for all $i$',r'$f(i)=0$ for even $i$, and $f(i)=1$ for odd $i$',r'$f(i)=0$ for $i<3$, and $f(i)=1$ otherwise',r'$f(0)=1$ and $f(i)=0$ for $i>0$'],1)
q('M','PS07 | Odd cycles',r'''How many graph homomorphisms $C_5\to K_2$ exist?''',
  r'''**D.** Once the image of vertex $0$ is chosen, adjacency forces the images to alternate. Vertex $4$ then has the same image as $0$, so the closing edge would map to a singleton instead of an edge. Neither starting choice works.''',
  ['$2$','$5$','$10$','$0$'],3)
q('M','PS07 | Loopless graphs',r'''A graph $G$ has at least one edge. Can a constant vertex map from $G$ into a simple loopless graph $H$ be a graph homomorphism?''',
  r'''**C.** Both endpoints of an edge of $G$ would map to the same vertex $h$, producing $\{h\}$ rather than a two-element edge. Such a set cannot belong to $E(H)$.''',
  ['Always','Only when $H$ has at least two vertices','Never','Only when $G$ has an odd number of vertices'],2)
q('M','PS07 + LN11 | Counting edges',r'''What is the maximum number of edges in a simple loopless graph with six vertices?''',
  r'''**A.** Each edge is a distinct two-element subset of the vertex set. There are $\binom62=15$ such subsets, all of which can occur together in the complete graph.''',
  ['$15$','$30$','$36$','$6$'],0)

# Multiple choice: level 5.
q('M','LN10 | Bijective composites',r'''Suppose $g\circ f:A\to C$ is bijective. Which is the strongest conclusion that always follows about the separate maps?''',
  r'''**B.** The injectivity of the composite forces $f$ to be injective, and its surjectivity forces $g$ to be surjective. For a counterexample to the stronger alternatives, take $A=C=\{0\}$, $B=\{0,1\}$, $f(0)=0$, and $g(0)=g(1)=0$. The composite is bijective while $f$ is not onto $B$ and $g$ is not injective.''',
  ['Both $f$ and $g$ are bijective','$f$ is injective and $g$ is surjective','$f$ is surjective and $g$ is injective','Both $f$ and $g$ are injective'],1)
q('M','LN10 | Empty-set exception',r'''Which injection has no left inverse?''',
  r'''**D.** The unique map $\varnothing\to\{0\}$ is injective, but a left inverse would have to be a function $\{0\}\to\varnothing$, which cannot exist. The identity maps have themselves as inverses, and the last nonempty-domain injection admits a left inverse by assigning unused codomain points arbitrarily to $0$.''',
  [r'$\operatorname{id}_{\varnothing}$',r'$\operatorname{id}_{\{0\}}$',r'$f:\{0\}\to\{0,1\}$ with $f(0)=0$',r'The unique function $\varnothing\to\{0\}$'],3)
q('M','LN10 + PS06 | Choice',r'''For a surjection $f:A\to B$, a right inverse is constructed by choosing one input from each nonempty fiber. Which theorem in the homework justifies all those choices at once for an arbitrary family of fibers?''',
  r'''**A.** The theorem on choice functions chooses one member from each nonempty fiber $f^{-1}(\{b\})$. Those choices define $h(b)$ with $f(h(b))=b$. Extensionality proves equality once membership is known; it does not perform these simultaneous choices.''',
  ['Existence of choice functions','Extensionality alone',r'Pascal\'s recurrence','The finite pigeonhole principle alone'],0)
q('M','LN08 | Power sets of unions',r'''For arbitrary sets $A,B$, when does $\mathcal P(A\cup B)=\mathcal P(A)\cup\mathcal P(B)$ hold?''',
  r'''**C.** If one set contains the other, both sides reduce to the larger power set. If neither contains the other, choose $a\in A\setminus B$ and $b\in B\setminus A$. Then $\{a,b\}$ is a subset of $A\cup B$ but is a subset of neither $A$ nor $B$, refuting equality.''',
  ['For all $A,B$',r'Exactly when $A\cap B=\varnothing$',r'Exactly when $A\subseteq B$ or $B\subseteq A$','Exactly when $A=B$'],2)
q('M','LN08 | Power sets of intersections',r'''Which identity holds for every pair of sets $A,B$?''',
  r'''**B.** An arbitrary set $S$ belongs to $\mathcal P(A\cap B)$ iff $S\subseteq A\cap B$, iff $S\subseteq A$ and $S\subseteq B$, iff $S\in\mathcal P(A)\cap\mathcal P(B)$. The other equalities fail, for example for suitable disjoint singleton sets.''',
  [r'$\mathcal P(A\cup B)=\mathcal P(A)\cup\mathcal P(B)$',r'$\mathcal P(A\cap B)=\mathcal P(A)\cap\mathcal P(B)$',r'$\mathcal P(A\setminus B)=\mathcal P(A)\setminus\mathcal P(B)$',r'$\mathcal P(A\triangle B)=\mathcal P(A)\triangle\mathcal P(B)$'],1)
q('M','PS06 + LN11 | Counting right inverses',r'''A surjection $f:A\to\{0,1,2\}$ has fibers of sizes $2,3,4$, respectively. How many right inverses does $f$ have?''',
  r'''**D.** A right inverse independently selects one preimage of each of the three outputs. The number of choices is $2\cdot3\cdot4=24$. Every such selection is automatically injective because different fibers are disjoint.''',
  ['$9$','$12$','$4^3$','$24$'],3)
q('M','PS06 + LN11 | Counting left inverses',r'''An injection $f:A\to B$ has $\#A=2$ and $\#B=5$. How many left inverses $g:B\to A$ does it have?''',
  r'''**C.** On the two points of $f(A)$, $g$ is forced by $g(f(a))=a$. Each of the other three points of $B$ may independently be sent to either of the two elements of $A$. Thus there are $2^3=8$ left inverses.''',
  ['$2$','$10$','$8$','$32$'],2)
q('M','LN11 | Permutations preserving a subset',r'''Let $S\subseteq X$, $\#X=7$, and $\#S=3$. How many permutations $p:X\to X$ satisfy $p(S)=S$?''',
  r'''**A.** Choose a permutation of $S$ in $3!$ ways and a permutation of its four-element complement in $4!$ ways. These choices are independent and uniquely determine $p$, giving $3!4!=144$.''',
  ['$144$','$35$','$5040$','$24$'],0)
q('M','LN11 | Infinite discrete sets',r'''Which statement is necessarily true?''',
  r'''**D.** If an infinite subset $S$ of $\mathbb N$ were bounded above by $u\in\mathbb N$, it would be contained in the finite set $\{0,\ldots,u\}$, a contradiction. Infinite real sets can be bounded, and infinite integer sets need not be bounded below.''',
  [r'Every infinite subset of $\mathbb R$ is unbounded',r'Every infinite subset of $\mathbb Z$ is unbounded above',r'Every bounded subset of $\mathbb R$ is finite',r'Every infinite subset of $\mathbb N$ is unbounded above'],3)
q('M','LN09 | Regularity',r'''Which configuration is forbidden by Regularity?''',
  r'''**B.** In a three-cycle of membership, each element of $\{a,b,c\}$ contains another member of that set, so it has no element disjoint from the set, contradicting Regularity. The other options occur among small well-founded sets; for example $a=0,b=1,c=2$ realizes C and D, and $a=0,b=1$ realizes A.''',
  [r'$a\in b$ and $a\subseteq b$',r'$a\in b$, $b\in c$, and $c\in a$',r'$a\in c$ and $b\in c$',r'$a\subseteq b$ and $b\subseteq c$'],1)
q('M','LN10 | Cardinal comparison versus equality',r'''On the collection of sets, define $A\mathrel{R}B$ iff $|A|\le|B|$. Why is $R$ not antisymmetric with respect to equality of sets?''',
  r'''**C.** Take $A=\{0\}$ and $B=\{1\}$. There are injections both ways, but $A\ne B$. Cantor-Schroder-Bernstein gives equality of cardinalities, not equality of sets. Reflexivity and transitivity of cardinal comparison still hold.''',
  ['Some set has no identity injection','Injections do not compose','Distinct sets can have equal cardinality','Cantor-Schroder-Bernstein fails for finite sets'],2)
q('M','PS06 + LN11 | Injective choice functions',r'''Let $\mathcal A=\{\{0,1\},\{1,2\},\{0,2\}\}$. How many injective choice functions $\tau:\mathcal A\to\{0,1,2\}$ exist, where $\tau(S)\in S$ for each $S\in\mathcal A$?''',
  r'''**A.** List outputs in the order $\{0,1\},\{1,2\},\{0,2\}$. If the first output is $0$, distinctness forces the remaining outputs to be $1,2$. If the first output is $1$, distinctness forces the remaining outputs to be $2,0$. Thus the only injective choices are $(0,1,2)$ and $(1,2,0)$. Without injectivity there would instead be $2^3=8$ choice functions.''',
  ['$2$','$6$','$8$','$3$'],0)
