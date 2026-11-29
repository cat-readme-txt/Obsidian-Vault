---
title: "CS 173 Midterm 2"
subtitle: "180-question practice booklet"
author: "CS 173 | Discrete Structures | Fall 2026"
date: "Practice bank prepared November 15, 2026"
lang: en-US
---

\newpage

# Start here

This bank contains **180 questions with worked solutions**: 60 multiple choice (M01-M60), 60 free response (F01-F60), and 60 proofs (P01-P60). Each format has five levels, with 12 questions per level. Levels are a study progression, not a prediction of the exam's difficulty.

**Core scope.** The uploaded Fall 2026 LN08-LN11 and PS04-PS07 determine the content. Sets and axioms, set-theoretic naturals, basic algebraic structures, functions, relative cardinality, finite counting, and the graph definitions in PS07 are covered. The current fall notes index lists LN12 on graph theory, but its PDF and source links were unavailable when checked. Graph questions are therefore grounded in the uploaded PS07; additional LN12 topics are not assumed. Earlier course material was consulted only as supplementary context, without expanding the core syllabus.

**Exam structure.** The supplied ES01 solution scan was used to interpret the intended first-midterm prompts wherever EP01 and ES01 differed. The six mixed papers below use its structure: 10 multiple-choice questions, 2 non-proof responses, and 3 proofs. The new bank's multiple-choice questions each have exactly one correct answer. The proof bank includes general arguments, induction, and exercises with explicitly restricted assumptions. These are original practice materials, with deliberate revisits of foundational homework results; they are not official exam questions or a forecast.

**Stretch boundary.** P58-P60 are explicitly marked synthesis exercises. Their conclusions are derived from the chapter's tools rather than assumed as additional syllabus theorems. Complete the core questions before using these as an extra challenge.

**Conventions.** $\mathbb N$ includes $0$. A natural number $n$ is the set $\{0,\ldots,n-1\}$, and $s(x)=x\cup\{x\}$. Write $\#A$ for a finite set's numerical size, and $|A|\le|B|$ for the existence of an injection $A\to B$. A function includes its declared domain and codomain, matching the lecture convention. Its graph is the set of ordered pairs. All graph questions use finite, simple, undirected, loopless graphs; $P_k$ has $k+1$ vertices and length $k$. $K_m$ denotes the graph on $m$ vertices containing every two-element edge.

**Clean statements.** Ceiling is the least integer at least the input, so its bounds-based formula uses an infimum, as F55 explains. Pigeonhole ratios use a nonempty box set; nonempty-domain assumptions are stated when constructing arbitrary left inverses. Empty-function cases are treated directly. Graph questions use homomorphisms and monomorphisms and do not rely on the handout's terminology for a bijective homomorphism. Each binomial coefficient denotes a count, and finite sums have the indicated consistent endpoints.

## How to use the bank

1. Work through Levels 1 and 2 without consulting solutions. Fix definition errors before moving on.
2. Use Levels 3 and 4 for exam practice, writing complete calculations and carefully typed function constructions.
3. For each proof, mark the exact goal, the hypotheses, the witness or construction, and the definition or theorem used. Induction needs an explicit statement, a base case, a hypothesis, a step, and a conclusion.
4. Attempt a mixed paper on a separate sheet, then grade with the matching question IDs in the worked companion. An optional practice budget is 75 minutes; this is a study suggestion, not the official exam duration.

| Level | Focus | Multiple choice | Free response | Proofs |
|---|---|---|---|---|
| 1 | Foundations | M01-M12 | F01-F12 | P01-P12 |
| 2 | Applying definitions | M13-M24 | F13-F24 | P13-P24 |
| 3 | Exam-level reasoning | M25-M36 | F25-F36 | P25-P36 |
| 4 | Hard applications | M37-M48 | F37-F48 | P37-P48 |
| 5 | Synthesis and challenge | M49-M60 | F49-F60 | P49-P60 |

## Mixed practice papers

Each row selects **10 M questions, 2 F questions, and 3 P questions**, in that order. The same IDs appear in both booklets and in the separate mock-exam booklet. These selections reuse the bank and do not add to the count of 180. All 60 multiple-choice questions appear exactly once across the six papers. A suggested 100-point scheme is 2 points per M question, 10 per F question, and 20 per P question.

| Paper | Multiple choice | Free response | Proofs |
|---|---|---|---|
| 1 | M01, M02, M13, M14, M25, M26, M37, M38, M49, M50 | F04, F22 | P03, P20, P13 |
| 2 | M03, M04, M15, M16, M27, M28, M39, M40, M51, M52 | F09, F31 | P10, P21, P23 |
| 3 | M05, M06, M17, M18, M29, M30, M41, M42, M53, M54 | F20, F39 | P27, P40, P19 |
| 4 | M07, M08, M19, M20, M31, M32, M43, M44, M55, M56 | F26, F48 | P12, P49, P24 |
| 5 | M09, M10, M21, M22, M33, M34, M45, M46, M57, M58 | F38, F56 | P37, P53, P14 |
| 6 | M11, M12, M23, M24, M35, M36, M47, M48, M59, M60 | F51, F60 | P48, P52, P22 |

## Topic routes

