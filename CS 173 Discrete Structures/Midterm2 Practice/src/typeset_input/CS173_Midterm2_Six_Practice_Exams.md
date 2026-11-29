---
title: "CS 173 Midterm 2"
subtitle: "Six mixed practice exams | questions only"
author: "CS 173 | Discrete Structures | Fall 2026"
date: "Practice bank prepared November 15, 2026"
lang: en-US
---

\newpage

# Instructions

Each paper contains 10 multiple-choice questions, 2 non-proof responses, and 3 proofs, matching the first practice midterm's section structure. Questions are drawn from the 180-question bank and retain their IDs for lookup in the worked-solutions booklet. Select exactly one option for each multiple-choice question. Use separate paper if more space is needed.

The papers cover Fall 2026 LN08-LN11 plus the uploaded PS07 graph definitions. P58-P60 are additional stretch exercises and are not included in these papers. An optional study budget is 75 minutes per paper; the official duration and marks have not been assumed. For a 100-point practice score, assign 2 points per M question, 10 per F question, and 20 per P question.

All mathematical conventions and source qualifications in the full bank apply here: $\mathbb N$ includes zero, functions include declared types, and graphs are finite, simple, undirected, and loopless. The missing LN12 note is not assumed.

\newpage

# Practice paper 1

Name: __________________________  Date: __________________

## Multiple choice

### M01 | Level 1 | LN08 | Empty sets

Which statement holds for every set $A$?

**A.** $\varnothing\in A$  
**B.** $A\in\varnothing$  
**C.** $\varnothing\subseteq A$  
**D.** $\{\varnothing\}\subseteq A$  

### M02 | Level 1 | LN08 | Nested sets

Let $A=\{\varnothing,\{\varnothing\},\{\varnothing,\{\varnothing\}\}\}$. What is $\#A$?

**A.** $1$  
**B.** $2$  
**C.** $3$  
**D.** $4$  

### M13 | Level 2 | LN10 | Ordered pairs

Under $(a,b)=\{\{a\},\{a,b\}\}$, what is $(a,a)$?

**A.** $\{a\}$  
**B.** $\{\{a\}\}$  
**C.** $\{\varnothing,\{a\}\}$  
**D.** $\varnothing$  

### M14 | Level 2 | LN10 | Cartesian products

Which identity holds for all sets $A,B,C$?

**A.** $A\times B=B\times A$  
**B.** $A\times\varnothing=A$  
**C.** $A\times(B\cup C)=(A\times B)\cup(A\times C)$  
**D.** $A\times B=A\cup B$  

### M25 | Level 3 | LN10 | Composition implications

If $f:A\to B$ and $g:B\to C$ satisfy that $g\circ f$ is injective, what must follow?

**A.** $g$ is injective  
**B.** $f$ is surjective  
**C.** $f$ is injective  
**D.** $g$ is surjective  

### M26 | Level 3 | LN10 | Composition implications

If $g\circ f:A\to C$ is surjective, what must follow?

**A.** $f$ is surjective  
**B.** $f$ is injective  
**C.** $g$ is injective  
**D.** $g$ is surjective  

### M37 | Level 4 | LN11 | Iterated power sets

If $\#A=3$, what is $\#\mathcal P(\mathcal P(A))$?

**A.** $6$  
**B.** $64$  
**C.** $16$  
**D.** $256$  

### M38 | Level 4 | LN11 | Inclusion-exclusion

In a group of $50$ people, $28$ take course A, $24$ take course B, and $10$ take both. How many take neither?

**A.** $2$  
**B.** $8$  
**C.** $18$  
**D.** $12$  

### M49 | Level 5 | LN10 | Bijective composites

Suppose $g\circ f:A\to C$ is bijective. Which is the strongest conclusion that always follows about the separate maps?

**A.** Both $f$ and $g$ are bijective  
**B.** $f$ is injective and $g$ is surjective  
**C.** $f$ is surjective and $g$ is injective  
**D.** Both $f$ and $g$ are injective  

### M50 | Level 5 | LN10 | Empty-set exception

Which injection has no left inverse?

**A.** $\operatorname{id}_{\varnothing}$  
**B.** $\operatorname{id}_{\{0\}}$  
**C.** $f:\{0\}\to\{0,1\}$ with $f(0)=0$  
**D.** The unique function $\varnothing\to\{0\}$  

