# Automata Theory: Zero to Exam-Ready in One Day

*You've never opened this subject before. This document assumes that. By the end of today you should be able to sit the endsem and score full marks.*

**How this is different from the 5 unit docs:** the `Unit 1-5` RUN docs in this folder are full exam answers, but they assume you already know what a DFA is. This doc teaches the *ideas* from zero, in the order you should learn them, with general **recipes** so that a *new* question of the same type doesn't throw you. After every idea there are **practice questions** (mostly from past JMI papers), with answers right below them. Cover the answer, try it, then check.

**What the exam is based on:** the printed JMI syllabus (CSC-501) has 5 units ending at "Turing machines, computability, halting problem". The course the endsem follows is NPTEL's **"Theory of Computation"** (Prof. Raghunath Tewari, IIT Kanpur), which spends its last two weeks on things the printed syllabus doesn't name: decidability, the reduction technique, Rice's theorem and an introduction to NP-completeness. All of it is here, in §6.

**Everything is checked:** every DFA, regular expression, grammar, PDA and Turing machine in this doc, including the practice answers, was run through a simulator (`tools/automata.py`) against its definition on all short strings.

---

## 0. How today goes

| Time | Block | What you're doing |
| --- | --- | --- |
| Hour 0 (30 min) | §1 The big picture | Why the subject exists, and the one diagram that organises everything |
| Hours 1 and 2 | §2 Unit 1: Finite Automata | DFA, NFA, subset construction, minimisation, Mealy/Moore |
| Hours 3 and 4 | §3 Unit 2: Regex, Arden, Pumping Lemma | Build REs, Arden's theorem, prove non-regularity |
| Hours 5 and 6 | §4 Unit 3: Context-Free Grammars | Design CFGs, parse trees, ambiguity, simplification, CNF |
| Break | **Meal, 15 min walk** | Take it. Short-term memory needs the break |
| Hours 7 and 8 | §5 Unit 4: Pushdown Automata | Design PDAs, CFG to PDA |
| Hours 9 and 10 | §6 Unit 5: Turing Machines and Computability | TM design, primitive recursion, decidability, reductions, Rice, P/NP |
| Hour 11 | §7 The 2025 paper, cold | Do it under time, then check against the solved doc |
| Hour 12 | §8 Cheat sheet, redo weak spots | Rebuild the construction that felt shakiest, from memory |
| Night | Sleep | Constructions go wrong when you're tired |
| Morning | §8 again, 20 minutes | Read the cheat sheet once before you walk in |

**If you only have half a day:** do §1, §2, §4, §5 (PDA design and CFG to PDA), §6 (TM design, primitive recursion, the decidability box, Rice, P/NP) and §8. Read only the *statements* of the pumping lemma and the CNF steps.

**How the paper looks:** 5 questions, one per unit, each with 3 parts, attempt **any 2 parts** of each. So you never need every topic, but you need at least 2 solid topics per unit.

---

## 1. The big picture: why any of this exists

**The question the whole subject answers:** *given a machine with a certain kind of memory, which sets of strings can it recognise?* The richer the memory, the richer the sets. Everything else is working out exactly how much richer, and what the machines look like.

| Machine | Memory | Language class | Can do | Can't do |
| --- | --- | --- | --- | --- |
| **Finite automaton (FA)** | A fixed number of states, nothing else | **Regular** | "ends in 1", "even number of 0s" | Count without a limit: aⁿbⁿ (it can't remember *how many* a's) |
| **Pushdown automaton (PDA)** | FA plus a **stack** (unbounded, last in first out) | **Context-free** | Match **one** count or nesting: aⁿbⁿ, brackets | Two independent counts: aⁿbⁿcⁿ (matching a's with b's uses up the stack) |
| **Linear bounded automaton (LBA)** | A read/write tape as long as the input | **Context-sensitive** | aⁿbⁿcⁿ and more | (Rarely examined on its own) |
| **Turing machine (TM)** | An **infinite** read/write tape, head moves both ways | **Recursively enumerable** | Anything any algorithm can do | Some questions have *no* algorithm at all (§6) |

This is the **Chomsky hierarchy**: Regular ⊂ Context-free ⊂ Context-sensitive ⊂ Recursively enumerable, each strictly inside the next.

<img alt="Chomsky hierarchy" src="images/at-chomsky.svg" style="width:88%">

**Why this matters for marks:** almost every "compare X and Y" question (FA vs PDA, PDA vs TM, Chomsky types) is asking you to explain **one row** of that table: what memory was added and what new language it buys. Learn the table and those questions answer themselves.

**The other half: grammars.** A *machine* recognises a language (says yes/no). A *grammar* generates it (produces its strings by rewriting). They describe the same four classes:

| Chomsky type | Grammar rule shape | Matching machine |
| --- | --- | --- |
| Type 3 (regular) | A → aB or A → a | FA |
| Type 2 (context-free) | A → (anything) | PDA |
| Type 1 (context-sensitive) | left side no longer than right side | LBA |
| Type 0 (unrestricted) | no restriction | TM |

> **Practice 1.1** (2024 Q3(c) style) Describe the relation between language, grammar and automaton with an example.

**Answer.** A **language** is a set of strings. A **grammar** generates exactly the strings of a language; an **automaton** accepts exactly them. For each Chomsky type, the grammars of that type and the matching machines describe the same languages. Example: L = {aⁿbⁿ : n ≥ 1} is generated by the CFG S → aSb | ab and accepted by a PDA that pushes for a and pops for b. It is not regular, so no type-3 grammar or FA exists for it.

---

## 2. Unit 1: Finite Automata

### 2.1 The vocabulary

An **alphabet** Σ is a finite set of symbols, e.g. Σ = {0, 1}. A **string** is a finite sequence of them, like `0110`; **ε** is the empty string (length 0). **Σ\*** is every string over Σ, including ε (an infinite set). A **language** is any subset of Σ\*, i.e. any yes/no rule on strings, like "strings ending in 1". The whole subject is about which rules which machines can enforce.

### 2.2 The DFA

Think of a **turnstile**: always in exactly one state (locked or unlocked); a coin or a push moves it to exactly one next state; it remembers nothing else. A **DFA (deterministic finite automaton)** is that idea in general: finitely many states, read the input one symbol at a time, move to **exactly one** next state each time.

**Formally**, a DFA is a 5-tuple **M = (Q, Σ, δ, q₀, F)**:

- Q: finite set of states.
- Σ: the input alphabet.
- δ: Q × Σ → Q, the **transition function** (one next state for every state and symbol).
- q₀ ∈ Q: the start state.
- F ⊆ Q: the final (accepting) states.

**Running it:** start at q₀, follow δ symbol by symbol. If you end in a state of F, **accept**; otherwise reject. The **language** of M is the set of strings it accepts.

**Two ways to write δ:**

- **State diagram:** circles for states, arrows for transitions, a double circle for final states, an arrow from nowhere into the start state. Best for designing and seeing the pattern.
- **State table:** one row per state, one column per symbol, each cell = next state (→ marks the start, \* marks finals). Best for computing and for algorithms (subset construction, minimisation).

Example: strings over {0, 1} that **end in 1**.

<img alt="DFA for strings ending in 1" src="images/at-dfa-ends1.svg" style="width:52%">

| State | 0 | 1 |
| --- | --- | --- |
| → q0 | q0 | q1 |
| \* q1 | q0 | q1 |

