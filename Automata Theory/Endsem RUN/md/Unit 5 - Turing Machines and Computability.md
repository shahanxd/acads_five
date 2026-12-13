# Automata Unit 5: Turing Machines and Computability

*Endsem RUN · about 50 minutes*

**The whole unit in one breath:** a Turing machine is a finite control with an **infinite tape it can read and write in both directions**. That makes it as powerful as any computer (Church–Turing thesis). Some problems it can always answer (**decidable/recursive**), some it can only confirm "yes" for (**recursively enumerable**), and some it can't handle at all; the **halting problem** is the famous undecidable one.

**What the endsem asks from here:** TM architecture vs PDA, design a TM (aⁿbⁿcⁿ is the favourite), primitive recursive functions (prove a given f(x, y) is one — asked almost every year), and recursive vs RE vs non-RE, plus P vs NP-Hard. 2025's whole Q5. **The exam is based on NPTEL's "Theory of Computation" (Prof. Raghunath Tewari), which goes further than the printed syllabus in its last two weeks: decidability of regular/CFL properties, the reduction technique, Rice's theorem and an intro to NP-completeness — all added below (§5–8).** **The TM below was simulated on every string up to length 7.**

---

## 1. The Turing machine · Slow down

Picture a person with a pencil and eraser, working on an endless strip of paper divided into squares, following a fixed rulebook that only looks at their current "mood" (state) and the one square under their eye. Alan Turing (1936) argued that this captures **everything** that can be computed mechanically.

> **Endsem 2025 · Q5(a) · 4.5 marks**
> Explain the architecture, components and salient features of a Turing Machine. Analyse how it differs from a pushdown automaton in terms of computational power.

**Answer.**

**Architecture:**

```
   ... | B | B | a | a | b | b | B | B | ...      <- infinite tape (cells), B = blank
                     ^
                     |  read/write head (moves L or R one cell per step)
             +--------------------+
             |   finite control   |  current state q, transition function δ
             +--------------------+
```

**Formal definition:** a TM is a 7-tuple **M = (Q, Σ, Γ, δ, q₀, B, F)**:

| Component | Meaning |
| --- | --- |
| Q | Finite set of states |
| Σ | Input alphabet (B ∉ Σ) |
| Γ | Tape alphabet (Σ ⊂ Γ, B ∈ Γ; extra marker symbols like X, Y) |
| δ | Transition function δ: Q × Γ → Q × Γ × {L, R} (partial) |
| q₀ | Start state |
| B | Blank symbol, filling all cells except the input |
| F | Final (accepting/halting) states |

**One move:** δ(q, X) = (p, Y, D): in state q reading X, **write Y**, **move** the head one cell left or right (D), and go to state p. The machine **halts** when no move is defined; it accepts if it halts in a final state. An **instantaneous description** is written like `XaY[q2]bZc` (tape with the state just before the scanned cell).

**Salient features:**

- **Unbounded memory:** an infinite tape, used as both input and working storage.
- **Read and write anywhere:** the head moves both ways, so data can be revisited and modified any number of times.
- **Can loop forever:** on some inputs it may never halt; this is what makes some questions undecidable.
- **Universal:** a **universal TM** can simulate any other TM given its description (the idea of the stored-program computer).
- **Robust:** multi-tape, multi-track, two-way infinite and non-deterministic TMs all have the **same** power as the basic TM (just faster or more convenient).
- **Church–Turing thesis:** anything computable by an algorithm is computable by a TM.
- Recognises Type 0 (recursively enumerable) languages; computes functions (e.g. unary addition: 111 0 11 → 11111).

**TM vs PDA, computational power:**

| Basis | Pushdown automaton | Turing machine |
| --- | --- | --- |
| Memory | Stack: unbounded but **LIFO**, only the top is accessible; **read-only input**, one pass left to right | Tape: unbounded, **random access by moving**; input on the tape, **read and write**, move both ways |
| Languages | Context-free (Type 2) | Recursively enumerable (Type 0), a strict superset |
| Example beyond the other | — | aⁿbⁿcⁿ, ww, a^(2ⁿ) (not context-free) |
| Determinism | NPDA > DPDA | NTM = DTM in power |
| Halting | Always halts on finite input (one pass) | May loop forever |
| Decidability | Membership decidable | Membership undecidable in general (halting problem) |