\newpage

## Free response

### F04 | Level 1 | LN09 | Natural numbers as sets

Write $0,1,2,3$ entirely using braces and $\varnothing$, with no numeral inside any brace. Then evaluate $\bigcup3$.

\vspace{1.1in}

### F22 | Level 2 | LN11 | Counting functions

How many functions are there from $\{0,1,2,3,4\}$ to $\{a,b,c\}$? How many satisfy $f(0)=a$ and $f(1)=b$?

\vspace{1.1in}

\newpage

## Proof

### P03 | Level 1 | LN08 | Distributivity

Prove $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$ for arbitrary sets $A,B,C$.

\vfill

\newpage

## Proof

### P20 | Level 2 | LN09 + PS04 | Transitive natural numbers

A set $X$ is $\in$-transitive when $y\in X$ and $z\in y$ imply $z\in X$. Prove by weak induction that every set-theoretic natural number is $\in$-transitive.

\vfill

\newpage

## Proof

### P13 | Level 2 | LN08 | Restricted axioms: binary union

Prove that $A\cup B$ exists for arbitrary sets $A,B$. Allowed: Pairing, the unary Union axiom, Extensionality, and the definitions of roster notation and unions. Do not invoke the binary-union existence theorem.

\vfill

\newpage

# Practice paper 2

Name: __________________________  Date: __________________

## Multiple choice

### M03 | Level 1 | LN08 | Elementhood

Let $A=\{\{0\},\{2\}\}$. Which statement is true?

**A.** $0\in A$  
**B.** $\{0\}\in A$  
**C.** $2\in A$  
**D.** $\{0,2\}\in A$  

### M04 | Level 1 | LN08 | Unary union

If $\mathcal A=\{\{0,2\},\{2,4\},\varnothing\}$, what is $\bigcup\mathcal A$?

**A.** $\{0,2,4\}$  
**B.** $\{\{0,2\},\{2,4\}\}$  
**C.** $\{2\}$  
**D.** $\varnothing$  

### M15 | Level 2 | LN10 | Empty functions

How many functions $\varnothing\to\varnothing$ exist?

**A.** $0$  
**B.** $1$  
**C.** $2$  
**D.** Infinitely many  

### M16 | Level 2 | LN10 | Empty functions

For $B\ne\varnothing$, the unique function $f:\varnothing\to B$ is:

**A.** Injective but not surjective  
**B.** Surjective but not injective  
**C.** Bijective  
**D.** Neither injective nor surjective  

### M27 | Level 3 | LN10 | Left inverses

If $g:B\to A$ and $g\circ f=\operatorname{id}_A$, which pair of conclusions follows?

**A.** $f$ surjective; $g$ injective  
**B.** $f$ injective; $g$ surjective  
**C.** Both functions bijective  
**D.** Neither property is forced  

### M28 | Level 3 | LN10 | Right inverses

If $h:B\to A$ and $f\circ h=\operatorname{id}_B$, which pair of conclusions follows?

**A.** $f$ surjective; $h$ injective  
**B.** $f$ injective; $h$ surjective  
**C.** Both functions bijective  
**D.** Neither property is forced  

### M39 | Level 4 | LN11 | Combinations with restrictions

A committee of four is chosen from ten people. Two specified people must be on it and a third specified person must not be on it. How many committees are possible?

**A.** $42$  
**B.** $35$  
**C.** $21$  
**D.** $28$  

### M40 | Level 4 | LN11 | Binomial coefficients

What is the coefficient of $x^2$ in $(1+3x)^4$?

**A.** $54$  
**B.** $36$  
**C.** $18$  
**D.** $81$  

### M51 | Level 5 | LN10 + PS06 | Choice

For a surjection $f:A\to B$, a right inverse is constructed by choosing one input from each nonempty fiber. Which theorem in the homework justifies all those choices at once for an arbitrary family of fibers?

**A.** Existence of choice functions  
**B.** Extensionality alone  
**C.** Pascal\'s recurrence  
**D.** The finite pigeonhole principle alone  

### M52 | Level 5 | LN08 | Power sets of unions

For arbitrary sets $A,B$, when does $\mathcal P(A\cup B)=\mathcal P(A)\cup\mathcal P(B)$ hold?

**A.** For all $A,B$  
**B.** Exactly when $A\cap B=\varnothing$  
**C.** Exactly when $A\subseteq B$ or $B\subseteq A$  
**D.** Exactly when $A=B$  

