# Automata Theory in One Look

Read this once, top to bottom. Every topic is laid out the same way: **what it is (one line)**, then **the recipe**, then **one worked example in exam format**. The 2025 paper questions are solved right where their topic is, marked **[2025]**. The paper has 5 questions, each with 3 parts of 4.5 marks, and every part is one of the recipes below.

**How to write any answer for full marks:** definition or formal tuple first, then the construction with every step shown (tables, not just the final machine), then a **verify** line where you run 2 or 3 strings through it.

---

## 0. The one picture that organises the whole subject

<img alt="Chomsky hierarchy" src="images/at-chomsky.svg" style="width:80%">

Each machine below has more memory than the one before, so it recognises more languages:

| Type | Language | Grammar rule shape | Machine | Memory |
| --- | --- | --- | --- | --- |
| 3 | Regular | A → aB or A → a | Finite automaton (FA) | states only |
| 2 | Context-free | A → anything | Pushdown automaton (PDA) | + a stack |
| 1 | Context-sensitive | α → β with \|α\| ≤ \|β\| | Linear bounded automaton (LBA) | tape the size of the input |
| 0 | Recursively enumerable | α → β, no limit | Turing machine (TM) | unlimited tape |

Regular ⊂ CFL ⊂ CSL ⊂ RE. **[2025 Q3(c)]** "Compare the four Chomsky types" is answered by this table, plus one example language each: a\*b\* (type 3), aⁿbⁿ (type 2), aⁿbⁿcⁿ (type 1), the halting language (type 0).

**Words you need:** an **alphabet** Σ is a set of symbols, e.g. {0, 1}. A **string** is a finite sequence of symbols, and ε is the empty string. A **language** is a set of strings. "The machine accepts L" means it says yes to exactly the strings in L.

---

## 1. Unit 1: Finite Automata

### 1.1 DFA (deterministic finite automaton)

**What it is:** a set of states joined by arrows. You read the input one symbol at a time, follow the arrow for that symbol, and accept if you end in a final (double-circle) state.

**Formal:** M = (Q, Σ, δ, q₀, F), where Q is the states, Σ the alphabet, δ: Q × Σ → Q the transition function, q₀ the start state and F the final states. "Deterministic" means **exactly one** arrow per symbol from every state.

**Design recipe:** make one state for each fact you must remember about what you've read so far. Then draw every arrow; a DFA must have all of them.

Strings ending in 1 (remember: was the last symbol a 1?):

<img alt="DFA for strings ending in 1" src="images/at-dfa-ends1.svg" style="width:45%">

Strings containing 01 (remember how much of "01" you have already seen):

<img alt="DFA for strings containing 01" src="images/at-dfa-contains01.svg" style="width:62%">

Other common designs: even number of 0s (2 states: even, odd); number of 1s mod 3 (3 states: 0, 1, 2); starts with a and ends with b.

**[2025 Q1(a)] State diagram vs state table.**

- **Diagram:** a graph with circles for states, labelled arrows for moves, an arrow in to the start state and double circles for final states. It shows paths and loops at a glance, so it's easiest for understanding and tracing a string.
- **Table:** one row per state and one column per symbol; each entry is the next state, → marks the start and \* marks final states. It's complete, easy to check for missing moves and easy to program, and it's what NFA→DFA conversion and minimisation are done on.

Draw the same small DFA both ways as your example.

### 1.2 NFA and converting it to a DFA

**What it is:** an **NFA** (non-deterministic FA) may have several arrows for the same symbol, or none (δ: Q × Σ → set of states). It accepts if **any** path ends in a final state. NFAs and DFAs are **equally powerful**: every NFA can be turned into a DFA.

**Subset construction recipe:**

1. The DFA start state is {q₀}.
2. For each DFA state S and symbol a: next state = the union of δ(q, a) over every q in S.
3. Keep going until no new sets appear (∅ becomes a dead state).
4. A DFA state is final if its set contains any NFA final state.