| Topic | Useful starting questions | Deeper practice |
|---|---|---|
| Membership, subsets, unions, intersections, differences | M01-M09; F01-F05; P01-P05 | M52-M53; F17-F19; P06-P08 |
| Axioms, Regularity, naturals and induction | M05-M09; F04-F05; F18-F19 | F54; P13-P24 |
| Basic algebraic structures and numerical functions | M18-M22; F11-F12 | F20; F25; F42; F55 |
| Ordered pairs, products and functions | M10-M19; F06-F10 | F13-F16; P09; P22-P24 |
| Composition, inverses and cancellation | M23; M25-M28; F09-F10 | M49-M51; M54-M55; F25-F29; F53; P25-P32; P60 |
| Cardinality, finiteness and infinite sets | M24; M29-M31; M42; M58-M59 | F21; F42-F43; F49; P33-P38; P47; P58-P59 |
| Counting and pigeonholes | M32-M42; F22-F24; F30-F41 | M54-M57; M60; F44; F50-F52; F60; P37-P48 |
| Graphs, graph maps, walks and paths | M43-M48; F45-F48 | F56-F59; P49-P57 |

## Proof-writing checks

- For a set equality, prove both membership directions or one chain of equivalences, then invoke Extensionality.
- For existence from axioms, name an already existing ambient set before applying Separation.
- For a function construction, specify both types, define every input's output, and justify uniqueness.
- For equal typed functions, check domain, codomain, and pointwise values.
- For surjectivity, start with an arbitrary codomain element and construct its preimage. For injectivity, assume equal outputs and derive equal inputs.
- For a contradiction, introduce the negated claim explicitly before using it. End by stating exactly which assumption has been ruled out.
- For a counting argument, identify the finite collection counted and justify that choices are exhaustive and counted once.
- For a shortened walk, verify the splice edge and both endpoints, including deletion through the last vertex.


\newpage

# Part I: Multiple choice

Select exactly one answer in each question. Every item has one correct option.

## Level 1: Foundations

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

## Level 2: Applying definitions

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

## Level 3: Exam-level reasoning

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

## Level 4: Hard applications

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

## Level 5: Synthesis and challenge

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

# Part II: Free response - no formal proofs

Give the requested value, construction, classification, counterexample, or concise explanation. Formal proofs are not required.

## Level 1: Foundations

### F01 | Level 1 | LN08 | Set operations

Let $A=\{0,1,3,5\}$ and $B=\{1,2,3,4\}$. Compute $A\cup B$, $A\cap B$, $A\setminus B$, $B\setminus A$, and $A\triangle B$.

### F02 | Level 1 | LN08 | Families of sets

Let $\mathcal A=\{\{0,1,2\},\{1,2,3\},\{2,4\}\}$. Compute $\bigcup\mathcal A$ and $\bigcap\mathcal A$. Then compute the union and intersection of $\mathcal A\cup\{\varnothing\}$.

### F03 | Level 1 | LN08 | Power sets

List $\mathcal P(\{0,2\})$. Also compute $\#\mathcal P(\{0,2\})$ and $\#\mathcal P(\mathcal P(\{0,2\}))$.

### F04 | Level 1 | LN09 | Natural numbers as sets

Write $0,1,2,3$ entirely using braces and $\varnothing$, with no numeral inside any brace. Then evaluate $\bigcup3$.

### F05 | Level 1 | LN09 | Successor of an arbitrary set

Let $x=\{\{\varnothing\}\}$. Compute $s(x)$ and $\#s(x)$. Is $x$ a natural number in the set-theoretic encoding? Give a short explanation.

### F06 | Level 1 | LN10 | Cartesian products

(a) Let $A=\{0,1\}$ and $B=\{2,3,4\}$. List $A\times B$ and compute $\#(A\times B)$. Is $(2,0)$ in $A\times B$? (b) For the encoded pair $p=(0,2)$, compute $\bigcap p$, $\bigcup p$, $\bigcup\bigcap p$, and $\bigcup((\bigcup p)\setminus(\bigcap p))$.

### F07 | Level 1 | LN10 | Testing function definitions

Let $A=\{0,1,2\}$ and $B=\{a,b\}$, where $a\ne b$. Decide which of the following relations are functions $A\to B$, and state the failed requirement for each that is not:
$$R_1=\{(0,a),(1,b)\},\quad R_2=\{(0,a),(1,a),(2,b)\},$$
$$R_3=\{(0,a),(0,b),(1,a),(2,b)\}.$$

### F08 | Level 1 | LN10 | Range and fibers

A function $f:\{0,1,2,3,4\}\to\{a,b,c,d\}$ has values $a,c,a,c,b$ in input order. Find its range, the set of preimages of $c$, and the set of preimages of $d$. Classify injectivity and surjectivity.

### F09 | Level 1 | LN10 | Composition tables

Let $f:\{0,1,2\}\to\{a,b,c\}$ satisfy $f(0)=b,f(1)=a,f(2)=c$. Let $g:\{a,b,c\}\to\{u,v\}$ satisfy $g(a)=v,g(b)=u,g(c)=v$. List $g\circ f$ as ordered pairs and state its domain and codomain.

### F10 | Level 1 | LN10 | Inverse tables

Let $f:\{0,1,2\}\to\{a,b,c\}$ have $f(0)=c,f(1)=a,f(2)=b$. Write the inverse as a typed function and as a set of ordered pairs. Compute $(f^{-1}\circ f)(2)$.