\newpage

## Free response

### F09 | Level 1 | LN10 | Composition tables

Let $f:\{0,1,2\}\to\{a,b,c\}$ satisfy $f(0)=b,f(1)=a,f(2)=c$. Let $g:\{a,b,c\}\to\{u,v\}$ satisfy $g(a)=v,g(b)=u,g(c)=v$. List $g\circ f$ as ordered pairs and state its domain and codomain.

\vspace{1.1in}

### F31 | Level 3 | LN11 | Three-set inclusion-exclusion

In a universe of $80$ people, sets $A,B,C$ have sizes $35,30,28$. The pairwise intersection sizes are $\#(A\cap B)=12$, $\#(A\cap C)=10$, and $\#(B\cap C)=9$. Exactly $4$ people belong to all three. How many belong to at least one set, and how many to none?

\vspace{1.1in}

\newpage

## Proof

### P10 | Level 1 | LN10 + PS06 | Composing injections

Let $f:A\to B$ and $g:B\to C$ be injective. Prove $g\circ f:A\to C$ is injective.

\vfill

\newpage

## Proof

### P21 | Level 2 | LN08 + PS04 | Existence of finite sets

Prove by induction that for every $n\in\mathbb N$ and every list of $n$ sets $x_1,\ldots,x_n$, the roster set $\{x_1,\ldots,x_n\}$ exists. Allowed: existence of $\varnothing$, Pairing, binary-union existence, and Extensionality.

\vfill

\newpage

## Proof

### P23 | Level 2 | LN10 + PS05 | Restricted axioms: product existence

Prove that $A\times B$ exists. You may use binary-union existence, Power, Separation, Extensionality, and the ordered-pair definition. Exhibit the ambient set to which you apply Separation.

\vfill

\newpage

# Practice paper 3

Name: __________________________  Date: __________________

## Multiple choice

### M05 | Level 1 | LN08 | Extensionality

Which axiom directly lets us conclude $A=B$ after proving $\forall x(x\in A\Leftrightarrow x\in B)$?

**A.** Pairing  
**B.** Extensionality  
**C.** Union  
**D.** Power  

### M06 | Level 1 | LN08 | Separation

Which collection is directly guaranteed to be a set by applying Separation to a known set $A$? Here $\varphi$ is a formula with the displayed free variable, with any other parameters fixed.

**A.** $\{x\mid\varphi(x)\}$ for every formula  
**B.** $\{x\mid x=x\}$  
**C.** $\{x\mid x\notin x\}$  
**D.** $\{x\in A\mid\varphi(x)\}$  

### M17 | Level 2 | LN10 | Injections

For $\mathbb N=\{0,1,2,\ldots\}$, classify $f:\mathbb N\to\mathbb N$ given by $f(n)=n^2$.

**A.** Bijective  
**B.** Surjective but not injective  
**C.** Injective but not surjective  
**D.** Neither  

### M18 | Level 2 | LN10 | Floor function

Classify $f:\mathbb R\to\mathbb Z$ given by $f(x)=\lfloor x\rfloor$.

**A.** Injective but not surjective  
**B.** Bijective  
**C.** Neither  
**D.** Surjective but not injective  

### M29 | Level 3 | LN10 | Infinite cardinality

Let $E=\{2n\mid n\in\mathbb N\}$. Which statement is correct?

**A.** $E=\mathbb N$  
**B.** $|E|<|\mathbb N|$  
**C.** $|E|>|\mathbb N|$  
**D.** $E\subsetneq\mathbb N$ and $|E|=|\mathbb N|$  

### M30 | Level 3 | LN10 | Cantor-Schroder-Bernstein

If there are injections $A\to B$ and $B\to A$, which conclusion is justified?

**A.** $A=B$  
**B.** $|A|=|B|$  
**C.** Both sets are finite  
**D.** Both given injections are surjective  

### M41 | Level 4 | LN11 | Binomial identities

For an integer $n\ge1$, what is $\sum_{k=0}^{n}(-1)^k\binom nk$?

**A.** $1$  
**B.** $0$  
**C.** $2^n$  
**D.** $(-1)^n$  

### M42 | Level 4 | LN11 | Proper finite subsets

Let $A\subseteq B$, where $B$ is finite. Which statement is necessarily true?