Trace `011`: q0 →(0) q0 →(1) q1 →(1) q1, ends in q1: **accept**. Trace `010`: q0 → q0 → q1 → q0: **reject**. That's all a DFA does: follow the arrows, check the last state.

**How to design a DFA (the general method):** ask *"what is the least I must remember about the string so far to decide?"* Each possible answer becomes a state. For "ends in 1" you only need "was the last symbol a 1?": two answers, two states.

**Recipe: "contains the substring 01"** (works for any fixed substring):

<img alt="DFA for strings containing 01" src="images/at-dfa-contains01.svg" style="width:70%">

| State | Meaning | 0 | 1 |
| --- | --- | --- | --- |
| → q0 | nothing useful yet | q1 | q0 |
| q1 | just saw a 0, waiting for a 1 | q1 | q2 |
| \* q2 | already saw 01 | q2 | q2 |

q2 is an accepting **trap**: once the pattern has appeared, nothing can undo it.

> **Practice 2.1** Design a DFA over {0, 1} for strings with an **even number of 0s** (2022 Q2(a) asks the RE for the same language).

**Answer.** Remember only the parity of the 0s seen so far. Two states, E (even, start and final) and O (odd).

| State | 0 | 1 |
| --- | --- | --- |
| → \* E | O | E |
| O | E | O |

Check: `1001` has two 0s: E →1 E →0 O →0 E →1 E, accept. `10` has one 0: ends in O, reject.

> **Practice 2.2** DFA over {0, 1} where the **number of 1s is a multiple of 3** (2022).

**Answer.** Remember the count of 1s mod 3: states r0 (start, final), r1, r2. A 1 moves r0 → r1 → r2 → r0; a 0 keeps the state.

| State | 0 | 1 |
| --- | --- | --- |
| → \* r0 | r0 | r1 |
| r1 | r1 | r2 |
| r2 | r2 | r0 |

Check: `10101` has three 1s: r0 → r1 → r1 → r2 → r2 → r0, accept.

> **Practice 2.3** DFA over {a, b} for strings that **start with a and end with b**.

**Answer.** Four states: s (start), A (started with a, last symbol a), F (started with a, last symbol b, final), D (started with b: dead).

| State | a | b |
| --- | --- | --- |
| → s | A | D |
| A | A | F |
| \* F | A | F |
| D | D | D |

Check: `aab` → s, A, A, F: accept. `aba` → ends in A: reject. `bab` → D forever: reject.

### 2.3 The NFA

A DFA must have *exactly one* next state for each (state, symbol). An **NFA (non-deterministic finite automaton)** may have **several** next states, or **none**: δ: Q × Σ → 2^Q (a *set* of states). Picture **cloning yourself at every fork** and accepting if **any** clone ends in a final state. (An ε-NFA can also move without reading input.)

**The key fact: NFAs are not more powerful than DFAs.** Every NFA has an equivalent DFA, because a DFA can track **the set of states the NFA might be in**. That is the **subset construction**:

1. DFA start state = **{NFA start state}**.
2. For a DFA state S (a set) and a symbol a: next state = **union** of δ(q, a) over all q in S.
3. Repeat until no new sets appear (∅, if it appears, is a dead state).
4. A DFA state is **final** if its set **contains** an NFA final state.

**Worked (2025 Q1(b)):** NFA with δ(q0, 0) = {q0, q1}, δ(q0, 1) = {q0}, δ(q1, 1) = {q2}, δ(q2, 0) = {q1, q2}; q2 final.

<img alt="NFA from the 2025 paper" src="images/at-nfa-2025.svg" style="width:65%">

| DFA state | on 0 | on 1 |
| --- | --- | --- |
| → A = [q0] | {q0,q1} = B | {q0} = A |
| B = [q0, q1] | {q0,q1} ∪ ∅ = B | {q0} ∪ {q2} = C |
| \* C = [q0, q2] | {q0,q1} ∪ {q1,q2} = D | {q0} ∪ ∅ = A |
| \* D = [q0, q1, q2] | D | {q0} ∪ {q2} = C |

<img alt="Equivalent DFA" src="images/at-dfa-2025.svg" style="width:85%">

C and D are final because they contain q2. Check `01`: A → B → C, accept (NFA path q0 → q1 → q2).

> **Practice 2.4** Convert to a DFA: NFA over {0, 1} with δ(q0, 0) = {q0, q1}, δ(q0, 1) = {q0}, δ(q1, 1) = {q2}, final q2. (What does it accept?)

**Answer.**

| DFA state | 0 | 1 |
| --- | --- | --- |
| → [q0] | [q0, q1] | [q0] |
| [q0, q1] | [q0, q1] | [q0, q2] |
| \* [q0, q2] | [q0, q1] | [q0] |

Three states. It accepts strings **ending in 01**: the NFA guesses that the current 0 is the second-last symbol.

### 2.4 Minimisation

Two states are **equivalent** if for every input string from there on, both accept or both reject. Merging equivalent states gives the **minimum DFA** (unique up to renaming).

**Partition refinement (the algorithm to memorise):**

1. Remove states unreachable from the start.
2. **Round 0:** two groups: final and non-final.
3. **Next round:** inside a group, two states stay together only if, for **every** symbol, they go into the **same group** of the previous round. Otherwise split them.
4. Repeat until a round changes nothing. Each group becomes one state.

(JMI papers call this the "matrix method" when done with a table of pairs: mark pairs (final, non-final), then repeatedly mark a pair if some symbol sends it to a marked pair; unmarked pairs are equivalent. Same result.)

**Worked (2025 Q1(c)):** A (0→B, 1→C), B (0→A, 1→D), C (0→E, 1→F, final), D (0→E, 1→F), E (0→E, 1→F, final), F (0→F, 1→F), start A.

- P₀ = {C, E}, {A, B, D, F}.
- Round 1: C and E both go (0 → final group, 1 → non-final): stay. A goes (non-final, final), B (non-final, non-final), D (final, non-final), F (non-final, non-final). P₁ = {C, E}, {A}, {D}, {B, F}.
- Round 2: B goes 0 → A, F goes 0 → F, different groups: split. P₂ = {C, E}, {A}, {B}, {D}, {F}.
- Round 3: C and E still agree. Stop.

<img alt="Minimised DFA" src="images/at-min-dfa-2025.svg" style="width:75%">

Only C ≡ E: the minimum DFA has 5 states. **Verify** (the exam asks for this): `10` gives A → C → E (accept) in the original and A → CE → CE (accept) in the minimised one; `11` rejects in both.

> **Practice 2.5** Minimise: A (0→B, 1→C), B (0→B, 1→D), C (0→B, 1→C), D (0→B, 1→C), start A, final D.

**Answer.** P₀ = {D}, {A, B, C}. Round 1: A goes (B, C) = (non-final, non-final), B goes (B, D) = (non-final, **final**), C goes (B, C) = (non-final, non-final). So P₁ = {D}, {B}, {A, C}. Round 2: A and C both go 0 → B, 1 → C (group {A, C}): stay. **A ≡ C; 3 states: {A, C}, B, D.** It's the "ends in 01" machine again.

### 2.5 Mealy and Moore machines

These produce **output** the whole way through instead of a yes/no at the end (vending machines, traffic lights).

| | Moore | Mealy |
| --- | --- | --- |
| Output depends on | **state only** | **state and current input** |
| Output written | inside each state (q/0) | on each transition (a/0) |
| Outputs for input of length n | n + 1 (includes the start state) | n |
| Reacts | one step later | immediately |
| Tuple | (Q, Σ, Δ, δ, λ, q₀), λ: Q → Δ | (Q, Σ, Δ, δ, λ, q₀), λ: Q × Σ → Δ |