### F11 | Level 1 | LN10 | Floor, ceiling, absolute value

Evaluate $\lfloor-7/3\rfloor$, $\lceil-7/3\rceil$, $\lfloor7/3\rfloor$, $\lceil7/3\rceil$, and $|-7/3|$.

### F12 | Level 1 | LN09 | Algebraic structures

For each structure, state whether it is a monoid and whether it is a group: $(\mathbb N,+)$, $(\mathbb Z,+)$, $(\mathbb Z,\cdot)$, and $(\mathbb Q\setminus\{0\},\cdot)$. Give a short reason for each group decision. Also classify $\mathbb N,\mathbb Z,\mathbb Q,\mathbb R$ under their usual addition and multiplication as a semiring, ring, or field, and explain why zero has no multiplicative inverse.

## Level 2: Applying definitions

### F13 | Level 2 | LN08 | Translating definitions

Rewrite the following using quantifiers, $\in$, $=$, and logical connectives, without $\subseteq$, $\cap$, or $\setminus$: (a) $A\subseteq B$; (b) $A\cap B=\varnothing$; (c) $A\setminus B\ne\varnothing$.

### F14 | Level 2 | LN10 | Negating injectivity

For $f:X\to Y$, write a quantified formula for "$f$ is not injective." Then give witnesses for $f:\mathbb Z\to\mathbb N$, $f(n)=n^2$.

### F15 | Level 2 | LN10 | Negating surjectivity

For $f:X\to Y$, write a quantified formula for "$f$ is not surjective." Then give a missing output for $f:\mathbb Z\to\mathbb Z$, $f(n)=2n+1$.

### F16 | Level 2 | LN10 | Unique existence

Expand $(\forall x\in X)(\exists!y\in Y)((x,y)\in f)$ without the $\exists!$ symbol. Explain in one sentence what the two parts inside the expansion do.

### F17 | Level 2 | LN08 | Separation templates

For each desired set, give a known ambient set and a filtering property that constructs it by Separation: $A\cap B$, $A\setminus B$, and $A\triangle B$. You may assume $A\cup B$ exists.

### F18 | Level 2 | LN08 | Axiom-based constructions

Given arbitrary sets $a,b,c$, describe a sequence of Pairing and Union applications that constructs $\{a,b,c\}$. Do not use a general finite-set existence theorem.

### F19 | Level 2 | LN08 + LN09 + LN10 | Comprehension pitfalls

A student writes: "By Separation, $R=\{x\mid x\notin x\}$ is a set." Identify the missing ingredient. For an actual set $A$, what does $R_A=\{x\in A\mid x\notin x\}$ equal when Regularity is available? Finally, contrast Separation with Replacement: what kind of collection does Replacement guarantee, and what uniqueness requirement does it impose?

### F20 | Level 2 | LN10 | Bounds and extrema

For each set below, give its real infimum and supremum and say whether it has a minimum and a maximum: $S=(0,1)$, $T=\{1/n\mid n\in\mathbb N,\ n\ge1\}$, and $U=\{z\in\mathbb Z\mid-3\le z\le4\}$.

### F21 | Level 2 | LN10 | Infinite-set counterexamples

Give (a) an injective function $\mathbb N\to\mathbb N$ that is not surjective, and (b) a surjective function $\mathbb N\to\mathbb N$ that is not injective. State a missing output in (a) and a collision in (b).

### F22 | Level 2 | LN11 | Counting functions

How many functions are there from $\{0,1,2,3,4\}$ to $\{a,b,c\}$? How many satisfy $f(0)=a$ and $f(1)=b$?

### F23 | Level 2 | LN11 | Counting injections

How many injections exist from a four-element set into a six-element set? How many bijections exist between these sets?

### F24 | Level 2 | LN11 | Counting onto maps

Count the surjections from a four-element set onto $\{0,1\}$. Then count those surjections satisfying $f(a)=0$ for one fixed domain element $a$.

## Level 3: Exam-level reasoning

### F25 | Level 3 | LN10 | Composite inverses

Let $f,g:\mathbb R\to\mathbb R$ satisfy $f(x)=3x-2$ and $g(x)=x^3$. Find $h=g\circ f$ and a formula for $h^{-1}$, including domain and codomain.

### F26 | Level 3 | PS06 | All left inverses

Let $f:\{0,1\}\to\{a,b,c\}$ satisfy $f(0)=b$ and $f(1)=a$. List every left inverse $g:\{a,b,c\}\to\{0,1\}$.

### F27 | Level 3 | PS06 | All right inverses

Let $f:\{0,1,2,3\}\to\{a,b\}$ have $f(0)=f(1)=a$ and $f(2)=f(3)=b$. List every right inverse $h:\{a,b\}\to\{0,1,2,3\}$.

### F28 | Level 3 | LN10 | Compatibility

Let $A,B,C$ be pairwise distinct sets, and let $f:A\to B$, $g:B\to C$, and $h:C\to B$. Under the lecture rule requiring exact equality of intermediate domain and codomain, list all well-typed compositions of two maps chosen from $f,g,h$, allowing a map to be repeated. Give their domains and codomains.

### F29 | Level 3 | PS05 | Empty and singleton universal properties