**A.** $A=B$  
**B.** $|A|=|B|$  
**C.** $A\subsetneq B$  
**D.** $\#A=\#B$ implies $A=B$  

### M53 | Level 5 | LN08 | Power sets of intersections

Which identity holds for every pair of sets $A,B$?

**A.** $\mathcal P(A\cup B)=\mathcal P(A)\cup\mathcal P(B)$  
**B.** $\mathcal P(A\cap B)=\mathcal P(A)\cap\mathcal P(B)$  
**C.** $\mathcal P(A\setminus B)=\mathcal P(A)\setminus\mathcal P(B)$  
**D.** $\mathcal P(A\triangle B)=\mathcal P(A)\triangle\mathcal P(B)$  

### M54 | Level 5 | PS06 + LN11 | Counting right inverses

A surjection $f:A\to\{0,1,2\}$ has fibers of sizes $2,3,4$, respectively. How many right inverses does $f$ have?

**A.** $9$  
**B.** $12$  
**C.** $4^3$  
**D.** $24$  

\newpage

## Free response

### F20 | Level 2 | LN10 | Bounds and extrema

For each set below, give its real infimum and supremum and say whether it has a minimum and a maximum: $S=(0,1)$, $T=\{1/n\mid n\in\mathbb N,\ n\ge1\}$, and $U=\{z\in\mathbb Z\mid-3\le z\le4\}$.

\vspace{1.1in}

### F39 | Level 4 | LN11 | Preserving versus fixing a subset

Let $X$ have eight elements and $S\subseteq X$ have three elements. Count permutations $p:X\to X$ satisfying (a) $p(S)=S$; (b) $p(s)=s$ for every $s\in S$.

\vspace{1.1in}

\newpage

## Proof

### P27 | Level 3 | LN10 | Left and right inverses coincide

Suppose $f:A\to B$, $g:B\to A$, and $h:B\to A$ satisfy $g\circ f=\operatorname{id}_A$ and $f\circ h=\operatorname{id}_B$. Prove $g=h$, and deduce uniqueness of a two-sided inverse.

\vfill

\newpage

## Proof

### P40 | Level 4 | LN11 | Power-set size by induction

Prove by induction that a set with $n$ elements has exactly $2^n$ subsets. Do not cite the formula for the number of functions or power sets.

\vfill

\newpage

## Proof

### P19 | Level 2 | LN09 | Deriving induction from Infinity

Suppose $\mathbb N$ is inductive and is contained in every inductive set, as in the lecture's Infinity axiom. Given a formula $\varphi$ with $\varphi(0)$ and $(\forall n\in\mathbb N)(\varphi(n)\Rightarrow\varphi(s(n)))$, prove $(\forall n\in\mathbb N)\varphi(n)$. Use Separation and leastness; do not assume induction itself.

\vfill

\newpage

# Practice paper 4

Name: __________________________  Date: __________________

## Multiple choice

### M07 | Level 1 | LN08 | Power sets

What is $\mathcal P(\varnothing)$?

**A.** $\varnothing$  
**B.** $\{\varnothing\}$  
**C.** $\{\{\varnothing\}\}$  
**D.** $\{\varnothing,\{\varnothing\}\}$  

### M08 | Level 1 | LN09 | Set-theoretic naturals

With $0=\varnothing$ and $s(x)=x\cup\{x\}$, what is $s(2)$?

**A.** $\{0,1,2\}$  
**B.** $\{2\}$  
**C.** $\{0,1\}$  
**D.** $\{\{0,1,2\}\}$  

### M19 | Level 2 | LN10 | Typed functions

Let $f:\mathbb N\to\mathbb N$ and $g:\mathbb N\to\mathbb Z$ both send $n$ to $n$. Using the lecture convention that a function includes its declared codomain, which is correct?

**A.** $f=g$ because their formulas agree  
**B.** $f\ne g$ because their codomains differ  
**C.** $g$ is surjective  
**D.** $f$ is not injective  

### M20 | Level 2 | LN09 | Algebraic structures

Why is $(\mathbb N,+)$ not a group?

**A.** Some elements have no additive inverse in $\mathbb N$  
**B.** Addition has no identity  
**C.** Addition is not associative  
**D.** Addition is not closed  

### M31 | Level 3 | LN11 | Finite sets