Example: Moore machine giving (number of 1s read) mod 3. Input `1011` visits q0, q1, q1, q2, q0 and outputs 0 1 1 2 0.

<img alt="Moore machine counting 1s mod 3" src="images/at-moore-mod3.svg" style="width:48%">

**Conversions.** Moore → Mealy: for each transition into state q, output λ(q) on that transition (same number of states). Mealy → Moore: a state entered with different outputs is split into copies, one per output (may need more states).

> **Practice 2.6** (Sample paper 2022) Construct Mealy and Moore machines that output 1 whenever the last three inputs were 111.

**Answer.** Remember how many 1s in a row (0, 1, or 2 or more).

**Mealy** (states s0, s1, s2; label input/output):

| State | on 0 | on 1 |
| --- | --- | --- |
| → s0 | s0, 0 | s1, 0 |
| s1 | s0, 0 | s2, 0 |
| s2 | s0, 0 | s2, **1** |

**Moore** (needs a 4th state, because "third 1 just read" must output 1 from the state itself): t0/0, t1/0, t2/0, t3/1, with 1: t0 → t1 → t2 → t3 → t3, and 0: every state → t0.

Check on `0111101`: Mealy outputs `0001100`; Moore outputs `0 0001100` (one extra leading output from the start state).

---

## 3. Unit 2: Regular Expressions, Arden's Theorem, Pumping Lemma

### 3.1 Regular expressions

A **regular expression (RE)** is a formula for the same languages DFAs accept. Built from symbols, ∅ and ε with:

- **Union (+):** `a + b` = {a, b}.
- **Concatenation:** `ab` = {ab}.
- **Kleene star (\*):** zero or more repetitions. `a*` = {ε, a, aa, …}.

Precedence: \* first, then concatenation, then +.

| RE | Language |
| --- | --- |
| (a + b)\* | all strings over {a, b} |
| (a + b)\*abb | strings ending in abb |
| a⁺ = aa\* | one or more a's |
| 0\*1\* | some 0s then some 1s |

**Identities** (simplification is pure algebra once you know these):

| Identity | Meaning |
| --- | --- |
| ∅ + R = R, ∅R = ∅, εR = R | ∅ adds nothing to a union and kills a concatenation; ε is neutral |
| R + R = R | a repeated alternative adds nothing |
| RR\* = R\*R = R⁺ | R then zero-or-more R = one-or-more R |
| ε + RR\* = R\* | none, or one-or-more = zero-or-more |
| R\*R\* = R\* = (R\*)\* | starring twice changes nothing |
| (P + Q)\* = (P\*Q\*)\* = (P\* + Q\*)\* | any mix of P's and Q's |
| PR + QR = (P + Q)R | factor out a common suffix (or prefix) |

**Worked (2025 Q2(a)):** `(a+b)*a(a+b)* + (a+b)*b(a+b)*`. Let R = (a + b): R\*aR\* + R\*bR\* = R\*(a + b)R\* = R\*RR\* = R⁺R\* = RR\* = **(a + b)⁺**. *Meaning check* (always do it): "has an a" or "has a b" = "has at least one symbol" = every non-empty string. ✓

> **Practice 3.1** (2022, 2024) Write REs over {0, 1} for: (a) an even number of 0s; (b) number of 1s a multiple of 3; (c) number of 0s a multiple of 3; (d) strings not containing `10`.

**Answer.**

- (a) **1\*(01\*01\*)\***: any 1s, then pairs of 0s with 1s anywhere between.
- (b) **0\*(10\*10\*10\*)\***: groups of exactly three 1s, 0s anywhere.
- (c) **1\*(01\*01\*01\*)\***: same idea with the roles swapped.
- (d) **0\*1\***: once a 1 appears, a 0 can never follow it.

> **Practice 3.2** Simplify ε + 1\*(011)\*(1\*(011)\*)\*.

**Answer.** Let P = 1\*(011)\*. The expression is ε + PP\* = P\* (identity ε + RR\* = R\*). And P\* = (1\*(011)\*)\* = **(1 + 011)\*** (identity (P\*Q\*)\* = (P + Q)\*).

### 3.2 Arden's theorem: DFA to RE

**Arden's theorem:** if P and Q are REs and P does not contain ε, then **R = Q + RP** has the unique solution **R = QP\***.

*Why:* "R is Q, or R followed by P" unrolls to Q, QP, QPP, … = QP\*.

**Proof sketch (2022 and 2024 ask "state and prove"):** *QP\* is a solution:* Q + (QP\*)P = Q(ε + P\*P) = QP\*. *It is the only one:* substitute R = Q + RP into itself k times: R = Q(ε + P + … + Pᵏ) + RPᵏ⁺¹. Take any string w ∈ R of length k. Every string in RPᵏ⁺¹ has length at least k + 1 (P has no ε, so each P adds a symbol), so w is not there; hence w ∈ Q(ε + … + Pᵏ) ⊆ QP\*. So R ⊆ QP\*, and with the first part, R = QP\*.

**Usefulness:** it turns a finite automaton into a regular expression mechanically, which proves every FA language is regular.

**Method (DFA to RE):**

1. One equation per state: state = sum over incoming arrows of (source state · symbol). Add **+ ε** to the start state's equation.
2. Solve by substitution, applying Arden whenever you get "X = something + X·P".
3. The RE is the sum of the expressions for the final states.

**Worked:** the "ends in 1" DFA from §2.2: q1 = q0·1 + q1·1, so (Arden) q1 = q0 1 1\*. Then q0 = ε + q0·0 + q1·0 = ε + q0(0 + 11\*0), so q0 = (0 + 11\*0)\*. Answer: **(0 + 11\*0)\*11\***, which is the same language as (0 + 1)\*1.

> **Practice 3.3** DFA over {a, b}: q0 (start) goes to q1 on a, q1 goes back to q0 on b, q1 is final, every other move goes to a dead state. Find the RE with Arden's theorem.

**Answer.** Equations (the dead state never reaches a final state, so it is dropped): q0 = ε + q1 b and q1 = q0 a. Substitute: q0 = ε + q0 ab, so by Arden (Q = ε, P = ab) **q0 = (ab)\***. Then **q1 = (ab)\*a**, and that is the answer. Check: `aba` ✓, `ab` ✗ (ends in q0).

### 3.3 Closure and decision properties

Regular languages are **closed** under union, concatenation, star, **complement** (swap final and non-final in a DFA), **intersection** (product automaton), difference and reversal. Closed = applying the operation to regular languages gives a regular language.

Decidable questions about them: is w in L, is L empty, is L finite, are two regular languages equal (minimise both, compare).

> **Practice 3.4** (Sample paper 2022) True or false, with reasons: (a) every subset of a regular set is regular; (b) every finite subset of a non-regular set is regular.