**Why the TM is stronger:** the PDA can only see its stack top, and popping destroys information, so it can match **one** pair of counts (aⁿbⁿ) but not **two** (aⁿbⁿcⁿ): after using the stack to match a's with b's, the count is gone. A TM can go back and re-read and mark its tape as often as needed, so it can check any number of counts; in fact a PDA with **two** stacks is already as powerful as a TM.

**A TM is a finite control plus an infinite read/write tape with a two-way head, defined by (Q, Σ, Γ, δ, q₀, B, F); its rewritable, revisitable tape makes it strictly more powerful than a PDA (Type 0 vs Type 2 languages).**

---

## 2. Designing a TM for aⁿbⁿcⁿ · Slow down

> **Endsem 2025 · Q5(b) · 4.5 marks**
> Design a Turing machine that accepts L = {aⁿbⁿcⁿ | n ≥ 1}. Verify your answer with suitable examples.

**Answer.**

**Idea (match one a, one b and one c per round):** mark the leftmost unmarked a as X, move right and mark the first unmarked b as Y, move right and mark the first unmarked c as Z, then go back left to the X and repeat. When no a's are left, check that only Y's and Z's remain.

**States:**

- q0: look for an a to mark (or, if only Y's are left, go check the end).
- q1: moving right past a's and Y's to find a b.
- q2: moving right past b's and Z's to find a c.
- q3: moving left back to the last X.
- q4: final check: only Y's and Z's until the blank.
- qf: accept.

**Transition table** (blank = B; empty cell = no move, so the TM halts and rejects):

| State | a | b | c | X | Y | Z | B |
| --- | --- | --- | --- | --- | --- | --- | --- |
| q0 | (q1, X, R) | | | | (q4, Y, R) | | |
| q1 | (q1, a, R) | (q2, Y, R) | | | (q1, Y, R) | | |
| q2 | | (q2, b, R) | (q3, Z, L) | | | (q2, Z, R) | |
| q3 | (q3, a, L) | (q3, b, L) | | (q0, X, R) | (q3, Y, L) | (q3, Z, L) | |
| q4 | | | | | (q4, Y, R) | (q4, Z, R) | (qf, B, R) |
| qf | | | | | | | |

M = ({q0, q1, q2, q3, q4, qf}, {a, b, c}, {a, b, c, X, Y, Z, B}, δ, q0, B, {qf}).

**Verification: aabbcc (accept)**, the state shown just before the scanned symbol:

```
[q0]aabbcc  ->  X[q1]abbcc  ->  Xa[q1]bbcc  ->  XaY[q2]bcc  ->  XaYb[q2]cc
            ->  XaY[q3]bZc  ->  Xa[q3]YbZc  ->  X[q3]aYbZc  ->  [q3]XaYbZc
            ->  X[q0]aYbZc  ->  XX[q1]YbZc  ->  XXY[q1]bZc  ->  XXYY[q2]Zc
            ->  XXYYZ[q2]c  ->  XXYY[q3]ZZ  ->  XXY[q3]YZZ  ->  XX[q3]YYZZ
            ->  X[q3]XYYZZ  ->  XX[q0]YYZZ  ->  XXY[q4]YZZ  ->  XXYY[q4]ZZ
            ->  XXYYZ[q4]Z  ->  XXYYZZ[q4]B ->  XXYYZZB[qf]          ACCEPT
```

**aabbc (reject):** after the first round the tape is XaYbZ…; in the second round q2 passes b and Z and reaches the blank looking for a c: no move for (q2, B), so it halts in a non-final state: **reject** (fewer c's).

**abcc (reject):** after one round, XYZc; q0 sees Y and enters q4, which reads Y, Z and then **c**: no move for (q4, c): **reject** (extra c).

**aabc, abbc, acb, ε (reject):** each gets stuck in a state with no move for the symbol under the head (e.g. q1 sees c with no b, or q0 sees a blank at the start).

(Simulated: the machine accepts exactly the strings aⁿbⁿcⁿ, n ≥ 1, among all strings over {a, b, c} up to length 7.)

**Mark a → X, b → Y, c → Z in rounds, return to the last X, and finally check that only Y's and Z's remain: the TM accepts exactly aⁿbⁿcⁿ (n ≥ 1).**

---

## 3. Non-deterministic TMs and computing functions · Quick

- **Non-deterministic TM (NTM):** δ gives a set of possible moves; it accepts if **any** branch accepts. NTMs are **no more powerful** than DTMs: a DTM can simulate one by trying all branches breadth-first (possibly exponentially slower; that gap is the P vs NP question).
- **TM as a function computer:** the input is written on the tape, and the content when the TM halts is the output. E.g. unary addition: input 111011 (3 + 2), the TM replaces the 0 by 1 and erases the last 1 → 11111 (5).
- **Primitive recursive functions:** built from the basic functions (zero Z(x) = 0, successor S(x) = x + 1, projections Pᵢⁿ(x₁,…,xₙ) = xᵢ) using only two rule-forming operations: **composition** (plug functions into each other) and **primitive recursion** — f(x, 0) = g(x) (base case), f(x, y + 1) = h(x, y, f(x, y)) (step case: the value at y + 1 is built from x, y and the value at y). Examples: addition, multiplication, factorial, exponentiation. All are **total** (defined on every input, always halt) and **TM-computable**, but not every computable function is primitive recursive (the **Ackermann function** is total and computable but grows too fast to be built this way); adding the **μ (minimisation) operator** — search for the smallest y making something zero — gives the partial recursive functions, exactly the TM-computable ones (Church–Turing thesis again, in function form).

> **Exam pattern (asked almost every year: 2022, 2024, sample paper) · "Show that f(x, y) = … is primitive recursive."**

**The method, step by step:** build f out of **already-known** primitive recursive functions (start from add and mult, which are themselves built from Z, S, projections) using only composition and primitive recursion, and name each step.

**Worked example 1 — addition itself, from the basic functions** (the building block every later proof uses):

```latex
\begin{aligned}
\text{add}(x, 0) &= x = P_1^1(x) \\
\text{add}(x, y+1) &= \text{add}(x, y) + 1 = S(P_3^3(x, y, \text{add}(x, y)))
\end{aligned}
```

Base case uses a projection (just hand back x); step case takes the previous value (3rd argument of h) and applies successor. This is exactly the shape of primitive recursion, with base function g = P₁¹ and step function h(x, y, z) = S(z). **Hence add is primitive recursive**, and mult(x, y) is proved the same way: mult(x, 0) = 0 = Z(x); mult(x, y+1) = mult(x, y) + x = add(mult(x, y), x) — a **composition** of add (already shown p.r.) with projections.

**Worked example 2 — f(x, y) = 2x + y** (2024 Q5(b)):

```latex
f(x, y) = \text{add}(\text{mult}(2, x), y) = \text{add}(\text{add}(x, x), y)
```

f is the **composition** of add with itself (add, mult and composition are all already known to be primitive recursive), so **f is primitive recursive**. Check: f(3, 4) = 2(3) + 4 = 10 ✓.

**Worked example 3 — f(x, y) = xy + 2y** (2022 Q5(b)):

```latex
f(x, y) = \text{add}\big(\text{mult}(x, y),\ \text{mult}(2, y)\big)
```

Again a **composition** of mult (p.r.) and add (p.r.): plug mult(x, y) and mult(2, y) into add. Since composing primitive recursive functions gives a primitive recursive function, **f is primitive recursive**. Check: f(3, 4) = 3(4) + 2(4) = 20 ✓.

**The one-line argument to always give:** *"f is built using only composition and primitive recursion from functions already known to be primitive recursive (Z, S, projections, add, mult), so by closure of the primitive recursive functions under these operations, f is primitive recursive."* Then show the actual decomposition, as above — that decomposition **is** the proof, the sentence is just the justification for why it counts as one.

---

## 4. Recursive, RE and non-RE languages · Slow down

> **Endsem 2025 · Q5(c) · 4.5 marks**
> Analyse the differences between recursive, recursively enumerable and non-recursively enumerable languages. How are these related to Turing machines?

**Answer.**

These classes are defined by **what a Turing machine can do** with the language:

**Recursive (decidable) languages:** there is a TM that **halts on every input**, accepting strings in L and **rejecting** (halting) strings not in L. Such a TM is a **decider**: membership is always answered yes or no. Examples: all regular and context-free languages, aⁿbⁿcⁿ, "is n prime", "does a DFA accept w".

**Recursively enumerable (RE, semi-decidable, Turing-recognisable) languages:** there is a TM that **halts and accepts every string in L**, but on strings **not** in L it may **reject or loop forever**. You'll always hear "yes" eventually, but you may never hear "no". Equivalently, some TM can **enumerate** (list) all strings of L. Example: the halting language **H = {⟨M, w⟩ | M halts on w}**, and A_TM = {⟨M, w⟩ | M accepts w}: just simulate M on w; if it halts/accepts, say yes; if it runs forever, so do we.

**Non-recursively enumerable languages:** **no TM** can even recognise them; for some strings in L, every TM fails to say yes. Example: the **complement of the halting language**, {⟨M, w⟩ | M does **not** halt on w}, and the diagonal language L_d = {wᵢ | the i-th TM does not accept wᵢ}. There are uncountably many languages but only countably many TMs, so most languages are not RE.

**Relationships:**

```
   +------------------------------------------------------------+
   |  All languages                                             |
   |   +--------------------------------------------------+     |
   |   |  Recursively enumerable (TM recognises)          |     |
   |   |     +------------------------------------+       |     |
   |   |     |  Recursive (TM decides, always halts) |    |     |
   |   |     |   CSL ⊃ CFL ⊃ Regular              |       |     |
   |   |     +------------------------------------+       |     |
   |   |   e.g. HALT, A_TM (RE but not recursive)         |     |
   |   +--------------------------------------------------+     |
   |   e.g. complement of HALT, L_d (not RE)                     |
   +------------------------------------------------------------+
```

| | Recursive | RE but not recursive | Not RE |
| --- | --- | --- | --- |
| TM exists that… | always halts (decides) | halts on yes-instances only (recognises) | — none |
| On w ∉ L | halts, rejects | may loop forever | — |
| Also called | Decidable | Semi-decidable, Turing-recognisable | Non-recognisable |
| Example | aⁿbⁿcⁿ, CFL membership | Halting problem, A_TM | Complement of HALT, L_d |
| Closed under complement | **Yes** | **No** | — |

**Key theorems:**

- Recursive ⊂ RE (every decider is a recogniser), and the inclusion is **strict** (HALT is RE but not recursive).
- If both L and its complement are RE, then L is recursive (run both recognisers in parallel; one must halt).
- Hence, if L is RE but not recursive, its complement is **not RE**. (That's why the complement of HALT is non-RE.)
- Recursive languages are closed under union, intersection and complement; RE languages under union and intersection but **not** complement.
- Type 0 grammars generate exactly the RE languages.

**Recursive = decided by a TM that always halts; RE = recognised by a TM that halts on all members but may loop on non-members; non-RE = no TM can recognise it. Recursive ⊂ RE ⊂ all languages; L is recursive iff both L and its complement are RE.**

---

## 5. Decidability of regular and CFL properties · Slow down

**NPTEL Week 7** opens with the questions that *are* decidable, before moving to the ones that aren't — because the contrast is the point: for regular and context-free languages, almost everything you'd want to ask is **decidable** (an algorithm always halts with the answer); for TMs in general, almost everything is undecidable (§7).

| Question | Regular (DFA) | CFL (CFG) |
| --- | --- | --- |
| **w ∈ L?** (membership) | Run the DFA on w: O(\|w\|). Decidable. | CYK algorithm on the CNF grammar: O(\|w\|³). Decidable. |
| **L = ∅?** (emptiness) | Is some final state reachable from the start state? (graph reachability / BFS) | Does S derive some terminal string? Compute **generating variables** (can reach a terminal string) bottom-up; L(G) = ∅ iff S is not generating. |
| **L finite?** | Does the DFA's reachable-and-co-reachable part contain a **cycle**? Finite iff no such cycle. | Remove useless symbols and ε/unit productions, build the **dependency graph** on variables (A depends on B if some A-production contains B); L is infinite iff the graph has a cycle reachable from and reaching S. |
| **L₁ = L₂?** | **Minimise both DFAs**; equal iff the minimised DFAs are the same up to renaming (equivalently, decide emptiness of the symmetric difference, which is regular by closure). | **Undecidable** — CFLs are not closed under intersection or complement, so this trick breaks; this is the first place CFLs run out of decidability. |

**Why the regular/CFL algorithms terminate:** each one reduces to a **finite** check — a graph has at most \|Q\| states to search, a grammar has at most \|V\| variables to mark as generating — so termination is never in doubt. **That is exactly what fails for Turing machines in general**: there is no bound on how long a TM might run before halting, so "does it halt" cannot be answered by any such finite search.

> **Exam line:** *The regular and context-free language classes have decidable membership, emptiness and finiteness problems — settled by simple, terminating graph/grammar algorithms. Regular languages additionally have decidable equivalence (compare minimised DFAs); this fails for CFLs, since they are not closed under complement or intersection.*

**Worked check:** for the Unit 1 minimisation example (§4 of Unit 1), the DFA has no dead-end-free cycle avoiding F = {C, E} reachable from A that avoids F forever — F itself is reachable, and after reaching F you can cycle at CE or fall into the trap F — so the language is **infinite** (confirmed: it's {1, 10, 010, 0010, …} ∪ …, unbounded).

---

## 6. Proving undecidability by reduction · Slow down

Showing the **halting problem** is undecidable (below) took a direct diagonalisation argument. Doing that from scratch for *every* new undecidable problem would be painful — so instead, **almost all other undecidability proofs are reductions**: show that if you *could* solve the new problem, you could use that to solve a problem *already known* to be undecidable. Then the new problem must be undecidable too (otherwise the known-undecidable one wouldn't be).

**The reduction template** (A ≤ B, "A reduces to B"): to prove **B** is undecidable, given that **A** is already known to be undecidable —

1. **Assume for contradiction** that a decider $R$ for B exists (always halts, correctly answers B's question).
2. **Build an algorithm for A using R as a subroutine:** given an instance x of A, **compute** (don't run — just construct, which always halts) an instance f(x) of B such that *x ∈ A ⇔ f(x) ∈ B*.
3. Feed f(x) to R. Since R always halts and answers correctly, this gives a decider for A.
4. But A is undecidable — **contradiction**. So R cannot exist: **B is undecidable**.

The crucial skill is step 2: **constructing** f(x), usually a new Turing machine built out of x's machine, **without actually running anything** (the construction itself must always halt, even though the machines it describes might not).

> **Worked example: $E_{TM} = \{\langle M \rangle : L(M) = \emptyset\}$ is undecidable** (does a TM's language happen to be empty?) — reduced from $A_{TM} = \{\langle M, w \rangle : M \text{ accepts } w\}$, which is known undecidable (it's essentially the halting-problem language).

**Proof.** Suppose a decider R existed for $E_{TM}$. Build a decider for $A_{TM}$ as follows: given $\langle M, w \rangle$, **construct** (without running M) a new machine $M_w$ that, on any input x:

1. Erase x; write w on the tape instead.
2. Run M on w.
3. Accept if M accepts w; otherwise run forever (or reject).

**Key property:** $L(M_w)$ is **either** $\Sigma^*$ (if M accepts w, so $M_w$ accepts every x) **or** $\emptyset$ (if M does not accept w, so $M_w$ accepts nothing). So: $L(M_w) = \emptyset \iff M$ does **not** accept $w$.

Now run R on $\langle M_w \rangle$: if R says "empty", answer "M does not accept w"; if R says "not empty", answer "M accepts w". This correctly decides $A_{TM}$ — contradiction, since $A_{TM}$ is undecidable. **Hence $E_{TM}$ is undecidable.**

(Notice the construction of $M_w$ from $\langle M, w \rangle$ is purely mechanical — hardcode w into a new machine's description — and always halts, even though $M_w$ itself might never halt when actually run. That's the usual source of confusion: don't run the reduction, just build the description.)

**Other standard reductions (same template, quote the target and the known-undecidable source):**

| Undecidable problem | Reduced from | One-line idea |
| --- | --- | --- |
| $A_{TM}$ (does M accept w?) | HALT, by diagonalisation directly (§7) | the base case |
| $E_{TM}$ (is L(M) empty?) | $A_{TM}$ | build $M_w$ above |
| Does $L(M) = \Sigma^*$? | $E_{TM}$ (or $A_{TM}$) | similar hard-coding trick |
| Do two TMs accept the same language? | $E_{TM}$ | compare against the empty-language machine |
| Post's Correspondence Problem (PCP) | $A_{TM}$ | encode a TM's computation history as domino matches |
| Is a CFG ambiguous? / do two CFGs agree? | PCP | classic textbook reduction |

**A reduction A ≤ B proves B undecidable by assuming a decider for B, using it to build a decider for the already-undecidable A, and getting a contradiction; the construction step must always halt even though the machines it builds may not.**

---

## 7. Rice's theorem · Slow down

Every undecidable TM-language problem above was about a **property of the language $L(M)$** (is it empty? is it $\Sigma^*$? is it the same as another TM's language?) rather than about M's internal wiring. **Rice's theorem says this is not a coincidence — it's the general case.**

**A property of languages** is any set $P$ of RE languages (think: a yes/no question whose answer depends only on $L(M)$, never on how M is written). $P$ is **trivial** if it is $\emptyset$ (no language has it) or **all** RE languages (every language has it) — trivial properties are decidable (just always say no, or always say yes, ignoring the input entirely).

> **Rice's theorem:** *every **non-trivial** property of the language recognised by a Turing machine is undecidable.* Formally: let P be a set of RE languages with $\emptyset \subsetneq P \subsetneq \{\text{all RE languages}\}$; then $\{\langle M \rangle : L(M) \in P\}$ is undecidable.

**Proof (by reduction from $A_{TM}$, same template as §6).** Exactly one of $P$ and its complement excludes the empty language $\emptyset$ (since $\emptyset$ is some fixed language, it's in at most one of the two); WLOG say $\emptyset \notin P$ (if not, run the whole argument on $P$'s complement instead — undecidability of one gives undecidability of the other). Pick any $L_0 \in P$ — $P$ is non-trivial, so some language is in it — and a TM $M_0$ with $L(M_0) = L_0$. Suppose a decider R for $P$'s language existed. Build a decider for $A_{TM}$: given $\langle M, w \rangle$, construct $M'$ that, on input x:

1. Run M on w. (Ignore x for now.)
2. If M accepts w, run $M_0$ on x and accept iff $M_0$ accepts x.

If M accepts w: $L(M') = L(M_0) = L_0 \in P$. If M never accepts w: step 1 never finishes, so $M'$ never does anything on any x, i.e. $L(M') = \emptyset \notin P$ (since $\emptyset \notin P$ by our WLOG choice). So *M accepts w ⇔ $L(M') \in P$* — run R on $\langle M' \rangle$ to decide $A_{TM}$. Contradiction. **So $P$'s language is undecidable.**

**Why this matters / how to use it in the exam:** Rice's theorem instantly kills *any* question of the form "is L(M)'s property X undecidable?" as long as X is a real property of the *language* (not of the machine's code) and isn't trivially always-true or always-false. Examples it immediately settles:

- Is $L(M)$ empty? Finite? Regular? Context-free? All **undecidable** (Rice).
- Does $L(M)$ contain a specific string w? **Undecidable** (non-trivial: some TMs' languages contain w, some don't).
- Do two given TMs accept the same language? **Undecidable** ("L(M) equals a fixed language" is non-trivial).

**What Rice's theorem does *not* cover** (so these need their own argument, not a one-line Rice citation): properties of the machine's **description** rather than its language — e.g. "does M have at least 5 states?" is **decidable** (just count), because it's a syntactic fact about ⟨M⟩, not a semantic fact about $L(M)$.

**Rice's theorem: any non-trivial yes/no question about what language a TM recognises (not about its code) is undecidable — proved by reducing $A_{TM}$ to it, the same construction-without-running trick as §6.**

---

## 8. The halting problem, and P vs NP vs NP-Hard · Slow down

**Halting problem:** given a TM M and an input w, does M halt on w? **Undecidable** (Turing, 1936) — this is the base case that every reduction above ultimately traces back to.

> **Endsem (2022, 2024) · recurring**
> Explain the Halting Problem of the Turing Machine / Recursively Enumerable Languages, with examples.

**Proof idea (diagonalisation — memorise this shape, it's the ancestor of every undecidability proof):** suppose a decider H(M, w) always correctly answers "does M halt on w?". Build a new machine D(M): run H(M, ⟨M⟩) (feed M **its own description** as the input!); if H says "halts", make D **loop forever**; if H says "doesn't halt", make D **halt**. Now ask: does $D$ halt on input $\langle D \rangle$ (its own description)?

- If **D(⟨D⟩) halts**: by D's construction, that happens exactly when H(D, ⟨D⟩) said "doesn't halt" — but D **did** halt. H was wrong.
- If **D(⟨D⟩) loops**: that happens exactly when H(D, ⟨D⟩) said "halts" — but D **looped**. H was wrong.

Either way H is wrong somewhere, contradicting "H always correctly answers". **So no such H exists: the halting problem is undecidable.** (This is the same diagonal trick as Cantor's proof that the reals are uncountable — build a new object that disagrees with every row of a supposedly-complete table at the diagonal entry.)

**P, NP, NP-Hard, NP-Complete — the exam usually wants this comparison, not a full proof:**

| Class | Definition | Who verifies/solves, how fast |
| --- | --- | --- |
| **P** | Solvable by a **deterministic** TM in **polynomial** time, O(nᵏ) | The algorithm itself runs fast: sorting, shortest path, 2-SAT, primality (AKS) |
| **NP** | A proposed **solution (certificate)** can be **verified** in polynomial time; equivalently, solvable by a **non-deterministic** TM in polynomial time (guess the certificate, verify it) | SAT, CLIQUE, Hamiltonian path, subset-sum, graph colouring, TSP (decision version) — easy to *check* a given answer, no known fast way to *find* one |
| **NP-Hard** | **Every** problem in NP reduces to it in polynomial time — "at least as hard as the hardest NP problem" | May or may not itself be in NP (could be harder still, e.g. the halting problem is NP-Hard but not in NP since it's not even decidable) |
| **NP-Complete** | **NP-Hard AND in NP** — the hardest problems *inside* NP | SAT (Cook–Levin, 1971, the first one proved NP-complete), CLIQUE, VERTEX-COVER, TSP (decision), subset-sum, 3-colouring — all proved via a poly-time reduction **from SAT or from each other** |

```latex
P \subseteq NP \subseteq NP\text{-Hard} \qquad \text{(NP-Complete} = NP \cap NP\text{-Hard)}
```

**Relationship diagram** (assuming the common conjecture P ≠ NP):

```
  +-------------------------------------------+
  |                 NP-Hard                   |
  |     +-----------------------------+       |
  |     |            NP               |       |
  |     |     +----------------+      |       |
  |     |     |       P        |      |       |
  |     |     +----------------+      |       |
  |     |         NP-Complete  (the boundary ring of NP, inside NP-Hard)
  |     +-----------------------------+       |
  +-------------------------------------------+
        Halting problem lives out here: NP-Hard, but undecidable, so not in NP at all.
```

**How an NP-completeness proof actually works (a reduction, exactly like §6's template, but now polynomial-time instead of "always halts"):** to show problem X is NP-complete, (1) show **X ∈ NP** (give a certificate and a poly-time verifier), and (2) show **X is NP-Hard** by taking a *known* NP-complete problem (start the whole chain from SAT) and giving a poly-time **reduction** to X — i.e. a poly-time way to turn any instance of the known problem into an instance of X with the same yes/no answer.

**Worked sketch — SAT ≤p CLIQUE** (used to show CLIQUE is NP-hard, given SAT is): a 3-CNF formula like $(x_1 \lor x_2 \lor \lnot x_3) \land (\lnot x_1 \lor x_2 \lor x_3)$ with k clauses is turned into a graph with one node per **literal occurrence**, grouped into k clause-groups; connect two nodes by an edge iff they're in **different** clause-groups **and** are not negations of each other. **Claim:** the formula is satisfiable iff this graph has a **clique of size k** (pick one true literal per clause; they're pairwise non-contradictory, so pairwise connected). This conversion takes polynomial time (just reading the formula once), so SAT ≤p CLIQUE; since SAT is NP-complete, this shows CLIQUE is NP-Hard, and since a clique is easy to verify (check all pairs are connected — polynomial), CLIQUE ∈ NP too, so **CLIQUE is NP-Complete**.

**Whether P = NP is the most famous open problem in computer science** (a Clay Millennium Prize problem): nobody has found a polynomial algorithm for any NP-complete problem, nor proved none exists.

**Halting problem: undecidable by diagonalisation (build D that does the opposite of what H predicts about itself, contradiction). P = poly-time solvable; NP = poly-time verifiable; NP-Hard = everything in NP reduces to it; NP-complete = NP-Hard ∩ NP (SAT first, by Cook–Levin, then others by reduction from SAT); P = NP is open.**

---

## 9. Quick recap

- TM = (Q, Σ, Γ, δ, q₀, B, F); δ(q, X) = (p, Y, L/R); infinite tape, read/write, two-way head.
- TM > PDA: rewritable, revisitable tape (two stacks = a TM); Type 0 vs Type 2.
- aⁿbⁿcⁿ: mark a → X, b → Y, c → Z, return, repeat; finally only Y, Z, then blank → accept.
- NTM = DTM in power; primitive recursive functions = closure of {Z, S, projections} under composition + primitive recursion. To prove f p.r.: decompose f using add/mult/known p.r. functions (f = 2x+y → add(add(x,x),y); f = xy+2y → add(mult(x,y), mult(2,y))).
- Recursive (decidable, always halts) ⊂ RE (recognisable) ⊂ all; complement of HALT is non-RE.
- Regular/CFL: membership, emptiness, finiteness decidable (finite graph/grammar search); regular equivalence decidable too; CFL equivalence is **not**.
- Undecidability by **reduction**: assume a decider for B, build one for known-undecidable A using it (construct, don't run), contradiction. $E_{TM}$ reduced from $A_{TM}$.
- **Rice's theorem:** any non-trivial property of $L(M)$ is undecidable (proved by reducing $A_{TM}$); doesn't apply to properties of M's code itself.
- Halting problem undecidable by diagonalisation (the ancestor proof).
- P ⊆ NP ⊆ NP-Hard; NP-complete = NP ∩ NP-Hard (SAT first via Cook–Levin, then by reduction, e.g. SAT ≤p CLIQUE); P = NP open.