Let $A$ be finite and $f:A\to A$ injective. Which statement must be true?

**A.** $f=\operatorname{id}_A$  
**B.** $f$ has a fixed point  
**C.** $f$ is bijective  
**D.** $A=\varnothing$  

### M32 | Level 3 | LN11 | Characteristic functions

If $X$ is finite with $\#X=5$, how many functions $X\to\{0,1\}$ are there?

**A.** $32$  
**B.** $10$  
**C.** $25$  
**D.** $120$  

### M43 | Level 4 | PS07 | Path graphs

How many vertices and edges does $P_7$ have under the handout definition?

**A.** 7 vertices, 7 edges  
**B.** 7 vertices, 6 edges  
**C.** 8 vertices, 7 edges  
**D.** 8 vertices, 8 edges  

### M44 | Level 4 | PS07 | Walks and paths

In the graph with vertices $\{0,1\}$ and sole edge $\{0,1\}$, the sequence $(0,1,0,1)$ determines:

**A.** A walk of length 3 that is not a path  
**B.** A path of length 3  
**C.** A cycle of length 4  
**D.** No walk  

### M55 | Level 5 | PS06 + LN11 | Counting left inverses

An injection $f:A\to B$ has $\#A=2$ and $\#B=5$. How many left inverses $g:B\to A$ does it have?

**A.** $2$  
**B.** $10$  
**C.** $8$  
**D.** $32$  

### M56 | Level 5 | LN11 | Permutations preserving a subset

Let $S\subseteq X$, $\#X=7$, and $\#S=3$. How many permutations $p:X\to X$ satisfy $p(S)=S$?

**A.** $144$  
**B.** $35$  
**C.** $5040$  
**D.** $24$  

\newpage

## Free response

### F26 | Level 3 | PS06 | All left inverses

Let $f:\{0,1\}\to\{a,b,c\}$ satisfy $f(0)=b$ and $f(1)=a$. List every left inverse $g:\{a,b,c\}\to\{0,1\}$.

\vspace{1.1in}

### F48 | Level 4 | PS07 + LN11 | Counting paths

Let $K_5$ be the complete graph on five vertices, and fix a starting vertex $v$. How many paths of length three start at $v$? Count vertex maps $P_3\hookrightarrow K_5$, so different vertex sequences are counted separately.

\vspace{1.1in}

\newpage

## Proof

### P12 | Level 1 | LN10 + PS06 | Consequences of a left inverse

Let $f:A\to B$ and $g:B\to A$ satisfy $g\circ f=\operatorname{id}_A$. Prove $f$ is injective and $g$ is surjective. Do not assume either property in advance.

\vfill

\newpage

## Proof

### P49 | Level 5 | PS07 | Reversing walks and paths

Let $f:P_k\to G$ be a walk from $v$ to $w$. Define $r(i)=f(k-i)$ for $0\le i\le k$. Prove that $r$ is a walk from $w$ to $v$. Prove also that $r$ is a path whenever $f$ is a path.

\vfill

\newpage

## Proof

### P24 | Level 2 | LN10 | Existence of a function collection

Prove that the collection of all functions $A\to B$, with fixed domain and codomain, is a set. You may assume $A\times B$ exists, and may use Power and Separation.

\vfill

\newpage

# Practice paper 5

Name: __________________________  Date: __________________

## Multiple choice

### M09 | Level 1 | LN09 | Membership versus inclusion

For the set-theoretic natural numbers, which statement is false?

**A.** $2\in4$  
**B.** $2\subseteq4$  
**C.** $4\subseteq4$  
**D.** $4\in4$  

### M10 | Level 1 | LN10 | Functions

Which relation is a function from $\{0,1\}$ to $\{a,b\}$, where $a\ne b$?

**A.** $\{(0,a)\}$  
**B.** $\{(0,a),(0,b)\}$  
**C.** $\{(0,a),(1,a)\}$  
**D.** $\{(1,b)\}$  

### M21 | Level 2 | LN09 | Algebraic structures

Which set with the displayed operation is a group?

**A.** $(\mathbb N,+)$  
**B.** $(\mathbb Z,\cdot)$  
**C.** $(\mathbb Q,\cdot)$  
**D.** $(\mathbb Q\setminus\{0\},\cdot)$  

### M22 | Level 2 | LN09 | Cancellation

Which extra hypothesis makes $xz=yz\Rightarrow x=y$ valid for natural numbers?