**[2025 Q1(b)]** δ(q0,0)={q0,q1}, δ(q0,1)={q0}, δ(q1,1)={q2}, δ(q2,0)={q1,q2}; q2 is final.

<img alt="NFA from the 2025 paper" src="images/at-nfa-2025.svg" style="width:55%">

| DFA state | 0 | 1 |
| --- | --- | --- |
| → A = [q0] | [q0,q1] = B | [q0] = A |
| B = [q0,q1] | [q0,q1] = B | [q0,q2] = C |
| \* C = [q0,q2] | [q0,q1,q2] = D | [q0] = A |
| \* D = [q0,q1,q2] | [q0,q1,q2] = D | [q0,q2] = C |

<img alt="Equivalent DFA" src="images/at-dfa-2025.svg" style="width:75%">

C and D are final because they contain q2. Verify `01`: A → B → C, accepted (the NFA path is q0 → q1 → q2).

### 1.3 Minimising a DFA

**What it is:** merge states that behave the same on every future input. The result is the smallest DFA for that language.

**Partition recipe:**

1. Delete states that can't be reached from the start.
2. **P₀:** split into {final} and {non-final}.
3. **Next round:** two states stay in the same group only if, for every symbol, they move into the same group as each other. Otherwise split them.
4. Stop when a round changes nothing. Each group becomes one state.

(The "table filling" or "matrix method" gives the same answer: mark every (final, non-final) pair, then keep marking any pair that some symbol sends to an already-marked pair. Pairs left unmarked are equivalent.)

**[2025 Q1(c)]** A(0→B,1→C), B(0→A,1→D), C\*(0→E,1→F), D(0→E,1→F), E\*(0→E,1→F), F(0→F,1→F); start A.

- P₀ = {C, E} {A, B, D, F}
- P₁: on (0, 1), A goes to (non-final, final), B to (non, non), D to (final, non), F to (non, non). C and E both go to (final, non). So P₁ = {C, E} {A} {B, F} {D}.
- P₂: B on 0 goes to A but F on 0 goes to F, which are different groups, so split. P₂ = {C, E} {A} {B} {D} {F}.
- P₃ = P₂, so stop. **Only C ≡ E: 5 states.**

<img alt="Minimised DFA" src="images/at-min-dfa-2025.svg" style="width:68%">

Verify: `10` gives A→C→E in the original and A→CE→CE in the minimised DFA, both accept. `11` gives A→C→F, F is non-final in both, both reject.

### 1.4 Mealy and Moore machines (machines that output, not accept)

| | Moore | Mealy |
| --- | --- | --- |
| Output depends on | the state only | the state **and** the input |
| Written | inside the state, q/0 | on the arrow, a/0 |
| Output length for n inputs | n + 1 (the start state outputs too) | n |
| Tuple | (Q, Σ, Δ, δ, λ, q₀), λ: Q → Δ | same, λ: Q × Σ → Δ |

<img alt="Moore machine counting 1s mod 3" src="images/at-moore-mod3.svg" style="width:42%">

**Moore → Mealy:** put the target state's output on each arrow coming into it.

**Mealy → Moore:** if arrows coming into state q carry different outputs, split q into q/0 and q/1. Each copy gets the incoming arrows that carry its output, and copies the outgoing arrows of q.

---

## 2. Unit 2: Regular Expressions, Arden, Pumping Lemma

### 2.1 Regular expressions (RE)

**What it is:** a formula for a regular language, built from three operations:

- **+** means "or"
- writing two things next to each other means "followed by"
- **\*** means "zero or more times"

| RE | Language |
| --- | --- |
| (a+b)\* | every string |
| (a+b)\*abb | ends in abb |
| a\*b\* | some a's then some b's |
| (0+1)\*00(0+1)\* | contains 00 |
| 1\*(01\*01\*)\* | even number of 0s |

**Identities (use them by name in simplification):**