Find sets $I,T$ such that there is exactly one function $I\to Y$ for every set $Y$, and exactly one function $X\to T$ for every set $X$. Give the actual function in each case, including when the other set is empty. A short explanation is sufficient.

### F30 | Level 3 | LN11 | Restricted subsets

Let $X$ have eight elements. Fix disjoint subsets $R,F\subseteq X$ with $\#R=2$ and $\#F=3$. Count (a) all $S\subseteq X$ with $R\subseteq S$ and $S\cap F=\varnothing$; (b) those such $S$ with $\#S=4$.

### F31 | Level 3 | LN11 | Three-set inclusion-exclusion

In a universe of $80$ people, sets $A,B,C$ have sizes $35,30,28$. The pairwise intersection sizes are $\#(A\cap B)=12$, $\#(A\cap C)=10$, and $\#(B\cap C)=9$. Exactly $4$ people belong to all three. How many belong to at least one set, and how many to none?

### F32 | Level 3 | LN11 | Exactly-one and exactly-two counts

Using the data in F31, compute the numbers of people belonging to exactly two sets and to exactly one set.

### F33 | Level 3 | LN11 | Binary strings

How many binary strings of length eight (a) contain exactly three ones, and (b) contain at least one one? Interpret a string as a function from an eight-element position set to $\{0,1\}$.

### F34 | Level 3 | LN11 | Permutations with a block

Six distinct books, including books A and B, are placed in a row. Count arrangements in which A and B are adjacent. Then count arrangements in which A is immediately to the left of B.

### F35 | Level 3 | LN11 | Generalized pigeonhole principle

What is the smallest number of people needed to guarantee that at least six share a birth month? Assume twelve possible months. Explain why one fewer person does not suffice.

### F36 | Level 3 | LN11 | Pairing pigeonholes

What is the smallest number of distinct integers selected from $\{1,2,\ldots,40\}$ that guarantees two selected integers sum to $41$? Describe the pigeonholes and an example showing sharpness.

## Level 4: Hard applications

### F37 | Level 4 | LN11 | Combinations with spacing

How many three-element subsets of $\{1,2,\ldots,9\}$ contain no consecutive integers? Describe a transformation that turns this into an ordinary combination count.

### F38 | Level 4 | LN11 | Surjections by inclusion-exclusion

Count the surjections from a five-element set onto a three-element set. Explain each term in your calculation.

### F39 | Level 4 | LN11 | Preserving versus fixing a subset

Let $X$ have eight elements and $S\subseteq X$ have three elements. Count permutations $p:X\to X$ satisfying (a) $p(S)=S$; (b) $p(s)=s$ for every $s\in S$.

### F40 | Level 4 | LN11 | Binomial theorem with signs

Find the coefficient of $x^3$ in $(2x-3)^5$ and the constant term of this polynomial.

### F41 | Level 4 | LN11 | Counting divisibility unions

How many integers in $\{1,2,\ldots,180\}$ are divisible by at least one of $2,3,5$? How many by none of them?

### F42 | Level 4 | LN11 | Boundedness and finiteness

Classify each set as finite or infinite, and say whether it is bounded above and below in $\mathbb R$: $\{n\in\mathbb N\mid n\le12\}$, $\mathbb Z_{\le0}$, and $\{1/n\mid n\ge1\}$. Explain briefly why the bounded-discrete-set corollary does not make the last set finite.

### F43 | Level 4 | LN10 | Explicit infinite bijections

Give an explicit bijection $b:\mathbb Z\to\mathbb N$ that sends $0,1,-1,2,-2,3,-3$ to $0,1,2,3,4,5,6$, respectively. Give its inverse formula and use it to find the preimage of $17$. Does this explicit construction require the Dichotomy axiom? State what that axiom asserts.

### F44 | Level 4 | LN10 + LN11 | Idempotent maps

A function $p:X\to X$ is called idempotent when $p\circ p=p$. Count the idempotent functions on a three-element set $X$. Hint: classify them by the size of their range.

### F45 | Level 4 | PS07 | Walk, path, circuit, cycle

Let $G$ have vertex set $\{0,1,2,3\}$ and edges $\{0,1\},\{1,2\},\{2,0\},\{2,3\}$. For each sequence, decide whether it gives a walk; if so, give its length and say whether it is a path: $(0,1,2,3)$, $(0,2,0,1)$, $(0,3)$. Also classify the map $C_3\to G$ taking $i$ to $i$ for $i=0,1,2$.

### F46 | Level 4 | PS07 | Constructing a graph map

Give a graph homomorphism $f:P_4\to P_2$ whose image contains every vertex of $P_2$. List its five values in order. Is it a monomorphism?

### F47 | Level 4 | PS07 | Counting cycle homomorphisms

How many graph homomorphisms $C_4\to K_2$ are there? How many of them are monomorphisms?

### F48 | Level 4 | PS07 + LN11 | Counting paths

Let $K_5$ be the complete graph on five vertices, and fix a starting vertex $v$. How many paths of length three start at $v$? Count vertex maps $P_3\hookrightarrow K_5$, so different vertex sequences are counted separately.

## Level 5: Synthesis and challenge

### F49 | Level 5 | PS07 | Cofinite subsets

