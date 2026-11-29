from pathlib import Path
from collections import Counter
import json
import re
import runpy

ROOT = Path(__file__).resolve().parents[1]
ns = {'__name__':'bank_source'}
for name in ['build_bank.py','free_response.py','proofs.py','proofs_more.py','proofs_graph.py']:
    exec(compile((ROOT/'tmp'/name).read_text(),name,'exec'),ns)
BANK=ns['BANK']
assert Counter(q['kind'] for q in BANK)=={'M':60,'F':60,'P':60}
BY_ID={q['id']:q for q in BANK}
assert len(BY_ID)==180
LEVELS={1:'Foundations',2:'Applying definitions',3:'Exam-level reasoning',4:'Hard applications',5:'Synthesis and challenge'}
KINDS={'M':'Multiple choice','F':'Free response - no formal proofs','P':'Proofs'}

EXAMS=[]
fps=[['F04','F22','P03','P20','P13'],
     ['F09','F31','P10','P21','P23'],
     ['F20','F39','P27','P40','P19'],
     ['F26','F48','P12','P49','P24'],
     ['F38','F56','P37','P53','P14'],
     ['F51','F60','P48','P52','P22']]
for e in range(6):
    ms=[f'M{12*l+2*e+j:02}' for l in range(5) for j in [1,2]]
    EXAMS.append(ms+fps[e])
assert len({x for exam in EXAMS for x in exam[:10]})==60
assert all(len(exam)==15 and all(i in BY_ID for i in exam) for exam in EXAMS)

SCOPE=r'''This bank contains **180 questions with worked solutions**: 60 multiple choice (M01-M60), 60 free response (F01-F60), and 60 proofs (P01-P60). Each format has five levels, with 12 questions per level. Levels are a study progression, not a prediction of the exam's difficulty.

**Core scope.** The uploaded Fall 2026 LN08-LN11 and PS04-PS07 determine the content. Sets and axioms, set-theoretic naturals, basic algebraic structures, functions, relative cardinality, finite counting, and the graph definitions in PS07 are covered. The current fall notes index lists LN12 on graph theory, but its PDF and source links were unavailable when checked. Graph questions are therefore grounded in the uploaded PS07; additional LN12 topics are not assumed. Earlier course material was consulted only as supplementary context, without expanding the core syllabus.

**Exam structure.** The supplied ES01 solution scan was used to interpret the intended first-midterm prompts wherever EP01 and ES01 differed. The six mixed papers below use its structure: 10 multiple-choice questions, 2 non-proof responses, and 3 proofs. The new bank's multiple-choice questions each have exactly one correct answer. The proof bank includes general arguments, induction, and exercises with explicitly restricted assumptions. These are original practice materials, with deliberate revisits of foundational homework results; they are not official exam questions or a forecast.

**Stretch boundary.** P58-P60 are explicitly marked synthesis exercises. Their conclusions are derived from the chapter's tools rather than assumed as additional syllabus theorems. Complete the core questions before using these as an extra challenge.

**Conventions.** $\mathbb N$ includes $0$. A natural number $n$ is the set $\{0,\ldots,n-1\}$, and $s(x)=x\cup\{x\}$. Write $\#A$ for a finite set's numerical size, and $|A|\le|B|$ for the existence of an injection $A\to B$. A function includes its declared domain and codomain, matching the lecture convention. Its graph is the set of ordered pairs. All graph questions use finite, simple, undirected, loopless graphs; $P_k$ has $k+1$ vertices and length $k$. $K_m$ denotes the graph on $m$ vertices containing every two-element edge.

**Clean statements.** Ceiling is the least integer at least the input, so its bounds-based formula uses an infimum, as F55 explains. Pigeonhole ratios use a nonempty box set; nonempty-domain assumptions are stated when constructing arbitrary left inverses. Empty-function cases are treated directly. Graph questions use homomorphisms and monomorphisms and do not rely on the handout's terminology for a bijective homomorphism. Each binomial coefficient denotes a count, and finite sums have the indicated consistent endpoints.
'''

STUDY=r'''## How to use the bank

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
'''
for e,ids in enumerate(EXAMS,1):
    STUDY+=f"| {e} | {', '.join(ids[:10])} | {', '.join(ids[10:12])} | {', '.join(ids[12:])} |\n"

TOPICS=r'''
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
'''

SOURCES=r'''## Sources and scope notes

The primary sources are the user's uploaded Fall 2026 lecture notes **ln08.pdf, ln09.pdf, ln10.pdf, ln11.pdf**, homework **ps04.pdf, ps05.pdf, ps06(1).pdf, ps07(1).pdf**, practice paper **ep01.pdf**, and solution scan **es01.pdf**. The solution scan controls interpretation of the practice paper's intended questions. References such as LN08 and PS07 in question labels identify the relevant course material, not a claim that the question was copied from it.

The course websites were checked on **November 15, 2026**:

- [Instructor course archive](https://cedre.tech/).
- [Current Fall 2026 notes index](https://cs173.tech/resources/notes): Chapter 02 lists LN08-LN12. LN12's linked PDF and source were unavailable at the time of checking; no claim is made to cover unseen material from that note.
- [Current problem-set index](https://cs173.tech/assignments/problems).
- [Current practice-exam index](https://cs173.tech/assignments/exams).
- [Fall solution set 4](https://cs173.tech/assignments/problems/problem_set_04/ss04.pdf) and [solution set 5](https://cs173.tech/assignments/problems/problem_set_05/ss05.pdf), used as supplementary checks on homework style and constructions. Linked solution sets 6 and 7 were unavailable.
- [Spring 2026 notes archive](https://cedre.tech/teaching/2026/spring/cs173/resources/notes.html), consulted for background on the numerical-structure conventions. Earlier-semester number-theory topics were not added to this bank.

Solutions are independently written arguments. General proof questions may use the chapter's established definitions and theorems unless their prompt narrows the allowed assumptions. The diagonal argument and the infinite-product exercise are marked stretch, so they are not presented as additional announced exam content.
'''