**A.** $x\ne0$  
**B.** $y\ne0$  
**C.** $z\ne0$  
**D.** No extra hypothesis is needed  

### M33 | Level 3 | LN11 | Counting functions

How many functions are there from a four-element set to a three-element set?

**A.** $12$  
**B.** $64$  
**C.** $24$  
**D.** $81$  

### M34 | Level 3 | LN11 | Counting injections

How many injections are there from a three-element set into a five-element set?

**A.** $10$  
**B.** $60$  
**C.** $125$  
**D.** $15$  

### M45 | Level 4 | PS07 | Graph homomorphisms

Let $K_2$ be the graph on $\{0,1\}$ with its sole possible edge. Which map is a homomorphism $C_6\to K_2$?

**A.** $f(i)=0$ for all $i$  
**B.** $f(i)=0$ for even $i$, and $f(i)=1$ for odd $i$  
**C.** $f(i)=0$ for $i<3$, and $f(i)=1$ otherwise  
**D.** $f(0)=1$ and $f(i)=0$ for $i>0$  

### M46 | Level 4 | PS07 | Odd cycles

How many graph homomorphisms $C_5\to K_2$ exist?

**A.** $2$  
**B.** $5$  
**C.** $10$  
**D.** $0$  

### M57 | Level 5 | LN11 | Infinite discrete sets

Which statement is necessarily true?

**A.** Every infinite subset of $\mathbb R$ is unbounded  
**B.** Every infinite subset of $\mathbb Z$ is unbounded above  
**C.** Every bounded subset of $\mathbb R$ is finite  
**D.** Every infinite subset of $\mathbb N$ is unbounded above  

### M58 | Level 5 | LN09 | Regularity

Which configuration is forbidden by Regularity?

**A.** $a\in b$ and $a\subseteq b$  
**B.** $a\in b$, $b\in c$, and $c\in a$  
**C.** $a\in c$ and $b\in c$  
**D.** $a\subseteq b$ and $b\subseteq c$  

\newpage

## Free response

### F38 | Level 4 | LN11 | Surjections by inclusion-exclusion

Count the surjections from a five-element set onto a three-element set. Explain each term in your calculation.

\vspace{1.1in}

### F56 | Level 5 | PS07 | Deleting a repeated segment

A walk has value sequence $(a,b,c,d,b,e,f)$, with $a,b,c,d,e,f$ distinct. Delete the segment between the two occurrences of $b$ using indices $i=1,j=4$. Give the new sequence, its length, the index map $q$, and the shortened walk's endpoints.

\vspace{1.1in}

\newpage

## Proof

### P37 | Level 4 | LN11 | Generalized pigeonhole principle

Let $A,B$ be finite sets with $B\ne\varnothing$ and $f:A\to B$. Prove that some $b\in B$ has at least $\lceil\#A/\#B\rceil$ preimages. You may use the sum rule for a finite disjoint partition, but not the generalized pigeonhole principle itself.

\vfill

\newpage

## Proof

### P53 | Level 5 | PS07 | Strong induction: every walk contains a path

Prove that for every graph $G$ and vertices $v,w\in V(G)$, existence of a walk from $v$ to $w$ implies existence of a path from $v$ to $w$. Use strong induction on the walk length. If you delete a repeated segment, define the new vertex map and justify its edge condition and endpoints.

\vfill

\newpage

## Proof

### P14 | Level 2 | LN08 | Restricted axioms: intersections and differences

Prove existence of $A\cap B$ and $A\setminus B$ using Separation and Extensionality. Do not invoke a theorem already asserting their existence.

\vfill

\newpage

# Practice paper 6

Name: __________________________  Date: __________________

## Multiple choice

### M11 | Level 1 | LN10 | Range

For every function $f:X\to Y$, which statement must hold?

**A.** $\operatorname{ran}(f)\subseteq Y$  
**B.** $\operatorname{ran}(f)=Y$  
**C.** $Y\subseteq\operatorname{ran}(f)$  
**D.** $\operatorname{ran}(f)\subseteq X$  

### M12 | Level 1 | LN10 | Identity

Which equation holds for every function $f:X\to Y$?

**A.** $f=\operatorname{id}_X$  
**B.** $f\circ f=f$ for every $f$  
**C.** $\operatorname{id}_X=\operatorname{id}_Y$  
**D.** $\operatorname{id}_Y\circ f=f=f\circ\operatorname{id}_X$  