Give two different explicit infinite families of distinct cofinite subsets of $\mathbb N$: one whose complements are singletons and one whose complements have sizes $0,1,2,\ldots$. State the complement of the $n$th member of each family.

### F50 | Level 5 | LN10 + LN11 | Relations versus functions

For a two-element set $X$, count (a) all relations $R\subseteq X\times X$, (b) all functions $X\to X$, (c) all injections $X\to X$, and (d) all surjections $X\to X$. Explain why the counts differ.

### F51 | Level 5 | LN11 | Recovering a cardinality

A finite set $X$ satisfies $\#\mathcal P(\mathcal P(X))=65536$. Find $\#X$ and the number of permutations of $X$.

### F52 | Level 5 | LN11 | Partitions into three blocks

How many partitions of a six-element set into exactly three nonempty blocks are there? First count onto functions to three labeled outputs, then account for the fact that the blocks of a partition have no labels.

### F53 | Level 5 | LN10 | Counterexamples for composites

Construct explicit functions on finite nonempty sets showing that a bijective composite $g\circ f:A\to C$ need not make $f$ surjective or $g$ injective. Then give a separate example showing $g\circ f\ne f\circ g$ even when both are well typed.

### F54 | Level 5 | LN09 | Finding a Regularity witness

Let $X=\{1,2,\{2\}\}$, using the set-theoretic natural numbers. Find every $y\in X$ for which $X\cap y=\varnothing$. Show the three intersections explicitly.

### F55 | Level 5 | LN10 | Repairing a definition

A proposed definition is $\lceil r\rceil=\sup\{m\in\mathbb Z\mid r\le m\}$. Identify the problem and give a corrected definition using $\inf$. Evaluate it at $r=-5/2$.

### F56 | Level 5 | PS07 | Deleting a repeated segment

A walk has value sequence $(a,b,c,d,b,e,f)$, with $a,b,c,d,e,f$ distinct. Delete the segment between the two occurrences of $b$ using indices $i=1,j=4$. Give the new sequence, its length, the index map $q$, and the shortened walk's endpoints.

### F57 | Level 5 | PS07 + LN11 | Counting graph homomorphisms

Count graph homomorphisms (a) $K_3\to K_4$ and (b) $P_3\to K_3$. In (b), also count monomorphisms. The graph $K_m$ is complete and loopless on $m$ vertices.

### F58 | Level 5 | PS07 + LN11 | Counting labeled graphs

On one fixed six-element vertex set, count (a) simple graphs with exactly five edges; (b) such graphs that contain three specified distinct edges and avoid two other specified distinct edges. Assume all five specified edges are distinct possible edges.

### F59 | Level 5 | PS07 | A family of path and cycle maps

For $n\in\mathbb N$, give the number of homomorphisms $P_n\to K_2$ and the number that are monomorphisms. For $n\ge3$, give the number of homomorphisms $C_n\to K_2$ as a function of the parity of $n$.

### F60 | Level 5 | LN11 + PS07 | Sharp triple threshold

Let
$$S=\{1,2,3,4,5,6,7,8,15,19,23,27\}.$$
Find the smallest integer $t$ such that every $t$-element subset of $S$ contains three distinct elements summing to $30$. Give a partition useful for the guarantee and a subset of size $t-1$ showing sharpness. A concise counting explanation suffices.


\newpage

# Part III: Proofs

Write complete proofs. Follow any explicit restriction on allowed assumptions.

## Level 1: Foundations

### P01 | Level 1 | LN08 | Uniqueness and extensionality

Prove that if $E$ and $F$ are empty sets, then $E=F$. Use Extensionality and the definition of emptiness.

### P02 | Level 1 | LN08 | The subset partial order

Using the definition of $\subseteq$ and Extensionality, prove reflexivity, antisymmetry, and transitivity of the subset relation.

### P03 | Level 1 | LN08 | Distributivity

Prove $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$ for arbitrary sets $A,B,C$.

### P04 | Level 1 | LN08 | Difference and inclusion

Prove $A\setminus B=\varnothing$ if and only if $A\subseteq B$.

### P05 | Level 1 | LN08 | Symmetric difference

Prove $A\triangle B=\varnothing$ if and only if $A=B$. You may use $A\triangle B=(A\setminus B)\cup(B\setminus A)$.

### P06 | Level 1 | LN08 | Power sets and intersections

Prove $\mathcal P(A\cap B)=\mathcal P(A)\cap\mathcal P(B)$.

### P07 | Level 1 | LN08 | Detecting inclusion with power sets

Prove $A\subseteq B$ if and only if $\mathcal P(A)\subseteq\mathcal P(B)$.

### P08 | Level 1 | LN08 | Unions and intersections of power sets

Prove $\bigcup\mathcal P(A)=A$ and $\bigcap\mathcal P(A)=\varnothing$ for every set $A$.

### P09 | Level 1 | LN10 | Cartesian product distributivity

Prove $A\times(B\cup C)=(A\times B)\cup(A\times C)$ using the Cartesian-product definition and the characteristic property of ordered pairs.

### P10 | Level 1 | LN10 + PS06 | Composing injections

Let $f:A\to B$ and $g:B\to C$ be injective. Prove $g\circ f:A\to C$ is injective.

### P11 | Level 1 | LN10 + PS06 | Composing surjections