- ε + RR\* = R\*
- R + R = R
- R(SR)\* = (RS)\*R
- (R\*)\* = R\*
- (a+b)\* = (a\*b\*)\*
- ∅R = ∅
- εR = R

**[2025 Q2(a)]** Simplify ((a+b)\*a(a+b)\*) + ((a+b)\*b(a+b)\*).

- The first term is the strings containing at least one a; the second is the strings containing at least one b.
- Their union is every non-empty string: (a+b)\*(a+b)(a+b)\*.
- Factor: it is (a+b)(a+b)\*, which is **(a+b)⁺**. In words, every string except ε.

**RE ↔ FA:** Kleene's theorem says they describe exactly the same languages.

- **RE → FA** (Thompson's construction):
  - for a + b, branch with ε-moves into the two machines;
  - for ab, chain the two machines;
  - for a\*, add an ε-loop back plus an ε-skip.
- **FA → RE:** use Arden's theorem.

### 2.2 Arden's theorem (FA → RE)

**Statement:** if P does not contain ε, the equation R = Q + RP has the unique solution **R = QP\***.

**Recipe:**

1. Write one equation per state: the state = the sum of (source state)(input) over each arrow coming in. Add + ε to the start state.
2. Solve the equations using R = Q + RP ⇒ R = QP\*.
3. The answer is the sum of the final states' expressions.

**Example:** q1 is the start state, q1 -a→ q2, q2 -b→ q1, and q2 is final.

- q1 = ε + q2 b
- q2 = q1 a
- Substitute: q1 = ε + q1 ab. By Arden, q1 = (ab)\*.
- So q2 = **(ab)\*a**.

### 2.3 Pumping lemma (to prove a language is NOT regular)

<img alt="Pumping lemma picture" src="images/at-pumping.svg" style="width:62%">

**Statement:** if L is regular, there is a number p (the number of states) such that every w in L with |w| ≥ p can be split as w = xyz with:

1. |xy| ≤ p,
2. |y| ≥ 1,
3. xyⁱz ∈ L for every i ≥ 0.

**Why it's true:** a string longer than the number of states must repeat a state, and that repeated part, y, is a loop you can go round any number of times.

**Proof recipe (a game against an opponent):**

1. Assume L is regular, with pumping length p.
2. **You** pick a w ∈ L with |w| ≥ p.
3. The opponent picks any split xyz that obeys rules 1 and 2. Because |xy| ≤ p, y sits inside the first p symbols.
4. **You** pick an i that pushes xyⁱz out of L. That is a contradiction, so L is not regular.

**Example: L = {aⁿbⁿ}.** Pick w = aᵖbᵖ. Since |xy| ≤ p, y = aᵏ with k ≥ 1. Then xy²z = aᵖ⁺ᵏbᵖ, which has more a's than b's, so it's not in L. **Not regular.**

**[2025 Q2(b)] Effectiveness and limitations:**

- **Effective:** it proves non-regularity for languages like aⁿbⁿ, palindromes and aⁿ².
- **Limitations:**
  - It is a **necessary, not sufficient** condition. Some non-regular languages satisfy it, so it can never prove a language **is** regular.
  - You must handle **every** possible split.
  - A badly chosen w proves nothing.
  - To show a language is regular, build a DFA or RE instead. Myhill–Nerode or closure properties are the stronger tools.

**[2025 Q2(c)]** L = {w over {a, b} : #ab = #ba}.

- **Trap: this L is regular**, so the pumping lemma can't show it's non-regular.
- Reason: as you read the string, ab and ba alternate (each change from a to b gives an ab, each change from b to a gives a ba). So the counts are equal exactly when the string starts and ends with the same symbol, or has length 0 or 1.
- **RE: ε + a + b + a(a+b)\*a + b(a+b)\*b.** A 5-state DFA recognises it.
- Checks: `aba` has ab = ba = 1, in L. `ab` has ab = 1, ba = 0, not in L.
- Write: "the pumping lemma's conditions are satisfied (pumping inside the middle keeps the first and last symbols), so it fails to prove non-regularity; the RE shows L is regular."

### 2.4 Closure properties (one table, frequently asked)

| Operation | Regular | Context-free |
| --- | --- | --- |
| Union, concatenation, star | closed | closed |
| Intersection | closed | **not** closed |
| Complement | closed | **not** closed |
| Intersection with a regular language | closed | closed |

Decidable for regular languages: emptiness, finiteness, membership, equivalence. For CFLs, emptiness, finiteness and membership are decidable, but **equivalence and ambiguity are not**.

---

## 3. Unit 3: Context-Free Grammars

### 3.1 What a CFG is and how to design one

**Formal:** G = (V, T, P, S): V are the variables (capital letters), T the terminals, P the rules A → string, and S the start variable. L(G) is every string of terminals derivable from S.

**Design recipe:** **generate matching parts together, from the outside in.** For a union of two languages, use S → S₁ | S₂.

| Language | Grammar |
| --- | --- |
| aⁿbⁿ, n ≥ 0 | S → aSb \| ε |
| palindromes | S → aSa \| bSb \| a \| b \| ε |
| aⁿb²ⁿ | S → aSbb \| ε |
| balanced brackets | S → (S) \| SS \| ε |
| aⁿbᵐ, m ≥ n | S → aSb \| B, B → bB \| ε |

**[2025 Q3(a)]** L = {aⁿbᵐ : n, m ≥ 1, n = m or n = 2m}.

- **S → A | B**
- **A → aAb | ab** (n = m)
- **B → aaBb | aab** (n = 2m)

Verify:

- `aabb`: S ⇒ A ⇒ aAb ⇒ aabb (n = m = 2).
- `aab`: S ⇒ B ⇒ aab (n = 2, m = 1).
- `aaaabb`: S ⇒ B ⇒ aaBb ⇒ aaaabb (n = 4, m = 2).
- `abb` can't be derived (n = 1, m = 2 fits neither case).

### 3.2 Derivations, parse trees, ambiguity

- **LMD (leftmost derivation):** always expand the leftmost variable.
- **RMD (rightmost derivation):** always expand the rightmost variable.
- **Parse tree:** S at the root, each variable's children are the right side of the rule used, and the leaves read left to right give the string.

**[2025 Q3(b)]** S → NP VP, NP → Det N, VP → V NP, Det → the, N → man | telescope, V → saw. String: "the man saw the telescope".

- **LMD:** S ⇒ NP VP ⇒ Det N VP ⇒ the N VP ⇒ the man VP ⇒ the man V NP ⇒ the man saw NP ⇒ the man saw Det N ⇒ the man saw the N ⇒ the man saw the telescope.
- **RMD:** S ⇒ NP VP ⇒ NP V NP ⇒ NP V Det N ⇒ NP V Det telescope ⇒ NP V the telescope ⇒ NP saw the telescope ⇒ Det N saw the telescope ⇒ Det man saw the telescope ⇒ the man saw the telescope.

<img alt="Parse tree" src="images/at-parse-tree.svg" style="width:62%">

**Ambiguity comment:** the LMD and RMD give the **same** tree, and every variable has only one rule that can produce the next word, so every sentence has exactly one parse tree. The grammar is **unambiguous**. (A real English grammar with a rule like VP → V NP PP would make "saw the man with a telescope" ambiguous.)

**Ambiguous** means some string has **two parse trees** (equivalently, two LMDs). The classic example is E → E+E | E\*E | id with the string id+id\*id:

<img alt="Two parse trees for id + id * id" src="images/at-ambiguity.svg" style="width:70%">

### 3.3 Simplifying a CFG and Chomsky Normal Form (CNF)

**Simplify, in this order:**

1. **Remove ε-rules.** Find the nullable variables. For every rule that uses them, add a copy with them deleted.
2. **Remove unit rules** (A → B). Give A all of B's non-unit rules, then delete the unit rule.
3. **Remove useless symbols.** First delete variables that never reach a terminal string, then delete anything unreachable from S.

Example: S → aA | B, A → aA | ε, B → b | C, C → Cc, D → d.

- ε step: S → aA | a | B, A → aA | a.
- Unit step: S → aA | a | b | Cc, and B → b | Cc.
- Useless step: C never ends, so delete it everywhere. B and D are now unreachable, so delete them.
- **Result: S → aA | a | b, A → aA | a.**

**CNF:** every rule is **A → BC** or **A → a**.

1. Simplify first.
2. Replace each terminal inside a long rule with a new variable (Cₐ → a).
3. Break long right sides into a chain of pairs.

Example: S → aSb | ab.

- Replace terminals: S → ASB | AB, with A → a and B → b.
- Break the long rule: **S → AX | AB, X → SB, A → a, B → b.**

---

## 4. Unit 4: Pushdown Automata

### 4.1 What a PDA is

**A PDA is an FA plus a stack.** You can only push on top or pop from the top (last in, first out). The stack is unlimited, which is what lets a PDA count.

<img alt="FA vs PDA block diagram" src="images/at-fa-vs-pda.svg" style="width:85%">

**Formal:** M = (Q, Σ, Γ, δ, q₀, Z₀, F). Compared with a DFA it adds Γ (the stack alphabet) and Z₀ (the starting stack symbol).

A move δ(q, a, X) = (p, γ) means: in state q, reading a (or ε), with X on top of the stack → go to state p and **replace X by γ**.

- γ = ε pops X.
- γ = aX pushes a.
- γ = X leaves the stack unchanged.

**Two ways to accept** (equally powerful):

- **By final state:** the input is finished and the machine is in a state of F.
- **By empty stack:** the input is finished and the stack is completely empty.

**[2025 Q4(a)] FA vs PDA:**

| | FA | PDA |
| --- | --- | --- |
| Memory | finite (the current state only) | states + an unlimited stack |
| Tuple | 5-tuple | 7-tuple (adds Γ, Z₀) |
| A move uses | state + input | state + input or ε + top of stack |
| Accepts | regular languages | context-free languages (strictly more) |
| Determinism | DFA = NFA in power | DPDA weaker than NPDA |

**How the stack helps** (aⁿbⁿ, which no FA can accept because it would need to count without limit):

- push one a for each a read;
- pop one a for each b read;
- accept if Z₀ is back on top exactly when the input ends.

The PDA's memory grows with n, while an FA's is fixed.

### 4.2 PDA design recipes

| Language | Stack plan |
| --- | --- |
| aⁿbⁿ | push for each a, pop for each b, accept at Z₀ |
| aⁿb²ⁿ | push **two** for each a |
| aⁿbᵐcⁿ | push for each a, ignore the b's, pop for each c |
| wcwᴿ | push until c, then pop and match (deterministic) |
| wwᴿ | push, **guess** the middle with an ε-move, then pop and match (non-deterministic) |
| equal a's and b's | push whichever letter is ahead, pop when the other arrives |

Equal a's and b's (one state, the stack holds the surplus):

<img alt="PDA for equal a's and b's" src="images/at-pda-equal.svg" style="width:55%">

The moves:

- δ(q, a, Z₀) = (q, AZ₀) and δ(q, b, Z₀) = (q, BZ₀): the first surplus letter.
- δ(q, a, A) = (q, AA) and δ(q, b, B) = (q, BB): more of the same letter.
- δ(q, a, B) = (q, ε) and δ(q, b, A) = (q, ε): one of each cancels.
- δ(q, ε, Z₀) = (qf, Z₀): nothing is left over, so accept.

wwᴿ (even palindromes):

<img alt="PDA for ww reverse" src="images/at-pda-wwr.svg" style="width:70%">

A DPDA can't do wwᴿ because nothing marks the middle. After reading `ab`, the next `b` must be popped for `abba` but pushed for `abbbba`. This is why **NPDA > DPDA**.

**[2025 Q4(b)]** δ(q0,a,Z₀)=(q0,aZ₀), δ(q0,a,a)=(q0,aa), δ(q0,b,a)=(q1,ε), δ(q1,b,a)=(q1,ε), δ(q1,ε,Z₀)=(qf,Z₀).

- **What it does:** each a is pushed and each b pops one a. When only Z₀ is left, the ε-move goes to qf.
- **L = {aⁿbⁿ : n ≥ 1}, accepted by final state** (qf). The stack is **not** emptied, because Z₀ stays.
- Accepted trace: (q0, aabb, Z₀) ⊢ (q0, abb, aZ₀) ⊢ (q0, bb, aaZ₀) ⊢ (q1, b, aZ₀) ⊢ (q1, ε, Z₀) ⊢ (qf, ε, Z₀). **Accept.**
- `aab` ends in q1 with aZ₀ on the stack: reject.
- `abb`: after (q1, b, Z₀) there is no move on b: reject.

### 4.3 CFG → PDA (standard algorithm)

The PDA acts out a leftmost derivation on its stack. It has one state q, the stack starts as S, and it accepts by empty stack.

1. **Expand:** for every rule A → α, add δ(q, ε, A) = (q, α).
2. **Match:** for every terminal a, add δ(q, a, a) = (q, ε).

**[2025 Q4(c)]** S → aSb | bSa | ε.

- Expand: δ(q, ε, S) = {(q, aSb), (q, bSa), (q, ε)}
- Match: δ(q, a, a) = (q, ε), δ(q, b, b) = (q, ε)
- (If the question wants Z₀ and a final state: δ(q₀, ε, Z₀) = (q, SZ₀) to start, and δ(q, ε, Z₀) = (qf, Z₀) to accept.)

<img alt="PDA built from the CFG" src="images/at-pda-cfg.svg" style="width:48%">

Trace `abab`: (q, abab, S) ⊢ (q, abab, aSb) ⊢ (q, bab, Sb) ⊢ (q, bab, bSab) ⊢ (q, ab, Sab) ⊢ (q, ab, ab) ⊢ (q, b, b) ⊢ (q, ε, ε). **Accept.**

**Merits:**

- mechanical, and works for every CFG;
- needs only one state;
- the run mirrors a leftmost derivation (this is the basis of top-down parsing).

**Demerits:**

- non-deterministic: there are 3 choices for S at every step, so the machine must guess;
- the ε-moves don't read any input;
- there's no easy deterministic version for this grammar.

---

## 5. Unit 5: Turing Machines and Computability

### 5.1 The Turing machine

**[2025 Q5(a)] Architecture:**

- an infinite **tape** of cells, holding the input with blanks (B) after it;
- a **read/write head** that moves left or right one cell at a time;
- a **finite control** (the states).

<img alt="Turing machine architecture" src="images/at-tm-arch.svg" style="width:60%">

**Formal:** M = (Q, Σ, Γ, δ, q₀, B, F), with δ: Q × Γ → Q × Γ × {L, R}.

δ(q, a) = (p, b, R) means: in state q, reading a → write b, move right, go to state p.

The machine halts when it has no move. It accepts if it halts in a final state.

**Salient features:**

- the tape is unbounded;
- it can read **and write**, in both directions;
- it may **never halt**;
- non-deterministic TMs are no more powerful than deterministic ones;
- **Church–Turing thesis:** anything that can be computed by any method can be computed by a TM.

**TM vs PDA:**

- A PDA's stack shows only its top, and popping destroys information. A TM can revisit any cell.
- So a TM accepts aⁿbⁿcⁿ, which no PDA can: after matching the a's against the b's, the stack is empty and can't check the c's.
- PDAs accept CFLs; TMs accept RE languages, a strictly bigger class.
- A PDA with **two** stacks equals a TM.

### 5.2 TM design: mark and walk back

**Recipe:**

1. Mark one of each symbol per round (a → X, b → Y, c → Z).
2. Walk back to the leftmost unmarked symbol and repeat.
3. When no unmarked a is left, check that nothing unmarked remains anywhere.

**[2025 Q5(b)] {aⁿbⁿcⁿ : n ≥ 1}:**

<img alt="TM for a^n b^n c^n" src="images/at-tm-anbncn.svg" style="width:80%">

| State | a | b | c | X | Y | Z | B |
| --- | --- | --- | --- | --- | --- | --- | --- |
| → q0 | q1,X,R | | | | q4,Y,R | | |
| q1 | q1,a,R | q2,Y,R | | | q1,Y,R | | |
| q2 | | q2,b,R | q3,Z,L | | | q2,Z,R | |
| q3 | q3,a,L | q3,b,L | | q0,X,R | q3,Y,L | q3,Z,L | |
| q4 | | | | | q4,Y,R | q4,Z,R | qf,B,R |

What each state does:

- **q0:** marks an a.
- **q1:** finds a b and marks it.
- **q2:** finds a c and marks it.
- **q3:** walks back to the X.
- **q4:** when no a is left, checks that only Y and Z remain.

Verify:

- `aabbcc` → XaYbZc → XXYYZZ, then q4 reads Y Y Z Z B, reaches qf: **accept**.
- `aabbc`: in round 2, q2 reaches the blank without finding a c, so there's no move: **reject**.
- `abbc`: q4 meets a b, so there's no move: **reject**.

**Binary increment** (the easiest design, if you're asked to "add 1"): go right to the end, then walk left turning 1s into 0s; the first 0, or the blank in front, becomes 1.

<img alt="TM for binary increment" src="images/at-tm-inc.svg" style="width:72%">

`1011 → 1100`, `111 → 1000`.

**Unary addition** 1ᵐ01ⁿ → 1ᵐ⁺ⁿ: change the 0 into a 1, go to the end, erase the last 1.

| State | 1 | 0 | B |
| --- | --- | --- | --- |
| q0 | q0,1,R | q1,1,R | |
| q1 | q1,1,R | | q2,B,L |
| q2 | qf,B,R | | |

### 5.3 Primitive recursive functions (asked almost every year)

**Basic functions:**

- zero: Z(x) = 0
- successor: S(x) = x + 1
- projection: Pᵢ(x₁, …, xₙ) = xᵢ

**Build new ones using:**

- **composition** (plug functions into each other);
- **primitive recursion:** f(x, 0) = g(x), and f(x, y+1) = h(x, y, f(x, y)).

**Examples:**

- add(x, 0) = x, add(x, y+1) = S(add(x, y))
- mult(x, 0) = 0, mult(x, y+1) = add(x, mult(x, y))
- power(x, 0) = 1, power(x, y+1) = mult(x, power(x, y))
- factorial: 0! = 1, (y+1)! = mult(y+1, y!)

**Facts to write:**

- Every primitive recursive function is total and computable.
- Not every computable function is primitive recursive: the **Ackermann function** is a counterexample.
- Adding the **μ (minimisation) operator** gives the partial recursive functions, which are exactly what a TM can compute.

### 5.4 Recursive, RE, non-RE

<img alt="Recursive, RE and all languages" src="images/at-classes.svg" style="width:75%">

**[2025 Q5(c)]**

| | Recursive (decidable) | Recursively enumerable | Not RE |
| --- | --- | --- | --- |
| TM behaviour | a TM that **always halts**, with yes or no | a TM halts and says yes on members, but may **loop forever** on non-members | no TM even recognises it |
| Example | aⁿbⁿcⁿ, every CFL | HALT, A_TM | the complement of HALT |
| Complement | recursive | RE only if L is also recursive | its complement may be RE |

**Key relations:**

- Recursive ⊂ RE ⊂ all languages.
- **L is recursive ⇔ L and its complement are both RE** (run both TMs side by side; one of them must halt).
- So the complement of HALT is not RE: if it were, HALT would be recursive.

### 5.5 Halting problem, reductions, Rice, P and NP

**Halting problem:** "does TM M halt on input w?" is **undecidable**.

<img alt="Halting problem diagonalisation" src="images/at-halting.svg" style="width:70%">

**Proof:**

1. Suppose a TM H decides it: H(M, w) answers yes or no and always halts.
2. Build D: on input &lt;M&gt;, run H(M, &lt;M&gt;). If H says "halts", D loops forever; if H says "loops", D halts.
3. Run D on its own description &lt;D&gt;. D halts ⇔ H says D loops ⇔ D loops. This is a contradiction, so H can't exist.

**Reduction:** to show a new problem B is undecidable, convert a known undecidable problem A (like HALT) into B. If B were decidable, A would be too.

<img alt="Reduction picture" src="images/at-reduction.svg" style="width:85%">

**Rice's theorem:** every **non-trivial** property of the **language** a TM accepts is undecidable. Non-trivial means some TMs' languages have the property and some don't. Examples:

- "Is L(M) empty?"
- "Is L(M) regular?"
- "Does M accept 101?"

It does **not** apply to properties of the machine itself, like "does M have 5 states?" (that one is decidable).

**Decidable vs undecidable, a quick list:**

- **Decidable:** membership for DFAs and CFGs; emptiness for DFAs and CFGs; equivalence of DFAs.
- **Undecidable:** halting; equivalence of CFGs; whether a CFG is ambiguous; Post's Correspondence Problem (PCP).

**P, NP, NP-complete:**

<img alt="P, NP, NP-hard, NP-complete" src="images/at-p-np.svg" style="width:68%">

- **P:** solvable in polynomial time by a deterministic TM, e.g. sorting or shortest path.
- **NP:** a proposed answer (a "certificate") can be **checked** in polynomial time, or equivalently the problem can be solved in polynomial time by a non-deterministic TM. P ⊆ NP. Whether P = NP is an open question.
- **NP-hard:** every NP problem reduces to it in polynomial time.
- **NP-complete:** in NP **and** NP-hard. Examples: SAT (proved NP-complete by Cook's theorem), 3-SAT, vertex cover, Hamiltonian cycle, clique.
- **To prove a problem X is NP-complete:**
  1. Show X ∈ NP by giving a certificate that can be checked quickly.
  2. Reduce a known NP-complete problem to X in polynomial time.

---

## 6. Last-minute recipe card

- **DFA:** one state per thing to remember; every state needs every arrow.
- **NFA → DFA:** each DFA state is a set; start {q₀}; next = union; final if the set contains an NFA final state.
- **Minimise:** split final from non-final; keep splitting groups whose members go to different groups.
- **Arden:** one equation per state (+ ε on the start state); R = Q + RP ⇒ R = QP\*.
- **Pumping lemma:**
  - pick w = aᵖbᵖ-style;
  - y lies in the first p symbols;
  - pump to break it.
  - It never proves a language is regular.
- **CFG:** build the matching parts together; a union is S → S₁ | S₂.
- **Simplify:** ε-rules, then unit rules, then useless symbols. **CNF:** Cₐ → a, then break long rules into pairs.
- **PDA:** push on the first half, pop on the matching half; accept by qf or by empty stack. Say which one.
- **CFG → PDA:** δ(q, ε, A) = (q, α) to expand; δ(q, a, a) = (q, ε) to match.
- **TM:** mark one of each per round (X, Y, Z), walk back, then check only marks are left.
- **Undecidable:** reduce HALT to it, or quote Rice's theorem for properties of L(M).
- **NP-complete:** in NP + a polynomial reduction from a known NP-complete problem.