### M23 | Level 2 | LN10 | Composition

Let $f:\mathbb Z\to\mathbb Z$, $f(n)=n+1$, and $g:\mathbb Z\to\mathbb Z$, $g(n)=2n$. What is $(g\circ f)(n)$?

**A.** $2n+1$  
**B.** $2n+2$  
**C.** $3n+1$  
**D.** $n+2$  

### M24 | Level 2 | LN10 | Relative cardinality

What does $|A|\le |B|$ mean by definition in the notes?

**A.** There exists an injection $A\to B$  
**B.** $A\subseteq B$  
**C.** There exists a bijection $A\to B$  
**D.** Every function $A\to B$ is injective  

### M35 | Level 3 | LN11 | Counting surjections

How many surjections are there from a three-element set onto a two-element set?

**A.** $8$  
**B.** $4$  
**C.** $6$  
**D.** $2$  

### M36 | Level 3 | LN11 | Pigeonhole principle

Seventeen objects are placed in four boxes. What is the largest integer $t$ such that some box is guaranteed to contain at least $t$ objects?

**A.** $5$  
**B.** $4$  
**C.** $6$  
**D.** $8$  

### M47 | Level 4 | PS07 | Loopless graphs

A graph $G$ has at least one edge. Can a constant vertex map from $G$ into a simple loopless graph $H$ be a graph homomorphism?

**A.** Always  
**B.** Only when $H$ has at least two vertices  
**C.** Never  
**D.** Only when $G$ has an odd number of vertices  

### M48 | Level 4 | PS07 + LN11 | Counting edges

What is the maximum number of edges in a simple loopless graph with six vertices?

**A.** $15$  
**B.** $30$  
**C.** $36$  
**D.** $6$  

### M59 | Level 5 | LN10 | Cardinal comparison versus equality

On the collection of sets, define $A\mathrel{R}B$ iff $|A|\le|B|$. Why is $R$ not antisymmetric with respect to equality of sets?

**A.** Some set has no identity injection  
**B.** Injections do not compose  
**C.** Distinct sets can have equal cardinality  
**D.** Cantor-Schroder-Bernstein fails for finite sets  

### M60 | Level 5 | PS06 + LN11 | Injective choice functions

Let $\mathcal A=\{\{0,1\},\{1,2\},\{0,2\}\}$. How many injective choice functions $\tau:\mathcal A\to\{0,1,2\}$ exist, where $\tau(S)\in S$ for each $S\in\mathcal A$?

**A.** $2$  
**B.** $6$  
**C.** $8$  
**D.** $3$  

\newpage

## Free response

### F51 | Level 5 | LN11 | Recovering a cardinality

A finite set $X$ satisfies $\#\mathcal P(\mathcal P(X))=65536$. Find $\#X$ and the number of permutations of $X$.

\vspace{1.1in}

### F60 | Level 5 | LN11 + PS07 | Sharp triple threshold

Let
$$S=\{1,2,3,4,5,6,7,8,15,19,23,27\}.$$
Find the smallest integer $t$ such that every $t$-element subset of $S$ contains three distinct elements summing to $30$. Give a partition useful for the guarantee and a subset of size $t-1$ showing sharpness. A concise counting explanation suffices.

\vspace{1.1in}

\newpage

## Proof

### P48 | Level 4 | LN11 + PS07 | A general triple pigeonhole argument

Let $X$ be partitioned into $m\ge1$ disjoint three-element blocks. Prove that every subset $Y\subseteq X$ with $\#Y\ge2m+1$ contains an entire block. Show that the bound $2m+1$ cannot be lowered in this general statement.

\vfill

\newpage

## Proof

### P52 | Level 5 | PS07 | Cycle parity

For $n\ge3$, prove that a homomorphism $C_n\to K_2$ exists if and only if $n$ is even. Here $K_2$ has vertices $0,1$ and the single edge $\{0,1\}$.

\vfill

\newpage

## Proof

### P22 | Level 2 | LN10 + PS05 | Characteristic property of ordered pairs

For $(a,b)=\{\{a\},\{a,b\}\}$, prove $(a,b)=(c,d)$ if and only if $a=c$ and $b=d$. Do not take the characteristic property of ordered pairs for granted.

\vfill