Let $f:A\to B$ and $g:B\to C$ be surjective. Prove $g\circ f:A\to C$ is surjective.

### P12 | Level 1 | LN10 + PS06 | Consequences of a left inverse

Let $f:A\to B$ and $g:B\to A$ satisfy $g\circ f=\operatorname{id}_A$. Prove $f$ is injective and $g$ is surjective. Do not assume either property in advance.

## Level 2: Applying definitions

### P13 | Level 2 | LN08 | Restricted axioms: binary union

Prove that $A\cup B$ exists for arbitrary sets $A,B$. Allowed: Pairing, the unary Union axiom, Extensionality, and the definitions of roster notation and unions. Do not invoke the binary-union existence theorem.

### P14 | Level 2 | LN08 | Restricted axioms: intersections and differences

Prove existence of $A\cap B$ and $A\setminus B$ using Separation and Extensionality. Do not invoke a theorem already asserting their existence.

### P15 | Level 2 | LN09 | Regularity and self-membership

Prove that $x\notin x$ for every set $x$. Use Regularity and Pairing, without assuming this conclusion as a known theorem.

### P16 | Level 2 | LN09 | No three-cycles of membership

Prove that there do not exist sets $a,b,c$ with $a\in b$, $b\in c$, and $c\in a$. Use Regularity. You may assume finite sets exist; do not assume $a,b,c$ are distinct.

### P17 | Level 2 | LN09 + PS04 | Injectivity of successor

Assume no two sets can contain each other: $\neg(a\in b\land b\in a)$ for all $a,b$. Prove that $s(x)=x\cup\{x\}$ is injective on all sets.

### P18 | Level 2 | LN09 | Uniqueness of the least inductive set

Call $I$ inductive when $\varnothing\in I$ and $x\in I\Rightarrow s(x)\in I$. Suppose $N$ and $N'$ are inductive and each is a subset of every inductive set. Prove $N=N'$.

### P19 | Level 2 | LN09 | Deriving induction from Infinity

Suppose $\mathbb N$ is inductive and is contained in every inductive set, as in the lecture's Infinity axiom. Given a formula $\varphi$ with $\varphi(0)$ and $(\forall n\in\mathbb N)(\varphi(n)\Rightarrow\varphi(s(n)))$, prove $(\forall n\in\mathbb N)\varphi(n)$. Use Separation and leastness; do not assume induction itself.

### P20 | Level 2 | LN09 + PS04 | Transitive natural numbers

A set $X$ is $\in$-transitive when $y\in X$ and $z\in y$ imply $z\in X$. Prove by weak induction that every set-theoretic natural number is $\in$-transitive.

### P21 | Level 2 | LN08 + PS04 | Existence of finite sets

Prove by induction that for every $n\in\mathbb N$ and every list of $n$ sets $x_1,\ldots,x_n$, the roster set $\{x_1,\ldots,x_n\}$ exists. Allowed: existence of $\varnothing$, Pairing, binary-union existence, and Extensionality.

### P22 | Level 2 | LN10 + PS05 | Characteristic property of ordered pairs

For $(a,b)=\{\{a\},\{a,b\}\}$, prove $(a,b)=(c,d)$ if and only if $a=c$ and $b=d$. Do not take the characteristic property of ordered pairs for granted.

### P23 | Level 2 | LN10 + PS05 | Restricted axioms: product existence

Prove that $A\times B$ exists. You may use binary-union existence, Power, Separation, Extensionality, and the ordered-pair definition. Exhibit the ambient set to which you apply Separation.

### P24 | Level 2 | LN10 | Existence of a function collection

Prove that the collection of all functions $A\to B$, with fixed domain and codomain, is a set. You may assume $A\times B$ exists, and may use Power and Separation.

## Level 3: Exam-level reasoning

### P25 | Level 3 | LN10 + PS06 | Constructing a left inverse

Let $A,B$ be nonempty sets and $f:A\to B$ injective. Prove that $f$ has a left inverse $g:B\to A$. Make the definition on points outside the range explicit.

### P26 | Level 3 | LN10 + PS06 | Constructing a right inverse

Let $A,B$ be nonempty sets and $f:A\to B$ surjective. Prove that $f$ has a right inverse $h:B\to A$. You may use the theorem on existence of choice functions; identify the family to which it applies.

### P27 | Level 3 | LN10 | Left and right inverses coincide

Suppose $f:A\to B$, $g:B\to A$, and $h:B\to A$ satisfy $g\circ f=\operatorname{id}_A$ and $f\circ h=\operatorname{id}_B$. Prove $g=h$, and deduce uniqueness of a two-sided inverse.

### P28 | Level 3 | LN10 | Inverse of a composite

For bijections $f:A\to B$ and $g:B\to C$, prove $(g\circ f)^{-1}=f^{-1}\circ g^{-1}$. Explicitly verify both inverse equations and the function types.

### P29 | Level 3 | LN10 | Recovering injectivity of an outer map

Let $f:A\to B$ be surjective. If $g\circ f:A\to C$ is injective, prove $g:B\to C$ is injective.

### P30 | Level 3 | LN10 | Recovering surjectivity of an inner map

Let $g:B\to C$ be injective. If $g\circ f:A\to C$ is surjective, prove $f:A\to B$ is surjective.