**Answer.** (a) **False.** {aⁿbⁿ} is a subset of the regular set (a + b)\* but is not regular. (b) **True.** Every finite language is regular (it's a union of finitely many strings, each a regular expression), no matter where it came from.

### 3.4 The pumping lemma

**Intuition first.** A DFA has finitely many states, say p. Feed it a string with at least p symbols: in the first p steps it visits p + 1 states, so by **pigeonhole** some state repeats. Between the two visits it read a non-empty chunk **y** that forms a **loop**. You can go round the loop any number of times, or skip it, and still end in the same place.

<img alt="Pumping lemma picture" src="images/at-pumping.svg" style="width:72%">

**Statement:** if L is regular, there is a **p ≥ 1** such that every w ∈ L with **|w| ≥ p** can be split **w = xyz** with:

1. **|y| ≥ 1**,
2. **|xy| ≤ p** (the loop is inside the first p symbols),
3. **xyⁱz ∈ L for every i ≥ 0**.

**Proof template for "L is not regular":**

1. Assume L is regular, with pumping length p.
2. Choose a specific w ∈ L with |w| ≥ p, picked so every split breaks.
3. Use |xy| ≤ p to say where y must be (usually "inside the first block").
4. Find an i (often 2 or 0) with xyⁱz ∉ L.
5. Contradiction, so L is not regular.

**Worked:** L = {aⁿbⁿ}. Take w = aᵖbᵖ. Since |xy| ≤ p, y = aᵏ with k ≥ 1. Then xy²z = aᵖ⁺ᵏbᵖ has more a's than b's: not in L. Contradiction.

**Limits (2025 asked "effectiveness and limitations"):** it is only a **necessary** condition. Every regular language passes it, but some non-regular ones pass too, so it can **never prove a language regular**, and success depends on choosing the right w.

**The trap (2025 Q2(c)):** L = {w over {a, b} : #ab = #ba} *looks* like counting, but switches a→b and b→a alternate, so the counts are equal exactly when the string **starts and ends with the same letter**. That is regular (a 5-state DFA remembers the first and last letters). The right answer is "it satisfies the lemma, and here's the DFA", not a fake non-regularity proof. Always check the structure first.

> **Practice 3.5** (2024 Q2(c)) Show L = {aⁿbᵐ : n > m} is not regular.

**Answer.** Assume regular with length p. Take w = **aᵖ⁺¹bᵖ** ∈ L (p + 1 > p). Since |xy| ≤ p, y = aᵏ, k ≥ 1. **Pump down** (i = 0): xz = aᵖ⁺¹⁻ᵏbᵖ, and p + 1 − k ≤ p, so the number of a's is no longer greater than the number of b's: xz ∉ L. Contradiction, so L is not regular. (Pumping *up* would not work here: more a's keeps n > m. That's why the choice of i matters.)

> **Practice 3.6** (Sample paper 2022) Regular or not? (a) {1ⁿ : n even}; (b) {0ⁿ1ᵐ : n, m ≥ 0}; (c) {0ⁿ1ⁿ : n ≥ 0}.

**Answer.** (a) **Regular:** (11)\*. (b) **Regular:** 0\*1\* (no matching needed). (c) **Not regular:** same proof as aⁿbⁿ with w = 0ᵖ1ᵖ.

---

## 4. Unit 3: Context-Free Grammars

### 4.1 What a grammar is

A **grammar** generates strings instead of checking them: **G = (V, T, P, S)** with V the variables (non-terminals), T the terminals (alphabet symbols), P the productions α → β, and S the start variable. Start from S, keep applying rules until only terminals remain; **L(G)** is every terminal string you can reach.

A **context-free grammar (CFG)** allows only rules **A → γ**: one variable on the left, anything (including ε) on the right. Its machine is the PDA (§5).

### 4.2 Designing a CFG

**Golden rule: whatever must match, generate it together, from the outside in.**

| Language | Grammar | Idea |
| --- | --- | --- |
| aⁿbⁿ (n ≥ 1) | S → aSb \| ab | one a on the left and one b on the right per step |
| aⁿb²ⁿ | S → aSbb \| abb | two b's per a |
| palindromes over {a, b} | S → aSa \| bSb \| a \| b \| ε | grow outward from the middle |
| equal numbers of a's and b's, any order | S → aSb \| bSa \| SS \| ε | each step keeps the counts equal; SS glues balanced pieces (`aabbab` = `aabb`·`ab`) |
| union L₁ ∪ L₂ | S → S₁ \| S₂ | one grammar per part, joined at S |

**Worked (2025 Q3(a)):** L = {aⁿbᵐ : n = m or n = 2m, n, m ≥ 1} is a union, so:

```
S → A | B
A → aAb | ab        (n = m)
B → aaBb | aab      (n = 2m)
```

Check: `ab` (S ⇒ A ⇒ ab), `aab` (S ⇒ B ⇒ aab), `aabb` (S ⇒ A ⇒ aAb ⇒ aabb). `aaab` (n = 3, m = 1) has no derivation.

> **Practice 4.1** (2024 Q3(a)) CFG for L = {aⁿbᵐ : m ≥ n ≥ 0}.

**Answer.** Match each a with a b, then allow extra b's in the middle:

```
S → aSb | B
B → bB | ε
```

Check: `abb` (S ⇒ aSb ⇒ aBb ⇒ abBb ⇒ abb), `bb` (S ⇒ B ⇒ bB ⇒ bbB ⇒ bb), `ε`. `aab` can't be made: every a comes with its own b.

> **Practice 4.2** (Sample paper 2022) CFG for strings over {0, 1} that contain `101`. Also find the language of S → AbB, A → aA | a, B → bB | b.

**Answer.** S → A101A, A → 0A | 1A | ε (A is "any string"). For the second grammar: A gives a⁺, then a b, then B gives b⁺, so **L = a⁺bb⁺ = {aⁿbᵐ : n ≥ 1, m ≥ 2}**.

### 4.3 Derivations, parse trees, ambiguity

- **Leftmost derivation (LMD):** always rewrite the leftmost variable.
- **Rightmost derivation (RMD):** always rewrite the rightmost variable.
- **Parse tree:** root S, each node's children = the right side used, leaves read left to right = the string.

**Worked (2025 Q3(b)):** S → NP VP, NP → Det N, VP → V NP, Det → the, N → man | telescope, V → saw. "the man saw the telescope":

- LMD: S ⇒ NP VP ⇒ Det N VP ⇒ the N VP ⇒ the man VP ⇒ the man V NP ⇒ the man saw NP ⇒ the man saw Det N ⇒ the man saw the N ⇒ the man saw the telescope.
- RMD: S ⇒ NP VP ⇒ NP V NP ⇒ NP V Det N ⇒ NP V Det telescope ⇒ NP V the telescope ⇒ NP saw the telescope ⇒ Det N saw the telescope ⇒ Det man saw the telescope ⇒ the man saw the telescope.

<img alt="Parse tree" src="images/at-parse-tree.svg" style="width:75%">

The LMD and RMD build the **same tree** in different orders, so this is **not** ambiguity. Every variable here has only one rule that fits the next word: the grammar is unambiguous.

**Ambiguous** = **some string has two different parse trees** (equivalently two different LMDs). Classic: E → E + E | E \* E | id, with `id + id * id`:

<img alt="Two parse trees for id + id * id" src="images/at-ambiguity.svg" style="width:80%">

Two trees mean two meanings (here two different values), which is why compilers avoid ambiguous grammars. Some languages are **inherently ambiguous** (every grammar for them is ambiguous), e.g. {aⁱbʲcᵏ : i = j or j = k}.

> **Practice 4.3** Show S → aS | Sa | a is ambiguous.

**Answer.** The string `aa` has two leftmost derivations: S ⇒ aS ⇒ aa and S ⇒ Sa ⇒ aa. The root's children are (a, S) in one tree and (S, a) in the other, so there are two parse trees: **ambiguous**.

### 4.4 Simplifying a CFG

In this order (each step can create work for the next):

1. **Remove ε-productions:** find nullable variables (can derive ε). For each rule containing them, add copies with them deleted. (Keep S → ε only if ε ∈ L.)
2. **Remove unit productions (A → B):** give A all of B's non-unit right sides, then delete the unit rules.
3. **Remove useless symbols:** first variables that can never produce a terminal string (non-generating), then anything unreachable from S.

> **Practice 4.4** (2022 Q3(c) and sample paper style) Simplify S → aA | B, A → aA | ε, B → b | C, C → Cc, D → d.

**Answer.**

- **ε step:** A is nullable. S → aA | a | B, A → aA | a.
- **Unit step:** S → B and B → C are units. S gets B's non-unit rules (b) and C's (Cc): S → aA | a | b | Cc; B → b | Cc.
- **Useless step:** C → Cc never ends, so C is **non-generating**: delete every rule using C. Now B and D are **unreachable** from S: delete them.
- **Result: S → aA | a | b, A → aA | a** (language: a⁺ ∪ {b}).

### 4.5 Chomsky Normal Form

**CNF:** every rule is **A → BC** or **A → a** (plus S → ε if ε ∈ L). Parse trees become binary, which the CYK algorithm needs.

1. Simplify first (§4.4).
2. For each terminal inside a body of length ≥ 2, add Cₐ → a and use Cₐ instead.
3. Break A → B₁B₂…Bₖ (k ≥ 3) into A → B₁X₁, X₁ → B₂X₂, …, Xₖ₋₂ → Bₖ₋₁Bₖ.

**Worked:** S → aSb | ab → S → ASB | AB, A → a, B → b → **S → AX | AB, X → SB, A → a, B → b**. Check aabb: S ⇒ AX ⇒ aX ⇒ aSB ⇒ aABB ⇒ aaBB ⇒ aabB ⇒ aabb.

> **Practice 4.5** Convert S → aSa | bSb | a | b to CNF.

**Answer.** Add Cₐ → a, C_b → b. Then S → CₐSCₐ becomes S → CₐX₁, X₁ → SCₐ; similarly S → C_bX₂, X₂ → SC_b. **CNF: S → CₐX₁ | C_bX₂ | a | b, X₁ → SCₐ, X₂ → SC_b, Cₐ → a, C_b → b.** (Both grammars generate the same 30 strings up to length 7: the odd palindromes.)

---

## 5. Unit 4: Pushdown Automata

### 5.1 What a PDA adds

A **PDA is a finite automaton plus a stack**: unbounded, but you can only **push** onto or **pop** from the **top**, like a spring-loaded plate dispenser.

<img alt="FA vs PDA block diagram" src="images/at-fa-vs-pda.svg" style="width:92%">

**Formally** M = (Q, Σ, Γ, δ, q₀, Z₀, F): a DFA's parts plus **Γ** (stack alphabet) and **Z₀** (the initial stack symbol). δ(q, a, X) = (p, γ): in state q, reading a (or ε, reading nothing) with **X on top**, go to p and **replace X by γ** (γ = ε pops; γ = YX pushes Y). An **instantaneous description** is (state, input left, stack), e.g. (q0, aabb, Z₀), and one move is written ⊢.

**Two ways to accept** (equal in power): **by final state** (input used up, in a state of F) or **by empty stack** (input used up, stack empty).

**NPDA vs DPDA:** unlike finite automata, **non-deterministic PDAs are stronger** than deterministic ones (wwᴿ below needs guessing).

| | Finite automaton | Pushdown automaton |
| --- | --- | --- |
| Memory | current state only (finite) | state + unbounded LIFO stack |
| Tuple | 5-tuple | 7-tuple (adds Γ, Z₀) |
| Move depends on | state, input | state, input or ε, stack top |
| Languages | regular | context-free (strictly more) |
| Determinism | DFA = NFA | DPDA weaker than NPDA |

**Why the stack helps:** for aⁿbⁿ, push one marker per a, pop one per b, accept when the stack is back to Z₀ exactly as the input ends. LIFO order is exactly the shape of nesting: the last thing opened is the first closed.

### 5.2 Design recipes

| Language | Stack idea |
| --- | --- |
| aⁿbⁿ | push per a, pop per b, accept at Z₀ |
| aⁿb²ⁿ | push **two** per a |
| balanced brackets | push on `(`, pop on `)` |
| wcwᴿ (c marks the middle) | push before c, after c pop and match (deterministic) |
| wwᴿ (no marker) | push, **guess** the middle with an ε-move, then pop and match |
| equal a's and b's, any order | push whichever symbol is in excess, pop when the other arrives |

**Worked: equal numbers of a's and b's** (2022 Q4(a)). One working state q, stack symbols A, B, Z₀:

<img alt="PDA for equal a's and b's" src="images/at-pda-equal.svg" style="width:66%">

```latex
\begin{aligned}
&\delta(q, a, Z_0) = (q, AZ_0), \quad \delta(q, b, Z_0) = (q, BZ_0) &&\text{first excess symbol} \\
&\delta(q, a, A) = (q, AA), \quad \delta(q, b, B) = (q, BB) &&\text{more of the same} \\
&\delta(q, a, B) = (q, \varepsilon), \quad \delta(q, b, A) = (q, \varepsilon) &&\text{cancel one} \\
&\delta(q, \varepsilon, Z_0) = (q_f, Z_0) &&\text{nothing in excess: accept}
\end{aligned}
```

Trace `aabbab`: AZ₀, AAZ₀, AZ₀, Z₀, AZ₀, Z₀, then ε-move to qf: **accept**. `aabba` ends with AZ₀: reject.

**Worked: wwᴿ (even palindromes):** push in q0; at some point guess "this is the middle" (ε-move to q1); in q1 pop and match; accept at Z₀.

<img alt="PDA for ww reverse" src="images/at-pda-wwr.svg" style="width:80%">

Accepts `abba`, `aabbaa`; rejects `aba`, `abab`. A deterministic PDA can't know where the middle is, which is why NPDA > DPDA.

> **Practice 5.1** PDA for {aⁿb²ⁿ : n ≥ 1}.

**Answer.** Push two a's for each a, pop one for each b:

- δ(q, a, Z₀) = (q, aaZ₀), δ(q, a, a) = (q, aaa)
- δ(q, b, a) = (p, ε), δ(p, b, a) = (p, ε)
- δ(p, ε, Z₀) = (f, Z₀), accept by final state f.

Trace `abb`: (q, abb, Z₀) ⊢ (q, bb, aaZ₀) ⊢ (p, b, aZ₀) ⊢ (p, ε, Z₀) ⊢ (f, ε, Z₀): accept.

> **Practice 5.2** PDA for balanced parentheses.

**Answer.** δ(q, (, Z₀) = (q, (Z₀), δ(q, (, () = (q, (( ), δ(q, ), () = (q, ε), δ(q, ε, Z₀) = (f, Z₀). A `)` with no `(` on top has no move, so `())(` is rejected; `(())()` returns to Z₀ and is accepted.

> **Practice 5.3** (2025 Q4(b) style) What does this PDA accept, and how? δ(q0, a, Z₀) = (q0, aZ₀), δ(q0, a, a) = (q0, aa), δ(q0, b, a) = (q1, a), δ(q1, b, a) = (q1, a), δ(q1, c, a) = (q2, ε), δ(q2, c, a) = (q2, ε), δ(q2, ε, Z₀) = (q2, ε).

**Answer.** a's are pushed; b's leave the stack alone (they replace a by a); each c pops one a; the last move pops Z₀. So **L = {aⁿbᵐcⁿ : n, m ≥ 1}, accepted by empty stack** (the stack becomes completely empty; q2 is not a final state). Trace `abc`: (q0, abc, Z₀) ⊢ (q0, bc, aZ₀) ⊢ (q1, c, aZ₀) ⊢ (q2, ε, Z₀) ⊢ (q2, ε, ε): accept. `abcc`: after the first c the stack is Z₀, and a second c has no move: reject.

> **Practice 5.4** (Sample paper 2022) PDA for strings over {a, b} that do **not** contain `abab`.

**Answer.** This language is **regular**, and a DFA is just a PDA that never touches its stack (every move keeps Z₀ as it is). Track how much of `abab` has just been matched (states 0 to 3), with 4 as a dead state:

| State | a | b |
| --- | --- | --- |
| → \* 0 | 1 | 0 |
| \* 1 | 1 | 2 |
| \* 2 | 3 | 0 |
| \* 3 | 1 | 4 |
| 4 | 4 | 4 |

As PDA moves: δ(i, x, Z₀) = (j, Z₀) for each table entry, accept by final state {0, 1, 2, 3}. (Note 3 on a goes back to 1, not 0: `abaa` still ends with `a`, the start of a new match.)

### 5.3 CFG to PDA

The PDA **simulates a leftmost derivation on its stack**. One state q, stack starts with S, accept by empty stack:

1. **Expand:** for each rule A → α, add **δ(q, ε, A) = (q, α)**.
2. **Match:** for each terminal a, add **δ(q, a, a) = (q, ε)**.

**Worked (2025 Q4(c)):** S → aSb | bSa | ε:

<img alt="PDA built from the CFG" src="images/at-pda-cfg.svg" style="width:56%">

Trace `abab`: (q, abab, S) ⊢ (q, abab, aSb) ⊢ (q, bab, Sb) ⊢ (q, bab, bSab) ⊢ (q, ab, Sab) ⊢ (q, ab, ab) ⊢ (q, b, b) ⊢ (q, ε, ε): accept.

**Merits:** mechanical, works for every CFG, one state, the run mirrors a leftmost derivation (the basis of top-down parsing). **Demerits:** non-deterministic (it must guess which rule to expand), ε-moves don't consume input, empty-stack acceptance may need converting, and left-recursive rules (A → Aa) can expand forever.

> **Practice 5.5** Convert S → aSa | bSb | c to a PDA and trace `abcba`.

**Answer.** δ(q, ε, S) = {(q, aSa), (q, bSb), (q, c)}; δ(q, a, a) = δ(q, b, b) = δ(q, c, c) = (q, ε); start stack S, empty-stack acceptance. Trace: (q, abcba, S) ⊢ (q, abcba, aSa) ⊢ (q, bcba, Sa) ⊢ (q, bcba, bSba) ⊢ (q, cba, Sba) ⊢ (q, cba, cba) ⊢ (q, ba, ba) ⊢ (q, a, a) ⊢ (q, ε, ε): **accept**. It accepts exactly wcwᴿ.

> **Practice 5.6** Why can't a DPDA accept {wwᴿ}?

**Answer.** While reading, a deterministic machine must decide at every symbol whether to keep pushing or start popping, but nothing marks the middle. After reading `ab`, the next `b` must be **popped** if the input is `abba` but **pushed** if it is `abbbba`, and the machine can't see ahead to know which. An NPDA guesses the middle on every branch at once and accepts if any guess works. With a marker (wcwᴿ) a DPDA is enough.

---

## 6. Unit 5: Turing Machines and Computability

### 6.1 The Turing machine

A **Turing machine** is a finite control with an **infinite tape** it can **read and write**, and a head that moves **left or right** one cell at a time. Think of a person with a pencil and eraser, working on an endless strip of paper, following a fixed rulebook. The **Church–Turing thesis** says this captures everything that can be computed by any mechanical procedure.

<img alt="Turing machine architecture" src="images/at-tm-arch.svg" style="width:68%">

**Formally** M = (Q, Σ, Γ, δ, q₀, B, F): Σ the input alphabet, Γ the tape alphabet (Σ, the blank B and any markers you invent), δ: Q × Γ → Q × Γ × {L, R} (may be undefined: then the machine **halts**). A move δ(q, X) = (p, Y, D) means: write Y over X, move in direction D, go to state p. It accepts if it halts in a final state.

**Salient features:** unbounded memory; read and write anywhere; it may loop forever (the source of undecidability); a **universal TM** can simulate any TM from its description; multi-tape, two-way and non-deterministic variants all have the **same power**.

**Why a TM beats a PDA:** popping destroys information. After matching a's against b's the stack is used up, so the PDA cannot also check c's. A TM can go back, re-read and mark cells as often as it likes. (Even a PDA with **two** stacks is as strong as a TM.)

| | PDA | TM |
| --- | --- | --- |
| Memory | stack, only the top visible | tape, any cell reachable by moving |
| Input | read once, left to right | on the tape, read and written, both directions |
| Languages | context-free | recursively enumerable |
| Determinism | NPDA > DPDA | NTM = DTM |
| Halting | always halts on finite input | may loop forever |

**How to design a TM:** treat the tape as scratch paper. For "match several things" problems: **mark one of each per round** (a → X, b → Y, c → Z), **walk back**, repeat, then check nothing unmarked is left.

**Recipe 1, the easiest: binary increment** (add 1 to a binary number). Go right to the end; walk left turning trailing 1s into 0s (the carry); the first 0 (or the blank in front) becomes 1.

<img alt="TM for binary increment" src="images/at-tm-inc.svg" style="width:80%">

`1011 → 1100`, `111 → 1000`, `10 → 11`.

**Recipe 2, the exam favourite: aⁿbⁿcⁿ** (2025 Q5(b), sample paper 2022).

<img alt="TM for a^n b^n c^n" src="images/at-tm-anbncn.svg" style="width:88%">

| State | a | b | c | X | Y | Z | B |
| --- | --- | --- | --- | --- | --- | --- | --- |
| q0 | q1, X, R | | | | q4, Y, R | | |
| q1 | q1, a, R | q2, Y, R | | | q1, Y, R | | |
| q2 | | q2, b, R | q3, Z, L | | | q2, Z, R | |
| q3 | q3, a, L | q3, b, L | | q0, X, R | q3, Y, L | q3, Z, L | |
| q4 | | | | | q4, Y, R | q4, Z, R | qf, B, R |

Trace `aabbcc` in short: round 1 gives XaYbZc, round 2 gives XXYYZZ, then q4 reads Y, Y, Z, Z, blank: **accept**. `aabbc`: in round 2, q2 hits the blank looking for a c: no move, **reject**. The full step-by-step trace is in the Unit 5 doc.

> **Practice 6.1** TM for unary addition: input 1ᵐ01ⁿ, output 1ᵐ⁺ⁿ (e.g. 111011 → 11111).

**Answer.** Turn the 0 into a 1 (now there's one 1 too many), then erase the last 1.

| State | 1 | 0 | B |
| --- | --- | --- | --- |
| q0 | q0, 1, R | q1, 1, R | |
| q1 | q1, 1, R | | q2, B, L |
| q2 | qf, B, R | | |

`111011`: becomes `111111`, then the last 1 is erased: `11111`.

> **Practice 6.2** TM for {0ⁿ1ⁿ : n ≥ 1}.

**Answer.** Same marking idea with two symbols:

| State | 0 | 1 | X | Y | B |
| --- | --- | --- | --- | --- | --- |
| q0 | q1, X, R | | | q3, Y, R | |
| q1 | q1, 0, R | q2, Y, L | | q1, Y, R | |
| q2 | q2, 0, L | | q0, X, R | q2, Y, L | |
| q3 | | | | q3, Y, R | qf, B, R |

`0011` → X0Y1 → XXYY → q3 checks Y, Y, blank: accept. `001` gets stuck in q1 at the blank: reject.

> **Practice 6.3** (2024 Q5(a), 2022 Q5(a) variant) TM that appends the reverse of w to w: `ab` → `abba`.

**Answer.** Copy the original symbols from **right to left**, each to the end of the tape; that writes them in reverse order. Mark processed originals as X (for a) or Y (for b) and write copies as x or y, so the machine can tell them apart; restore all letters at the end.

- **s:** move right over a, b; at the blank move left, go to f.
- **f (find the rightmost unprocessed original, moving left):** a → write X, R, go to carry-a; b → write Y, R, go to carry-b; skip X, Y, x, y (move L); at the blank (nothing left) move R, go to c.
- **carry-a / carry-b:** move right over X, Y, x, y; at the blank write x (or y), move L, go back to f.
- **c (cleanup):** moving right, X → a, Y → b, x → a, y → b; at the blank halt (accept).

`ab`: mark b, append y → `aYy`; mark a, append x → `XYyx`; cleanup → `abba`. (Simulated for every w over {a, b} up to length 7.)

### 6.2 Non-deterministic TMs, TMs as function computers

- **NTM:** several possible moves; accepts if any branch accepts. **No more powerful** than a DTM (a DTM tries all branches breadth-first), only possibly exponentially faster, which is where P vs NP comes from.
- **Computing functions:** the input is on the tape, the tape at halting is the output (unary addition above, binary increment).

### 6.3 Primitive recursive functions (asked almost every year)

Built from the **basic functions**: zero Z(x) = 0, successor S(x) = x + 1, projections Pᵢⁿ(x₁, …, xₙ) = xᵢ, using only:

- **Composition:** plug functions into functions.
- **Primitive recursion:** f(x, 0) = g(x) and f(x, y + 1) = h(x, y, f(x, y)) (the value at y + 1 is built from the value at y).

All primitive recursive functions are **total** and computable. Not every computable function is primitive recursive: the **Ackermann function** is total and computable but grows too fast. Adding the **μ (minimisation)** operator gives exactly the TM-computable functions.

**How to prove f is primitive recursive:** write f using only already-known primitive recursive functions and the two operations. The decomposition *is* the proof.

- **add:** add(x, 0) = P₁¹(x) = x; add(x, y + 1) = S(add(x, y)). Primitive recursion with g = P₁¹, h(x, y, z) = S(z).
- **f(x, y) = 2x + y** (2024): f = add(add(x, x), y), a composition of add. Check f(3, 4) = 10.
- **f(x, y) = xy + 2y** (2022): f = add(mult(x, y), mult(2, y)). Check f(3, 4) = 20.

> **Practice 6.4** (Sample paper 2022) Show f(x, y) = x·y is primitive recursive.

**Answer.** mult(x, 0) = Z(x) = 0; mult(x, y + 1) = mult(x, y) + x = add(P₃³(x, y, z), P₁³(x, y, z)) with z = mult(x, y). That is primitive recursion with g = Z and h(x, y, z) = add(z, x), and add is primitive recursive, so **mult is primitive recursive**.

> **Practice 6.5** Show the factorial x! is primitive recursive.

**Answer.** fact(0) = 1 = S(Z(0)); fact(y + 1) = (y + 1)·fact(y) = mult(S(y), fact(y)). Primitive recursion with a constant base and h(y, z) = mult(S(P₁²(y, z)), P₂²(y, z)), built from S, projections and mult. **Primitive recursive.**

### 6.4 Recursive, RE and non-RE

The question changes from "can a machine do X" to **"can any machine settle X for every input?"**

- **Recursive (decidable):** a TM **halts on every input** with the right yes/no (a *decider*). Examples: every regular and context-free language, aⁿbⁿcⁿ, "is n prime".
- **Recursively enumerable (RE, semi-decidable):** a TM halts and says **yes** on every member, but on non-members it may say no **or loop forever**. Example: A_TM = {⟨M, w⟩ : M accepts w}, the halting language HALT (simulate M; if it halts, say yes).
- **Not RE:** no TM even recognises it. Example: the complement of HALT, the diagonal language L_d.

<img alt="Recursive, RE and all languages" src="images/at-classes.svg" style="width:88%">

**The theorem to remember:** **L is recursive if and only if both L and its complement are RE** (run both recognisers side by side; one must halt). So if L is RE but not recursive (HALT), its complement is **not even RE**.

> **Practice 6.6** True or false: (a) the complement of a recursive language is recursive; (b) the complement of an RE language is RE; (c) A_TM is RE; (d) if L and its complement are both RE, L is recursive.

**Answer.** (a) **True:** swap the decider's yes and no. (b) **False:** HALT is RE but its complement is not. (c) **True:** simulate M on w, say yes if it accepts. (d) **True:** the theorem above.

### 6.5 Decidability for regular and context-free languages

For regular languages and CFLs almost every question is **decidable**, because the check is a search over something finite (states or variables) that must end.

| Question | Regular (DFA) | CFL (CFG) |
| --- | --- | --- |
| w ∈ L? | run the DFA, O(\|w\|) | CYK on the CNF grammar, O(\|w\|³) |
| L = ∅? | can a final state be reached from the start? | does S generate some terminal string? |
| L finite? | no cycle among the useful (reachable and co-reachable) states | no cycle in the variable dependency graph (after simplifying) |
| L₁ = L₂? | **decidable**: minimise both and compare | **undecidable** |

### 6.6 The halting problem and reductions

**Halting problem:** given a TM M and an input w, does M halt on w? **Undecidable** (Turing, 1936).

**Proof by diagonalisation (learn this shape):** suppose a decider H(M, w) always answers correctly. Build D: on input ⟨M⟩, ask H(M, ⟨M⟩) and do the **opposite**: if H says "halts", loop forever; if "loops", halt. Now run D on ⟨D⟩. Whatever H predicts about D, D does the opposite. H is wrong, so it can't exist.

<img alt="Halting problem diagonalisation" src="images/at-halting.svg" style="width:82%">

**Reductions (NPTEL spends a whole week here).** To prove a new problem **B** undecidable, using a problem **A** already known to be undecidable:

1. Assume a decider **R** for B exists.
2. **Construct** (just write down, never run) from any instance x of A an instance f(x) of B with **x ∈ A ⇔ f(x) ∈ B**. This construction always halts.
3. R applied to f(x) would decide A. Contradiction, so B is undecidable.

<img alt="Reduction picture" src="images/at-reduction.svg" style="width:95%">

**Worked: E_TM = {⟨M⟩ : L(M) = ∅} is undecidable** (from A_TM). Given ⟨M, w⟩, build M_w: "on any input x, ignore x, run M on w, accept if M accepts". Then L(M_w) = Σ\* if M accepts w, and ∅ if not. So "is L(M_w) empty?" answers "does M **not** accept w?", and a decider for E_TM would decide A_TM. Contradiction.

The usual confusion: M_w may run forever when *run*, but *building its description* from ⟨M, w⟩ always finishes. Reductions only ever build.

> **Practice 6.7** Show {⟨M⟩ : M accepts ε} is undecidable.

**Answer.** Reduce from A_TM. Given ⟨M, w⟩, build M_w as above (ignore the input, run M on w, accept if it accepts). M_w accepts ε ⇔ M accepts w. A decider for "accepts ε" would therefore decide A_TM, which is impossible. **Undecidable.**

### 6.7 Rice's theorem

Every undecidable question so far was about **what language** a TM accepts, not about how it's written. **Rice's theorem** makes that general:

> **Every non-trivial property of the language L(M) of a Turing machine is undecidable.** *Non-trivial:* some TMs' languages have it and some don't.

**Proof idea:** same reduction from A_TM. Say ∅ doesn't have the property and some language L₀ = L(M₀) does. Given ⟨M, w⟩, build M′: "on input x, first run M on w; if it accepts, run M₀ on x". Then L(M′) = L₀ (has the property) if M accepts w, and ∅ (doesn't) otherwise. A decider for the property would decide A_TM.

**Use it as a one-line answer:** "is L(M) empty / finite / regular / context-free / does it contain `ab`?" are all **undecidable by Rice's theorem**. **It does not apply** to questions about the machine itself, like "does M have 5 states?" (decidable: read the description).

> **Practice 6.8** Decidable or undecidable? (a) {⟨M⟩ : L(M) is finite}; (b) {⟨M⟩ : M has at most 5 states}; (c) {⟨M⟩ : M halts on ε within 100 steps}; (d) {⟨D⟩ : D is a DFA and L(D) = ∅}; (e) {⟨M⟩ : L(M) is regular}.

**Answer.** (a) **Undecidable** (Rice: non-trivial language property). (b) **Decidable** (count states; a property of the code, not the language). (c) **Decidable** (simulate exactly 100 steps; the bound makes it finite, and it is about the run, not L(M)). (d) **Decidable** (reachability in the DFA's graph). (e) **Undecidable** (Rice).

### 6.8 P, NP, NP-hard, NP-complete

Among decidable problems the next question is **how fast**.

| Class | Meaning | Examples |
| --- | --- | --- |
| **P** | solvable by a deterministic TM in polynomial time | sorting, shortest path, 2-SAT |
| **NP** | a proposed answer (certificate) can be **checked** in polynomial time; equivalently, an NTM solves it in polynomial time | SAT, CLIQUE, Hamiltonian path, subset sum |
| **NP-hard** | **every** NP problem reduces to it in polynomial time: at least as hard as all of NP | NP-complete problems, also the halting problem (not even decidable) |
| **NP-complete** | **NP-hard and in NP** | SAT (first one, Cook–Levin 1971), CLIQUE, VERTEX-COVER, TSP (decision) |

P ⊆ NP, and NP-complete = NP ∩ NP-hard.

<img alt="P, NP, NP-hard, NP-complete" src="images/at-p-np.svg" style="width:82%">

**Proving X NP-complete:** (1) X ∈ NP (give a certificate and a fast checker); (2) reduce a known NP-complete problem (ultimately SAT) to X in polynomial time. Example: a 3-CNF formula with k clauses becomes a graph with one node per literal, edges between nodes in different clauses that don't contradict each other; the formula is satisfiable ⇔ the graph has a clique of size k. So SAT ≤ₚ CLIQUE and CLIQUE is NP-complete.

**P = NP?** Open. Nobody has a polynomial algorithm for any NP-complete problem, and nobody has proved one can't exist.

> **Practice 6.9** (2022 Q5(c), 2024) Explain P vs NP-hard, and show CLIQUE ∈ NP.

**Answer.** **P:** problems solvable in polynomial time by a deterministic TM (sorting). **NP-hard:** problems to which every NP problem reduces in polynomial time; they need not be in NP or even decidable (the halting problem is NP-hard). If any NP-hard problem were in P, every NP problem would be in P, so P = NP. **CLIQUE ∈ NP:** the certificate is the list of k vertices; check every pair is joined by an edge, k(k − 1)/2 checks, polynomial.

> **Practice 6.10** If someone finds a polynomial algorithm for SAT, what follows?

**Answer.** SAT is NP-complete, so every NP problem reduces to it in polynomial time. Reduce, then run the fast SAT algorithm: every NP problem becomes polynomial. **P = NP.**

---

## 7. Do the 2025 paper, cold

Close this document and attempt the whole 2025 paper from the **Endsem Solved 2025** doc in this folder without looking at the answers. About 36 minutes per question (3 hours, 5 questions). Then mark yourself.

| Question | You should now be able to | Section here |
| --- | --- | --- |
| Q1 | diagram vs table, NFA to DFA, minimisation | §2.2 to §2.4 |
| Q2 | RE simplification, pumping lemma statement and limits, spot a secretly regular language | §3.1, §3.4 |
| Q3 | CFG for a union, LMD/RMD/parse tree and ambiguity, Chomsky comparison | §1, §4.2, §4.3 |
| Q4 | FA vs PDA, find a given PDA's language and acceptance mode, CFG to PDA | §5 |
| Q5 | TM vs PDA, design a TM, recursive vs RE vs non-RE (plus decidability, Rice, P/NP if the paper leans NPTEL) | §6 |

Wherever you got stuck is your Hour 12 redo, not the topics you already have.

---

## 8. Cheat sheet (tonight, and again tomorrow morning)

**The spine:** Regular ⊂ Context-free ⊂ Context-sensitive ⊂ RE; FA ⊂ PDA ⊂ LBA ⊂ TM; grammar types 3 ⊂ 2 ⊂ 1 ⊂ 0.

**Recipes, one line each:**

- **DFA design:** one state per "thing I must remember about the string so far".
- **NFA to DFA:** states are sets; start {q₀}; next = union of δ over the set; final if it contains an NFA final.
- **Minimise:** split final / non-final; keep splitting groups whose members land in different groups; stop when stable.
- **Arden:** one equation per state (+ ε at the start); R = Q + RP ⇒ R = QP\*; answer = sum over final states.
- **Pumping lemma:** assume regular, pick w with |w| ≥ p, y sits in the first p symbols, some i breaks it, contradiction. Never proves regularity.
- **CFG design:** generate matched parts together, outside in; union = S → S₁ | S₂.
- **Simplify:** ε-rules, then unit rules, then useless symbols (non-generating, then unreachable).
- **CNF:** simplify, replace terminals in long bodies by Cₐ, break long bodies into a chain.
- **PDA design:** push the opening part, pop on the matching part; "equal counts" = push the excess.
- **CFG to PDA:** expand δ(q, ε, A) = (q, α), match δ(q, a, a) = (q, ε), empty stack.
- **TM design:** mark one of each per round, walk back, repeat, check nothing is left.
- **Primitive recursive:** write f from Z, S, projections, add, mult with composition and primitive recursion.
- **Undecidable:** reduce A_TM (or HALT) to it, or cite Rice if it's a non-trivial property of L(M).
- **NP-complete:** in NP (certificate) + a polynomial reduction from a known NP-complete problem.

**Writing for full marks:** formal definition or theorem first; then the construction with every intermediate step (tables, not just the final answer); then a **verification** line with a few strings. Almost every 2025 question asked for that last part.

You started this morning never having seen a DFA. By tonight you've built DFAs, NFAs, REs, CFGs, PDAs and TMs by hand, and you know the one undecidability proof every other one copies. That's the whole syllabus.