def question_text(item, solution=False, mock=False):
    level=item['level']
    out=f"### {item['id']} | Level {level} | {item['topic']}\n\n{item['prompt']}\n\n"
    if item['kind']=='M':
        for letter,opt in zip('ABCD',item['options']):
            out+=f"**{letter}.** {opt}  \n"
        out+='\n'
    if solution:
        out+='**Worked solution.** '+item['solution']+'\n\n'
    elif mock and item['kind']=='F':
        out+='\\vspace{1.1in}\n\n'
    elif mock and item['kind']=='P':
        out+='\\vfill\n\n'
    return out

def metadata(title,subtitle):
    return f'''---
title: "{title}"
subtitle: "{subtitle}"
author: "CS 173 | Discrete Structures | Fall 2026"
date: "Practice bank prepared November 15, 2026"
lang: en-US
---

'''

def make_booklet(solutions):
    title='CS 173 Midterm 2'
    subtitle='180 questions with fully worked solutions' if solutions else '180-question practice booklet'
    s=metadata(title,subtitle)
    s+='\\newpage\n\n# Start here\n\n'+SCOPE+'\n'+STUDY+TOPICS+'\n'
    if solutions:
        s+='\\newpage\n\n# Multiple-choice quick key\n\nThe full explanations follow in Part I.\n\n'
        s+='| Questions | Answers |\n|---|---|\n'
        for start in range(1,61,10):
            ids=[f'M{n:02}' for n in range(start,start+10)]
            keys='; '.join(f"{i}: {'ABCD'[BY_ID[i]['answer']]}" for i in ids)
            s+=f"| M{start:02}-M{start+9:02} | {keys} |\n"
    for kind in 'MFP':
        s+=f"\n\\newpage\n\n# Part {'I' if kind=='M' else 'II' if kind=='F' else 'III'}: {KINDS[kind]}\n\n"
        if kind=='M':
            s+='Select exactly one answer in each question. Every item has one correct option.\n\n'
        elif kind=='F':
            s+='Give the requested value, construction, classification, counterexample, or concise explanation. Formal proofs are not required.\n\n'
        else:
            s+='Write complete proofs. Follow any explicit restriction on allowed assumptions.\n\n'
        for level in range(1,6):
            s+=f"## Level {level}: {LEVELS[level]}\n\n"
            for item in BANK:
                if item['kind']==kind and item['level']==level:
                    s+=question_text(item,solutions)
    s+='\n\\newpage\n\n# Reference notes\n\n'+SOURCES
    return s

OUT=ROOT/'output'
OUT.mkdir(exist_ok=True)
(OUT/'CS173_Midterm2_Questions.md').write_text(make_booklet(False))
(OUT/'CS173_Midterm2_Worked_Solutions.md').write_text(make_booklet(True))
(OUT/'CS173_Midterm2_Complete_Bank.md').write_text(make_booklet(True).replace('\\newpage\n','').replace('\\vfill\n',''))

mock=metadata('CS 173 Midterm 2','Six mixed practice exams | questions only')
mock+='\\newpage\n\n# Instructions\n\n'
mock+='Each paper contains 10 multiple-choice questions, 2 non-proof responses, and 3 proofs, matching the first practice midterm\'s section structure. Questions are drawn from the 180-question bank and retain their IDs for lookup in the worked-solutions booklet. Select exactly one option for each multiple-choice question. Use separate paper if more space is needed.\n\n'
mock+='The papers cover Fall 2026 LN08-LN11 plus the uploaded PS07 graph definitions. P58-P60 are additional stretch exercises and are not included in these papers. An optional study budget is 75 minutes per paper; the official duration and marks have not been assumed. For a 100-point practice score, assign 2 points per M question, 10 per F question, and 20 per P question.\n\n'
mock+='All mathematical conventions and source qualifications in the full bank apply here: $\mathbb N$ includes zero, functions include declared types, and graphs are finite, simple, undirected, and loopless. The missing LN12 note is not assumed.\n\n'
for e,ids in enumerate(EXAMS,1):
    mock+=f"\\newpage\n\n# Practice paper {e}\n\nName: __________________________  Date: __________________\n\n## Multiple choice\n\n"
    for id in ids[:10]: mock+=question_text(BY_ID[id],False,True)
    mock+='\\newpage\n\n## Free response\n\n'
    for id in ids[10:12]:mock+=question_text(BY_ID[id],False,True)
    for id in ids[12:]:
        mock+='\\newpage\n\n## Proof\n\n'+question_text(BY_ID[id],False,True)
(OUT/'CS173_Midterm2_Six_Practice_Exams.md').write_text(mock)
(ROOT/'tmp/bank.json').write_text(json.dumps(BANK,indent=2))
print(json.dumps({'questions':len(BANK),'types':dict(Counter(q['kind'] for q in BANK)),'files':[p.name for p in OUT.glob('*.md')],'words_with_solutions':len(make_booklet(True).split())},indent=2))