### P31 | Level 3 | LN10 | Cancellation characterizes injections

Prove that $f:A\to B$ is injective if and only if the following property holds: for every set $T$ and functions $u,v:T\to A$, the equation $f\circ u=f\circ v$ implies $u=v$.

### P32 | Level 3 | LN10 | Cancellation characterizes surjections

Prove that $f:A\to B$ is surjective if and only if the following property holds: for every set $T$ and functions $u,v:B\to T$, the equation $u\circ f=v\circ f$ implies $u=v$.

### P33 | Level 3 | LN10 | A copy inside the codomain

Prove that $|A|\le|B|$ implies there is a subset $C\subseteq B$ with $|A|=|C|$. Construct $C$ and the bijection.

### P34 | Level 3 | LN10 | Transitivity of cardinal comparison

Using the definition in terms of injections, prove that $|A|\le|B|$ and $|B|\le|C|$ imply $|A|\le|C|$. Do not use numerical subtraction of cardinalities.

### P35 | Level 3 | LN11 | Infinitude of the naturals

Prove $\mathbb N$ is infinite. You may use the characterization that every finite set is bijective with some $n=\{0,\ldots,n-1\}$ and elementary facts about finite sums of natural numbers. Do not cite infinitude of $\mathbb N$ itself.

### P36 | Level 3 | LN11 + PS07 | Cofinite sets and infinitude

Prove (a) every cofinite subset of $\mathbb N$ is infinite; and (b) there are infinitely many cofinite subsets of $\mathbb N$. You may use infinitude of $\mathbb N$ and finiteness of unions of two finite sets.

## Level 4: Hard applications

### P37 | Level 4 | LN11 | Generalized pigeonhole principle

Let $A,B$ be finite sets with $B\ne\varnothing$ and $f:A\to B$. Prove that some $b\in B$ has at least $\lceil\#A/\#B\rceil$ preimages. You may use the sum rule for a finite disjoint partition, but not the generalized pigeonhole principle itself.

### P38 | Level 4 | LN11 | Finite self-maps

For a finite set $A$ and $f:A\to A$, prove that injectivity and surjectivity are equivalent. You may use the finite pigeonhole principle: there is no injection from a larger finite set into a smaller one, and no surjection from a smaller finite set onto a larger one.

### P39 | Level 4 | LN11 | Inclusion-exclusion from a partition

For finite sets $A,B$, prove $\#(A\cup B)=\#A+\#B-\#(A\cap B)$. Use a disjoint partition and the sum rule, rather than citing inclusion-exclusion.

### P40 | Level 4 | LN11 | Power-set size by induction

Prove by induction that a set with $n$ elements has exactly $2^n$ subsets. Do not cite the formula for the number of functions or power sets.

### P41 | Level 4 | LN11 | Pascal recurrence

For $n\ge0$ and $1\le k\le n+1$, give a combinatorial proof of
$$\binom{n+1}{k}=\binom nk+\binom n{k-1}.$$
Use the convention that a binomial coefficient is zero when its lower index exceeds its upper index.

### P42 | Level 4 | LN11 | Complement symmetry

Give a bijective proof that $\binom nk=\binom n{n-k}$ for $0\le k\le n$.

### P43 | Level 4 | LN11 | Summing binomial coefficients

Prove $\sum_{k=0}^{n}\binom nk=2^n$ by counting subsets. Do not substitute into the binomial theorem.

### P44 | Level 4 | LN11 | A weighted binomial identity

For $n\ge1$, prove
$$\sum_{k=0}^{n}k\binom nk=n2^{n-1}$$
by counting pairs $(x,S)$ where $S\subseteq X$, $x\in S$, and $\#X=n$.

### P45 | Level 4 | LN11 | Subsets as characteristic functions

For any set $X$, prove there is a bijection between $\mathcal P(X)$ and the set of functions $X\to\{0,1\}$. Give the map and establish both injectivity and surjectivity.

### P46 | Level 4 | LN11 | Deriving the combination formula

Prove $\binom nk=n!/[k!(n-k)!]$ for $0\le k\le n$ by counting permutations according to the set of their first $k$ entries. You may use the count $n!$ for permutations.

### P47 | Level 4 | LN08 + LN11 | Cofinite closure

Let $Y,Z$ be cofinite subsets of an arbitrary set $X$. Prove that both $Y\cap Z$ and $Y\cup Z$ are cofinite in $X$. You may use finiteness of a finite union and of a subset of a finite set.

### P48 | Level 4 | LN11 + PS07 | A general triple pigeonhole argument

Let $X$ be partitioned into $m\ge1$ disjoint three-element blocks. Prove that every subset $Y\subseteq X$ with $\#Y\ge2m+1$ contains an entire block. Show that the bound $2m+1$ cannot be lowered in this general statement.

## Level 5: Synthesis and challenge

### P49 | Level 5 | PS07 | Reversing walks and paths

Let $f:P_k\to G$ be a walk from $v$ to $w$. Define $r(i)=f(k-i)$ for $0\le i\le k$. Prove that $r$ is a walk from $w$ to $v$. Prove also that $r$ is a path whenever $f$ is a path.

### P50 | Level 5 | PS07 | Composing graph maps

Prove that the composite of graph homomorphisms $f:G\to H$ and $h:H\to K$ is a graph homomorphism. Deduce that applying $h$ to a walk in $H$ gives a walk in $K$, and that applying an injective $h$ to a path gives a path.

### P51 | Level 5 | PS07 | Adjacent vertices cannot collapse

Let $f:G\to H$ be a homomorphism between simple loopless graphs. Prove adjacent vertices of $G$ have different images. Deduce that if every two distinct vertices of $G$ are adjacent, then $f$ is injective.

### P52 | Level 5 | PS07 | Cycle parity

For $n\ge3$, prove that a homomorphism $C_n\to K_2$ exists if and only if $n$ is even. Here $K_2$ has vertices $0,1$ and the single edge $\{0,1\}$.

### P53 | Level 5 | PS07 | Strong induction: every walk contains a path

Prove that for every graph $G$ and vertices $v,w\in V(G)$, existence of a walk from $v$ to $w$ implies existence of a path from $v$ to $w$. Use strong induction on the walk length. If you delete a repeated segment, define the new vertex map and justify its edge condition and endpoints.

### P54 | Level 5 | PS07 + LN11 | A path-length bound

Let $G$ have $n\ge1$ vertices. Prove that if a walk from $v$ to $w$ exists, then a path from $v$ to $w$ of length at most $n-1$ exists. Also prove a walk of minimum possible length between these endpoints is already a path. You may use P53 and its repeated-segment deletion construction.

### P55 | Level 5 | PS07 + LN11 | Edge injection induced by a monomorphism

Suppose $h:G\hookrightarrow H$ is an injective graph homomorphism. Prove that $\psi:E(G)\to E(H)$ defined by $\psi(\{u,v\})=\{h(u),h(v)\}$ is well defined and injective. Deduce bounds on the numbers of vertices and edges.

### P56 | Level 5 | PS07 + LN11 | Counting all labeled graphs

Fix a vertex set $V$ with $\#V=n$. Prove that the maximum number of edges of a simple graph on $V$ is $\binom n2$, and that the number of distinct such graphs is $2^{\binom n2}$. Graphs are counted on the fixed vertex set, rather than up to relabeling.

### P57 | Level 5 | PS07 + LN11 | Repeated degrees

For a vertex $v$ in a simple graph $G$, define $\deg(v)$ to be the number of vertices adjacent to $v$. Prove that a graph with $n\ge2$ vertices has two distinct vertices of the same degree.

### P58 | Level 5 | LN08 + LN10 | Stretch: a diagonal argument

Using only power sets, Separation, and the definitions of injection and surjection, prove $|A|<|\mathcal P(A)|$ for every set $A$. This is an advanced synthesis problem, rather than a theorem stated in the uploaded notes. Do not cite Cantor's theorem.

### P59 | Level 5 | LN10 | Stretch: an infinite product

Prove $|\mathbb N\times\mathbb N|=|\mathbb N|$ by giving injections both ways and applying Cantor-Schroder-Bernstein. You may use ordinary integer arithmetic, parity, and exponent laws. A useful candidate is $(a,b)\mapsto2^a(2b+1)$.

### P60 | Level 5 | LN10 | Stretch: splitting an idempotent

Let $p:X\to X$ satisfy $p\circ p=p$, and put $R=\operatorname{ran}(p)$. Prove that $p$ factors as $X\xrightarrow{r}R\xrightarrow{i}X$ with $r\circ i=\operatorname{id}_R$ and $i\circ r=p$, where $i$ is inclusion. Deduce that if $p$ is injective or surjective, then $p=\operatorname{id}_X$.


\newpage

# Reference notes

## Sources and scope notes

The primary sources are the user's uploaded Fall 2026 lecture notes **ln08.pdf, ln09.pdf, ln10.pdf, ln11.pdf**, homework **ps04.pdf, ps05.pdf, ps06(1).pdf, ps07(1).pdf**, practice paper **ep01.pdf**, and solution scan **es01.pdf**. The solution scan controls interpretation of the practice paper's intended questions. References such as LN08 and PS07 in question labels identify the relevant course material, not a claim that the question was copied from it.

The course websites were checked on **November 15, 2026**:

- [Instructor course archive](https://cedre.tech/).
- [Current Fall 2026 notes index](https://cs173.tech/resources/notes): Chapter 02 lists LN08-LN12. LN12's linked PDF and source were unavailable at the time of checking; no claim is made to cover unseen material from that note.
- [Current problem-set index](https://cs173.tech/assignments/problems).
- [Current practice-exam index](https://cs173.tech/assignments/exams).
- [Fall solution set 4](https://cs173.tech/assignments/problems/problem_set_04/ss04.pdf) and [solution set 5](https://cs173.tech/assignments/problems/problem_set_05/ss05.pdf), used as supplementary checks on homework style and constructions. Linked solution sets 6 and 7 were unavailable.
- [Spring 2026 notes archive](https://cedre.tech/teaching/2026/spring/cs173/resources/notes.html), consulted for background on the numerical-structure conventions. Earlier-semester number-theory topics were not added to this bank.

Solutions are independently written arguments. General proof questions may use the chapter's established definitions and theorems unless their prompt narrows the allowed assumptions. The diagonal argument and the infinite-product exercise are marked stretch, so they are not presented as additional announced exam content.
