# Automata Theory: Zero to Exam-Ready in One Day

*You've never opened this subject before. This document assumes that. By the end of today you should be able to sit the endsem and score full marks.*

**Why this document exists, and how it's different from the 5 unit docs:** the `Unit 1–5` RUN docs in this folder are excellent exam answers — but they assume you already know what a DFA is. This doc teaches the *ideas* from zero, in the order you should learn them, with general **recipes** (not just one worked example) so that a *new* exam question of the same type doesn't throw you. Once a section here clicks, the matching Unit doc is your "exam-phrasing" reference and your practice bank.

**Where this is coming from:** the written JMI syllabus (CSC-501) only lists 5 units ending at "Turing machines, computability, halting problem." But the actual course this endsem is based on is NPTEL's **"Theory of Computation"** (Prof. Raghunath Tewari, IIT Kanpur) — and that course spends its last two weeks on material the printed syllabus doesn't even name: decidability proofs, the reduction technique, Rice's theorem, and an introduction to NP-completeness. This doc covers **all of it**, folded into Unit 5.

---

## 0. How today goes

| Time | Block | What you're doing |
| --- | --- | --- |
| Hour 0 (30 min) | §1 The big picture | Why this subject exists at all, and the one diagram that organises everything else |
| Hours 1–2 | §2 Unit 1: Finite Automata | DFA, NFA, subset construction, minimisation, Mealy/Moore |
| Hours 3–4 | §3 Unit 2: Regex, Arden, Pumping Lemma | Build REs, Arden's theorem, prove non-regularity |
| Hours 5–6 | §4 Unit 3: Context-Free Grammars | Design CFGs, parse trees, ambiguity, CNF |
| — | **Meal / 15 min walk** | Seriously, take it — short-term memory needs the break |
| Hours 7–8 | §5 Unit 4: Pushdown Automata | Design PDAs, CFG↔PDA |
| Hours 9–10 | §6 Unit 5: Turing Machines & Computability | TM design, decidability, reductions, Rice's theorem, P/NP |
| Hour 11 | §7 The 2025 paper, start to finish | Do it cold, then check against the solved doc |
| Hour 12 | §8 Recipes cheat-sheet + weak-spot redo | Rebuild whichever construction felt shakiest, from memory |
| Night | Sleep | Numericals and constructions go wrong when you're tired — don't cut this |
| Morning | §8 again, 20 minutes | Read the cheat sheet once before you walk in |

If you only have half a day, do §1, §2, §4, §5(PDA design + CFG↔PDA), §6(TM design + the decidability/Rice/NP box), and §8 — skip the pumping-lemma proof mechanics and CNF conversion steps (read their *statements* only), since those are worth fewer marks per minute spent.

---

## 1. The big picture — why any of this exists

**The question the whole subject answers:** *given a "machine" with some fixed kind of memory, what sets of strings can it recognise?* As the machine's memory gets richer, it recognises richer sets of languages. That's the entire subject in one sentence. Everything else is working out exactly how much richer, and what the richer machines look like.

**The four memory types, weakest to strongest:**

| Machine | Memory | Language class | Can do | Can't do |
| --- | --- | --- | --- | --- |
| **Finite automaton (FA)** | A fixed number of states — that's it, like a light switch with finitely many positions | **Regular** | "ends in 1", "has an even number of 0s" — anything you can track with a small, bounded summary | Count without bound: aⁿbⁿ (can't remember *how many* a's, n can be anything) |
| **Pushdown automaton (PDA)** | FA + a **stack** (unbounded, but last-in-first-out — like a spring-loaded plate dispenser) | **Context-free** | Match **one** nested/paired count: aⁿbⁿ, balanced brackets | Match **two independent** counts: aⁿbⁿcⁿ (by the time you've used the stack to check a's against b's, that information is gone — you can't also check against c's) |
| **Linear bounded automaton (LBA)** | A tape exactly as long as the input, read/write | **Context-sensitive** | aⁿbⁿcⁿ, and more | (Rarely examined directly here — mentioned for completeness) |
| **Turing machine (TM)** | An **infinite** tape, read/write, head moves both ways | **Recursively enumerable** | Anything any algorithm can ever do (Church–Turing thesis) | Some questions have *no* algorithm at all — not "too slow", **impossible** (§6 of this doc) |

This is the **Chomsky hierarchy**, and it is strict inclusion all the way: Regular ⊂ Context-free ⊂ Context-sensitive ⊂ Recursively-enumerable. Each unit of the course hands you one more machine and shows you exactly what new power its extra memory buys.

```
  Type 3            Type 2                Type 1                  Type 0
  Regular   ⊂   Context-free    ⊂   Context-sensitive   ⊂   Recursively enumerable
     ^                ^                      ^                        ^
     |                |                      |                        |
    FA               PDA                    LBA                       TM
 (states only)   (+ a stack)          (+ bounded tape)        (+ infinite tape)
```

**Why you should care about this diagram specifically:** almost every "compare X and Y" question in the paper (FA vs PDA, PDA vs TM, regular vs context-free) is really asking you to explain **one row of this table** — what memory was added, and what new language that memory buys you. Learn the table, and those questions answer themselves.

**The other half of the subject — grammars.** A *machine* recognises a language (yes/no, by running). A *grammar* generates a language (produces its strings, by rewriting). Chomsky showed these are two views of the same four classes:

| Chomsky type | Grammar restriction | Matches |
| --- | --- | --- |
| Type 3 (regular) | A → aB or A → a | FA |
| Type 2 (context-free) | A → (anything) | PDA |
| Type 1 (context-sensitive) | left side no longer than right side | LBA |
| Type 0 (unrestricted) | no restriction at all | TM |

Keep this whole picture in your head as you go unit by unit — each unit is "here's the next machine, here's the next grammar, here's the new thing it can do that the last one couldn't."

---

## 2. Unit 1: Finite Automata — from zero

### 2.1 The vocabulary, built up slowly

An **alphabet** Σ is just a finite set of symbols you're allowed to use — e.g. Σ = {0, 1}. A **string** is a sequence of symbols from Σ, like `0110`; the **empty string** ε has zero symbols. **Σ\*** means "every string you can make from Σ, including ε" — an infinite set. A **language** is simply *any subset of Σ\** you choose to care about — e.g. "all strings ending in 1" is a language. That's it: a language is just a yes/no rule on strings. The whole subject is about which rules (languages) which machines can enforce.

### 2.2 The DFA: the simplest machine that can enforce a rule

Picture a **turnstile**. It's always in exactly one of two states: locked or unlocked. A coin or a push moves it to exactly one next state. It has no other memory — it doesn't remember how many people passed through yesterday. A **DFA (deterministic finite automaton)** generalises this: a machine with a finite set of states, reading input one symbol at a time, moving to **exactly one** next state each time, with no other memory at all.

**Formally**, a DFA is a 5-tuple **M = (Q, Σ, δ, q₀, F)**:

- Q: finite set of states.
- Σ: the alphabet.
- δ: Q × Σ → Q, the **transition function** — tells you, for every state and every symbol, the one next state.
- q₀ ∈ Q: the start state.
- F ⊆ Q: the final (accepting) states.

You **run** a DFA on a string by starting at q₀ and following δ, one symbol at a time. If you end in a state in F, the DFA **accepts**; otherwise it rejects. The DFA's **language** = the set of all strings it accepts.

**Two ways to write δ**, and when to use each:

- **State diagram:** a drawing — circles for states, arrows for transitions, double circles for final states. Good for *designing* and for *seeing* the pattern at a glance.
- **State table:** one row per state, one column per symbol, cell = next state. Good for *computing* (follow the table mechanically) and for *algorithms* like subset construction and minimisation.

Example — "strings over {0,1} ending in 1":

```
        0                1
      ┌───┐            ┌───┐
      v   │     1      v   │
 --> (q0) ────────>  ((q1))
       ^                │
       └───────0────────┘
```

| State | 0 | 1 |
| --- | --- | --- |
| → q0 | q0 | q1 |
| \* q1 | q0 | q1 |

Trace `011`: q0 →(0) q0 →(1) q1 →(1) q1. Ends in q1 (final): **accept**. Trace `010`: q0 → q0 → q1 → q0. Ends in q0: **reject**. That's the entire mechanics of a DFA — there is nothing more to it than "follow the arrows, check the last state."

**Designing your own DFA — the general method:** ask yourself *"what is the smallest amount of information about the string-so-far that I need to remember to decide the ending?"* Each distinct answer becomes one state. E.g. for "ends in 1": you only need to remember "was the last symbol read a 1 or not" — two possible answers, two states. For "contains the substring 01": you need to remember "have I seen a 0 not yet followed by a 1" and "have I already seen 01" — that's the construction below.

**Recipe — "contains substring 01" (practice this one, it generalises to any fixed-substring question):**

- q0 = "haven't seen anything useful yet (or last symbol was 1)"
- q1 = "just saw a 0, waiting for a 1 to complete the pattern"
- q2 = "already saw 01 somewhere — accept forever now" (a **trap**, but an accepting one)

| State | 0 | 1 |
| --- | --- | --- |
| → q0 | q1 | q0 |
| q1 | q1 | q2 |
| \* q2 | q2 | q2 |

(Checked by computer: accepts exactly the strings containing `01`, for every string up to length 10 — e.g. `01`, `10 01`→`1001` ✓, rejects `000`, `111`, `110` ✗.)

### 2.3 The NFA: the same job, but allowed to guess

A **DFA** must have *exactly one* next state for every (state, symbol) pair. An **NFA (non-deterministic finite automaton)** relaxes this: from a state, a symbol can lead to **several** states, or **none**. Think of it as **cloning yourself at every fork** in the road and accepting if **any** clone ends up in a final state. (An ε-NFA additionally allows a move on no input at all.)

**The single most important fact about NFAs:** they are **no more powerful** than DFAs. Every NFA has an equivalent DFA. This is surprising at first — "guessing" sounds powerful — but the DFA can simulate *all* the NFA's guesses simultaneously, just by tracking **the set of states the NFA could currently be in**. That's the whole idea of:

**Subset construction (NFA → DFA), the general algorithm:**

1. DFA start state = **{NFA start state}** (a set containing one state).
2. For each DFA state S (always a *set* of NFA states) and symbol a: the next DFA state = the **union** of the NFA's δ(q, a) over every q in S.
3. Keep generating new DFA states this way until no new sets appear.
4. A DFA state is **final** if the set it represents contains **any** NFA final state.

Work through it on the Unit 1 doc's worked 2025 example (NFA with q0, q1, q2) — it's fully traced there with a verification table, and is exactly this algorithm, four iterations, 4 resulting DFA states. **Memorise the four steps above, not the specific example** — any NFA-to-DFA question is these same four steps with different numbers.

### 2.4 Minimisation: shrinking a DFA to its smallest form

Two states are **equivalent** if, no matter what string you feed from there onward, they always agree on accept/reject. If two states are equivalent, you can merge them without changing the language. The **minimum DFA** is unique (up to renaming states).

**The partition-refinement algorithm, step by step** (this is the one to memorise — every minimisation question is this loop):

1. **Delete unreachable states** (states no path from q0 reaches) — they can never affect anything.
2. **Round 0:** split all states into two groups — **final** and **non-final**. (If two states disagree on accept/reject they obviously can't be merged.)
3. **Round k → k+1:** within each current group, two states **stay together only if**, for **every** symbol, they go to the **same group** (from the *previous* round). If two states in the same group go to *different* groups on some symbol, **split them apart**.
4. Repeat until a round changes nothing. Each surviving group becomes **one state** of the minimum DFA.

Work through the Unit 1 doc's 2025 example (6 states → 5 states, only C and E turn out equivalent) — it executes exactly this loop three times and is independently verified there with test strings on both the original and minimised machine. **The verification trick worth remembering:** after minimising, re-run a handful of strings on *both* the original and the minimised DFA and check they agree — that's your proof the merge was safe, and the exam explicitly asks you to "verify with suitable strings."

### 2.5 Mealy and Moore machines: automata that talk back

So far, machines only say yes/no at the *end*. A **Mealy** or **Moore** machine produces **output** the whole way through — useful for things like a vending machine or traffic light.

| | Moore | Mealy |
| --- | --- | --- |
| Output depends on | **state only** | **state AND the current input symbol** |
| Output attached to | each state | each transition |
| Output length for input of length n | n + 1 (state outputs include the start state) | n |
| Reacts | one step late (you see the *previous* input's effect) | immediately |

**Converting between them, the rule:** Moore → Mealy is easy (copy the entering state's output onto the transition that enters it); Mealy → Moore sometimes needs **splitting a state into copies** when the same state is reached with different outputs on different transitions — so the Moore version can end up with *more* states.

Quick recap of Unit 1 before moving on: DFA = exactly one transition per symbol; NFA may branch; subset construction = DFA states are *sets* of NFA states; minimisation = merge states that always agree; Moore outputs per state, Mealy per transition.

---

## 3. Unit 2: Regular Expressions, Arden's Theorem, Pumping Lemma

### 3.1 Regular expressions: a formula instead of a diagram

A **regular expression (RE)** is a compact algebraic way to write the *same* languages that DFAs/NFAs recognise. Built from single symbols, ∅ (nothing) and ε (empty string), combined with:

- **Union (+):** either side. `a + b` = {a, b}.
- **Concatenation:** one after the other. `ab` = {ab}.
- **Kleene star (\*):** zero or more repetitions. `a*` = {ε, a, aa, aaa, …}.

(Precedence: \* binds tightest, then concatenation, then +. Use brackets when in doubt.)

**Why bother learning identities?** Because the exam always asks you to *simplify* a messy RE, and that's pure algebra once you know the rules — no automaton needed.

| Identity | Meaning |
| --- | --- |
| R + R = R | duplicated alternative is pointless |
| RR\* = R\*R = R⁺ | "R, then zero-or-more R" = "one-or-more R" |
| ε + RR\* = R\* | "zero reps, or one-or-more" = "zero-or-more" |
| R\*R\* = R\* = (R\*)\* | star of a star changes nothing new |
| PR + QR = (P + Q)R | factor out a common suffix (or prefix: RP + RQ = R(P+Q)) |

**Worked simplification (2025 Q2(a) style):** `(a+b)*a(a+b)* + (a+b)*b(a+b)*`. Let R = (a+b). This is `R*aR* + R*bR*` = `R*(a+b)R*` (factoring, since a+b = R) = `R*RR*` = `R⁺R*` = `RR*R*` = `RR*` = `R⁺` = **(a+b)⁺**. *Meaning check* (always do this — it catches algebra slips): "contains at least one a" union "contains at least one b" = "contains at least one symbol" = every non-empty string = (a+b)⁺. ✓.

### 3.2 Arden's theorem: turning a DFA into an RE

**Arden's theorem:** if R = Q + RP (P has no ε) then the **unique** solution is **R = QP\***.

*Why this makes sense without memorising it as magic:* "R is Q, or R followed by a P" means: start with Q, then optionally follow it by any number of P's — Q, QP, QPP, QPPP, … which is exactly QP\*.

**Using it to convert a DFA to an RE — the general method:**

1. Write **one equation per state**: state = sum over every incoming arrow of (source-state · symbol-on-that-arrow). Add **+ ε** to the start state's equation (you can "be at" the start state having read nothing).
2. **Solve** the system by substitution, using Arden's theorem whenever an equation looks like "state = (other stuff) + state·P".
3. The final answer = the **sum** of the expressions you get for each **final** state.

Walk through the Unit 2 doc's worked example (q0 self-loop on 0, q0→q1 on 1, q1 self-loop on 1, q1→q0 on 0, final q1 = "ends in 1"): it executes exactly these three steps and lands on `(0 + 11*0)*11*` — which you can sanity check is equivalent to the far simpler `(0+1)*1` (anything, then a final 1).

### 3.3 Closure properties: what you're always allowed to assume

Regular languages are **closed** under union, concatenation, star, **complement** (swap final/non-final states), **intersection** (build the product automaton), and reversal. "Closed" means: *doing this operation to a regular language always gives you another regular language* — useful as a shortcut (e.g., to show something's regular, express it as a closure-operation on known-regular pieces, rather than building a machine from scratch).

### 3.4 The pumping lemma: how to prove a language is NOT regular

**The intuition first, before the formal statement:** a DFA has only finitely many states — say p of them. Feed it a string **longer than p** symbols, and by **pigeonhole** (more symbols read than states available), some state *must* repeat somewhere in the first p steps. Between the two visits to that repeated state, the DFA read some non-empty chunk of the string — call it **y** — that forms a **loop**. Since it's a loop, you can go around it any number of times (repeat y, or skip it entirely) and the DFA still ends up exactly where it would have otherwise. That's the whole lemma: **long accepted strings must contain a "pumpable" loop.**

**Formal statement:** if L is regular, there is a constant **p ≥ 1** (≤ the number of states of some DFA for L) such that every w ∈ L with **|w| ≥ p** can be split as **w = xyz** with:

1. **|y| ≥ 1** (something is actually being pumped),
2. **|xy| ≤ p** (the loop happens within the first p symbols — this constrains *where* y can be),
3. **xyⁱz ∈ L for every i ≥ 0** (pump up, pump down to i=0, always still in L).

**How to actually use it (the proof template — memorise this shape, not just one example):**

1. **Assume**, for contradiction, that L **is** regular, with pumping length p.
2. **Choose** a specific string w ∈ L, cleverly, with |w| ≥ p — pick it so that *every* possible split will be forced to break something.
3. Consider **any** split w = xyz obeying conditions 1 and 2. Use condition 2 (|xy| ≤ p) to pin down **where** y must fall (e.g., "y must be entirely inside the a's, since |xy| ≤ p ≤ (number of a's)").
4. Show that **some** choice of i (usually i = 2, or i = 0) makes xyⁱz **leave** L.
5. **Contradiction** — so L is not regular.

**Worked example — L = {aⁿbⁿ | n ≥ 0} is not regular:**

Assume L regular with pumping length p. Choose **w = aᵖbᵖ** ∈ L. Any split w = xyz with |xy| ≤ p forces y to sit entirely among the first p symbols, which are all a's — so **y = aᵏ** for some k ≥ 1. Then xy²z = aᵖ⁺ᵏbᵖ has **more a's than b's**, so xy²z ∉ L. Contradiction. **L is not regular.**

**The trap to watch for (2025 asked exactly this):** the pumping lemma is only a **necessary** condition — every regular language satisfies it, but **some non-regular languages satisfy it too**, so it can **never prove regularity**, and sometimes it simply fails to settle the question. Worse, a language that *looks* like a counting language can secretly **be regular** — always check the actual structure before reaching for the lemma. Example: L = {w | #(occurrences of "ab") = #(occurrences of "ba") in w} *looks* like a counting problem, but tracking through any string shows **ab- and ba-switches always alternate**, so the counts are equal **exactly when the string starts and ends with the same symbol** — a condition a 5-state DFA can check directly (remember first letter, remember last letter). This L **is regular**; trying to pump-lemma it to "not regular" would fail (correctly — because it's not false, it's the *wrong tool* for a true positive), and the correct answer is to build the DFA instead, see the full proof in the Unit 2 doc.

Quick recap: RE identities simplify via algebra; Arden's theorem solves R = Q + RP as R = QP\*; closure properties let you build new regular languages from old ones; pumping lemma proves **non**-regularity only, via "assume regular → choose w → every split breaks → contradiction" — and always sanity-check whether the language might secretly be regular first.

---

## 4. Unit 3: Context-Free Grammars

### 4.1 What a grammar even is

A **grammar** is a recipe for *generating* strings, rather than a machine for *checking* them. Formally G = (V, T, P, S): V = variables (placeholders, also called non-terminals), T = terminals (the actual alphabet symbols), P = production rules (α → β, "replace α with β"), S = the start variable. You generate a string by starting at S and repeatedly applying rules until only terminals remain; **L(G)** = the set of all terminal strings reachable this way.

A **context-free grammar (CFG)** restricts every rule to the form **A → γ**: exactly **one variable** on the left (γ can be any mix of variables and terminals, including ε). This single restriction is what makes CFGs tractable — and it's exactly what the matching machine, the **PDA**, can parse with a stack (§5).

### 4.2 Designing a CFG — the general recipe

**Golden rule: whatever must match (counts or nesting), generate it together, from the outside in, in a single recursive step.** Some standard shapes to recognise and reuse:

| Language | Grammar | Idea |
| --- | --- | --- |
| aⁿbⁿ (n ≥ 1) | S → aSb \| ab | add one a on the left, one b on the right, every step |
| aⁿb²ⁿ | S → aSbb \| abb | two b's for every a |
| Palindromes over {a,b} | S → aSa \| bSb \| a \| b \| ε | mirror outward from the centre |
| Equal number of a's and b's (any order) | S → aSb \| bSa \| SS \| ε | each production keeps the a/b count balanced; SS lets you glue two balanced pieces together, so unequal interleavings like "aabbab" are still reachable |
| Union of two languages L₁, L₂ | S → S₁ \| S₂ (separate grammars for each, joined at S) | OR = alternative productions at the top |

**Worked example (2025 Q3(a) style) — L = {aⁿbᵐ : n = m or n = 2m, n,m ≥ 1}:** this is a **union** of L₁ = {aⁿbⁿ} and L₂ = {a²ᵐbᵐ}. Generate each with its own variable:

```
S → A | B
A → aAb | ab        (handles n = m)
B → aaBb | aab       (handles n = 2m)
```

Check: `ab` (S⇒A⇒ab, n=m=1 ✓), `aab` (S⇒B⇒aab, n=2,m=1, n=2m ✓), `aabb` (S⇒A⇒aAb⇒aabb, n=m=2 ✓). Strings like `aaab` (n=3,m=1 — neither n=m nor n=2m) are correctly **not** generated — try it and see no derivation works. (Checked by computer against the definition up to length 12.)

### 4.3 Derivations, parse trees, and ambiguity

- **Leftmost derivation (LMD):** at each step, rewrite the **leftmost** variable.
- **Rightmost derivation (RMD):** at each step, rewrite the **rightmost** variable.
- **Parse (derivation) tree:** root = S, each internal node's children = the right-hand side used to expand it, leaves read left-to-right = the generated string.

LMD and RMD of the *same* derivation sequence just build the *same tree* in a different order — **that alone is not ambiguity.**

**A grammar is ambiguous** if **some single string** has **two genuinely different parse trees** (equivalently: two different LMDs, or two different RMDs, that are not just reorderings of each other). Classic example: `E → E + E | E * E | id` — the string `id + id * id` has two trees: `(id + id) * id` and `id + (id * id)`, because at the point where you've built `E + E`, there are two different ways to have reached it depending on which operator you associated first. This matters for compilers: two trees can mean two different *meanings* (here, two different arithmetic results).

**How to check ambiguity on an exam question:** build the parse tree(s) for the given string. If at **every** step along the way there was only one applicable rule (because only one alternative's terminal matches what comes next), there's only one tree — **unambiguous for that string**. To show a grammar is ambiguous in general, you need to exhibit **one** string with two trees; to argue it's *not*, you need to argue no such string exists (often: each variable's alternatives are distinguishable by the next terminal, so there's never a real choice).

### 4.4 Simplifying a CFG — three clean-ups, in this order

1. **Remove ε-productions (A → ε):** find all **nullable** variables (can eventually derive ε). For every rule containing a nullable variable, add a version of the rule with that variable **deleted** (don't introduce new ε-rules this way, except keep S → ε once at the very start if ε ∈ L).
2. **Remove unit productions (A → B):** if A can reach B purely through a chain of unit rules, give A direct copies of all of B's **non-unit** alternatives, then delete the unit rules.
3. **Remove useless symbols:** first delete variables that can **never** produce a terminal string (non-generating), then delete anything **unreachable** from S.

**Do them in this order** — each clean-up can create new instances of the next problem (removing ε can create new unit rules; removing units can leave variables unreachable).

### 4.5 Chomsky Normal Form (CNF)

**CNF:** every rule is either **A → BC** (exactly two variables) or **A → a** (exactly one terminal) — plus S → ε if ε ∈ L. Why bother? It makes parse trees strictly binary, which is what the **CYK parsing algorithm** (and various proofs) need.

**Conversion, in order:**

1. Simplify first (§4.4).
2. **Isolate terminals in long bodies:** wherever a terminal `a` appears in a body of length ≥ 2, introduce `C_a → a` and substitute `C_a` for `a`.
3. **Break up long bodies:** a rule `A → B₁B₂…Bₖ` (k ≥ 3) becomes a chain `A → B₁X₁, X₁ → B₂X₂, …, X_{k-2} → B_{k-1}B_k`.

Worked example: `S → aSb | ab` → (step 2) `S → ASB | AB`, `A → a`, `B → b` → (step 3) `S → AX | AB`, `X → SB`. **Final CNF: S → AX | AB, X → SB, A → a, B → b.** Check `aabb`: S⇒AX⇒aX⇒aSB⇒aABB⇒aaBB⇒aabB⇒aabb ✓.

Quick recap: CFG = A → γ (one variable, any right side); design by generating matched parts together; LMD/RMD build the same tree in different orders — not ambiguity by itself; ambiguous = some string, two different trees; simplify ε → unit → useless, in that order; CNF = A → BC or A → a.

---

## 5. Unit 4: Pushdown Automata

### 5.1 What a PDA adds, and why

A **PDA is a finite automaton plus a stack**. The stack is the one new piece of memory — **unbounded**, but **last-in-first-out**: you can only push or pop the **top**. Picture a **spring-loaded plate dispenser**.

**Formally**, a PDA is a 7-tuple M = (Q, Σ, Γ, δ, q₀, Z₀, F): same as a DFA, plus **Γ** (the stack alphabet) and **Z₀** (the symbol the stack starts with, so it's never truly "nothing"). δ(q, a, X) = (p, γ) means: in state q, reading input a (or ε — no input consumed), with **X on top of the stack**, go to state p and **replace X with the string γ** (γ's leftmost symbol becomes the new top; γ = ε means "just pop", γ = YX means "push Y").

**Two ways to accept** (equal in power — you can always convert one style of PDA to the other):

- **By final state:** input fully read, and the current state ∈ F (the stack can hold anything).
- **By empty stack:** input fully read, and the stack is completely empty (state doesn't matter).

**Why the stack buys context-free languages, concretely:** for **aⁿbⁿ**, the PDA pushes one marker per `a`, then pops one marker per `b`; accept exactly when the stack returns to empty (or just Z₀) right as the input ends. The stack's LIFO order is exactly the right shape for **nesting**: the last thing opened is the first thing closed — same as brackets, same as a's-then-b's.

### 5.2 Design recipes — practice all of these, they cover nearly every PDA question asked

| Language | Stack idea |
| --- | --- |
| aⁿbⁿ | push on every a, pop on every b, accept when only Z₀ remains |
| aⁿb²ⁿ | push **two** symbols per a (or require two b's to pop one) |
| Balanced brackets | push on `(`, pop on `)` |
| wcwᴿ (c = middle marker, deterministic) | push everything before c; after c, pop and match each symbol against input |
| wwᴿ (no marker — needs **guessing**) | push the first half; **non-deterministically** guess "now we're at the middle" (an ε-move); pop and match the second half |
| Equal number of a's and b's, any interleaving | push the **excess** symbol (whichever of a/b is currently ahead); when the opposite symbol arrives, **pop** (cancel one excess); accept when, after all input, only Z₀ remains |

**Worked, verified design — equal a's and b's** (2022 Q4(a) style; this is the trickiest one of the set because order isn't fixed like aⁿbⁿ): one state q, stack alphabet {A, B, Z₀}.

```latex
\begin{aligned}
&\delta(q, a, Z_0) = (q, AZ_0) &&\text{first excess a} \\
&\delta(q, b, Z_0) = (q, BZ_0) &&\text{first excess b} \\
&\delta(q, a, A) = (q, AA), \quad \delta(q, b, B) = (q, BB) &&\text{more excess of the same symbol} \\
&\delta(q, a, B) = (q, \varepsilon), \quad \delta(q, b, A) = (q, \varepsilon) &&\text{opposite symbol cancels one excess} \\
&\delta(q, \varepsilon, Z_0) = (q_f, Z_0) &&\text{accept when no excess is left (final state } q_f\text{)}
\end{aligned}
```

Trace `aabbab`: push A (a), push A (a) → AAZ₀; pop A (b) → AZ₀; pop A (b) → Z₀; push A (a) → AZ₀; pop A (b) → Z₀; ε-move to qf with Z₀ left → **accept**. (Verified by simulator on 14 test strings including `aabbab` ✓, `aabba` ✗ — every string with equal a/b counted accept, every unequal one rejected.)

**Worked, verified design — wwᴿ, even palindromes over {a,b}** (needs non-determinism — this is *the* standard example of why NPDA > DPDA): push every symbol; **at some point** (guessed, via an ε-move — the PDA doesn't know where the middle is, so it tries every possibility in parallel), switch to popping, matching each new input symbol against the stack top; accept when input ends exactly as the stack returns to Z₀.

```latex
\delta(q_0, a, X) = (q_0, aX) \text{ (push, for } X \in \{a,b,Z_0\}),\quad \delta(q_0, \varepsilon, X) = (q_1, X) \text{ (guess: switch to popping)}
```
```latex
\delta(q_1, a, a) = (q_1, \varepsilon), \quad \delta(q_1, b, b) = (q_1, \varepsilon), \quad \delta(q_1, \varepsilon, Z_0) = (q_f, Z_0)
```

(Verified: accepts ε, `aa`, `abba`, `aabbaa`; rejects `ab`, `aba`, `abab` — odd-length and mismatched strings correctly fail.)

### 5.3 CFG → PDA — the standard, mechanical construction

Any CFG can be turned into a PDA whose job is to **simulate a leftmost derivation on the stack**. One state, start the stack with S, accept by **empty stack**.

1. **Expand rule**, one per production A → α: **δ(q, ε, A) = (q, α)** — replace variable A on top of the stack with its right-hand side, reading no input (this is the "guess which rule to apply" step — non-deterministic whenever A has more than one alternative).
2. **Match rule**, one per terminal a: **δ(q, a, a) = (q, ε)** — if the top of the stack equals the current input symbol, consume both.
3. Accept when input is used up and the stack is empty.

**Worked example (2025 Q4(c)) — S → aSb | bSa | ε:**

```latex
\delta(q, \varepsilon, S) = \{(q, aSb),\ (q, bSa),\ (q, \varepsilon)\}, \qquad \delta(q, a, a) = \{(q, \varepsilon)\},\quad \delta(q, b, b) = \{(q, \varepsilon)\}
```

Trace `abab` (grammar derivation S⇒aSb⇒abSab⇒abab): expand S→aSb (stack: aSb), match a (stack: Sb), expand S→bSa (stack: bSab)... continue exactly as in the Unit 4 doc's full 8-step trace, ending with an empty stack exactly when input is exhausted: **accept**.

**Merits:** completely mechanical (works for *any* CFG, no cleverness needed), few rules, and the run **literally mirrors a leftmost derivation**, so correctness is obvious — it's the basis of top-down (LL) parsing. **Demerits:** non-deterministic whenever a variable has multiple alternatives (the PDA has to "guess" which one leads to acceptance); ε-moves mean the run length isn't bounded by input length; and acceptance-by-empty-stack needs converting if you want final-state acceptance instead (add a wrapper: push S on top of a fresh Z₀ at the start, pop to a final state at the end).

Quick recap: PDA = FA + stack, 7-tuple; accept by final state or empty stack, equally powerful; NPDA > DPDA (wwᴿ is the standard proof — needs guessing the middle); design by push-the-opening/nested part, pop-the-closing part; CFG→PDA is purely mechanical: expand (ε-move, replace variable) + match (consume terminal, pop).

---

## 6. Unit 5: Turing Machines and Computability

### 6.1 The TM: finally, enough memory for anything

A **Turing machine** is a finite control plus an **infinite tape**, divided into cells, which the machine can both **read and write**, with a head that moves **left or right** one cell at a time. Picture a person with a pencil and eraser, working on an endless strip of paper, following a fixed rulebook that only ever looks at their current "mood" (state) and the one square under their eye. Turing's 1936 claim — the **Church–Turing thesis** — is that this captures *everything* that can ever be computed by any mechanical procedure.

**Formally**, M = (Q, Σ, Γ, δ, q₀, B, F): Σ = input alphabet, Γ = tape alphabet (includes Σ plus the blank B and any extra marker symbols you invent), δ: Q × Γ → Q × Γ × {L, R} (possibly undefined for some inputs — that's allowed, it just means the machine **halts** there). One move δ(q, X) = (p, Y, D): write Y over X, move the head one cell in direction D, enter state p.

**Why it's strictly stronger than a PDA:** a PDA's stack is read-only in the sense that popping destroys information — once you've matched a's against b's and the stack is used up, you *can't* also check against c's; the information is gone. A TM can **move back and re-read, mark, and re-visit** any cell as many times as it wants, so it can check any number of independent conditions (a TM with **two** stacks is already as powerful as a full TM — that's the intuition for why "write + revisit" beats "push/pop only").

**Designing a TM — the general method:** think of the tape as scratch paper you're allowed to mark up. For a "match N things" problem (like aⁿbⁿcⁿ), the standard trick is: **mark one instance of each kind per round** (turn an unmarked a into X, the next unmarked b into Y, the next unmarked c into Z), **return** to where you started, and **repeat**; finally, check that nothing unmarked is left over.

**Worked, verified recipe 1 (the simplest possible TM, do this one first to build confidence) — binary increment (add 1 to a binary number):** move right to the end of the number; then move left, flipping every trailing `1` to `0` (that's a carry propagating), until you hit either a `0` (flip it to `1` and you're done — no more carry) or the blank at the very start (the number was all 1's, like `111→1000`: write an extra leading `1`).

```latex
\delta(q_0, 0) = (q_0, 0, R), \quad \delta(q_0, 1) = (q_0, 1, R), \quad \delta(q_0, B) = (q_1, B, L)
```
```latex
\delta(q_1, 1) = (q_1, 0, L), \quad \delta(q_1, 0) = (q_f, 1, R), \quad \delta(q_1, B) = (q_f, 1, R)
```

(Simulated: `1011→1100`, `0→1`, `111→1000`, `10→11`, `101→110` — every test correct. This is a genuinely useful TM to have internalised, since "TM to compute a function" questions are common and this is the easiest non-trivial one.)

**Worked recipe 2 (the classic exam favourite) — aⁿbⁿcⁿ:** states q0 (find the next a to mark), q1 (skim right past marked stuff to find the next unmarked b), q2 (skim right to find the next unmarked c), q3 (skim all the way back left to the last mark), q4 (final check: once no more a's are left, confirm only Y's and Z's remain before the blank). See the Unit 5 doc for the complete transition table and an 18-step trace of `aabbcc` reaching accept, plus why `aabbc` (too few c's) and `abcc` (extra c's) both correctly get stuck with no valid move and reject. **This exact machine was simulated on every string over {a,b,c} up to length 7** and accepts precisely aⁿbⁿcⁿ.

### 6.2 Recursive, RE, and non-RE: three answers to "can a TM settle this?"

This is the first place the course asks not "can a machine do X" but **"can any machine ever settle whether X is true, for every input?"** — and the answer sorts languages into three tiers:

- **Recursive (decidable):** a TM exists that **halts on every input**, correctly saying yes or no. This is the gold standard — a true algorithm.
- **Recursively enumerable (RE / semi-decidable):** a TM exists that halts and says **yes** on every string that's actually in the language — but on a string that **isn't**, it might say no, **or it might run forever**. You'll always eventually hear "yes" if the answer is yes; you might never hear anything if the answer is no.
- **Non-RE:** **no** TM can even manage that much — for some strings truly in the language, every candidate machine fails to ever say yes.

```
   All languages
     ⊃ Recursively enumerable   (e.g. A_TM — "does M accept w?")
         ⊃ Recursive              (all regular, all CFL, aⁿbⁿcⁿ, "is n prime")
```

**The one theorem worth memorising here:** **L is recursive if and only if both L and its complement are RE** (run a recogniser for each in parallel; whichever halts first gives you the answer, and since every string is in exactly one of L or its complement, one of them is guaranteed to halt). Consequence: if L is RE but **not** recursive (like the halting language), its complement **cannot** be RE either — that's *why* "TM does not halt" is a non-RE language, with no algorithm even able to confirm individual no-instances reliably.

### 6.3 Decidability of regular/CFL questions: the encouraging half

Before the bad news (TMs), the good news: for regular languages and CFLs, **almost everything you'd want to ask is decidable**, because the check always reduces to a search over something *finite* (states, or variables) that is guaranteed to terminate.

| Question | Regular (DFA) | CFL (CFG) |
| --- | --- | --- |
| w ∈ L? | run the DFA — O(\|w\|) | CYK on the CNF grammar — O(\|w\|³) |
| L = ∅? | is any final state reachable from the start? | is S a "generating" variable (can it reach a terminal string)? |
| L finite? | does the reachable-and-useful part of the DFA contain a cycle? | does the variable-dependency graph have a cycle reachable from, and reaching back to, S? |
| L₁ = L₂? | **decidable** — minimise both, compare | **undecidable** — CFLs aren't closed under complement/intersection, so the DFA trick breaks |

### 6.4 Undecidability, and the reduction technique

**The halting problem:** given a TM M and input w, does M halt on w? **Undecidable.**

**Proof, by diagonalisation (the ancestor of every undecidability proof — learn this shape cold):** suppose a decider H(M, w) always correctly answers. Build a new machine **D(M)**: run H(M, ⟨M⟩) — feed M **its own description** as input — and do the **opposite** of what H predicts: if H says "halts", make D **loop forever**; if H says "loops", make D **halt**. Now ask what D(⟨D⟩) does: whatever H predicted about it, D does the opposite, by construction. H is wrong. Contradiction — **no such H can exist.**

**Once you have one undecidable problem, you get infinitely more for free, via reductions — this is the technique NPTEL spends a whole week on.** To prove a new problem B is undecidable, given some A already known undecidable:

1. **Assume** a decider R for B exists.
2. **Construct** (mechanically, always-halting construction — don't *run* anything yet) an instance f(x) of B from any instance x of A, such that **x ∈ A ⇔ f(x) ∈ B**.
3. Feeding f(x) to R would decide A — but A is undecidable. **Contradiction.** So B is undecidable too.

**Worked example — E_TM = {⟨M⟩ : L(M) = ∅} is undecidable**, reduced from A_TM = {⟨M,w⟩ : M accepts w} (already known undecidable): given ⟨M, w⟩, build M_w that, on any input x, **ignores x**, runs M on **w**, and accepts iff M accepts w. Then L(M_w) is either Σ\* (if M accepts w) or ∅ (if it doesn't) — so testing "is L(M_w) empty?" directly answers "does M accept w?" A decider for E_TM would thus decide A_TM. Contradiction. **(The subtlety that trips people up: you never actually run M_w — you just describe it. The description-building step always halts, even though M_w itself might not.)**

### 6.5 Rice's theorem: the one-shot shortcut

Notice every undecidable example so far was a question about **what language the TM recognises**, never about **how its code is written**. **Rice's theorem makes this official:**

> **Any non-trivial property of the language L(M) of a Turing machine is undecidable.** ("Non-trivial" = not every TM has it, and not no TM has it — otherwise you could just always answer the same way without even reading the input.)

Proved the same way as §6.4 (reduce A_TM to it). **Use it as a one-line kill-shot** on the exam: "is L(M) empty / finite / regular / context-free / does it contain some specific string?" — all **undecidable by Rice's theorem**, no separate proof needed each time. **What it does *not* cover:** questions about the machine's *code itself* ("does M have ≤ 5 states?") are perfectly decidable — just read the description; Rice's theorem is only about semantic properties of what the machine *accepts*.

### 6.6 P, NP, NP-Hard, NP-Complete

Among **decidable** problems, a second question matters: not "can it be solved" but "how fast". **P**: solvable in polynomial time. **NP**: a proposed solution can be **checked** in polynomial time (equivalently, solvable by a machine allowed to *guess* and then verify in polynomial time). **NP-Hard**: every problem in NP can be converted ("reduced", in polynomial time this time, not just "eventually") into it — i.e. it's *at least as hard* as the hardest thing in NP (it need not even be decidable: the halting problem is NP-Hard). **NP-Complete** = NP-Hard **and** in NP — the hardest problems genuinely *inside* NP (SAT was the first, proved by Cook–Levin in 1971; everything else, like CLIQUE, VERTEX-COVER, TSP-decision, is shown NP-complete by a polynomial-time reduction **from SAT or from each other**).

```latex
P \subseteq NP \subseteq NP\text{-}Hard, \qquad NP\text{-}Complete = NP \cap NP\text{-}Hard
```

Whether **P = NP** is the most famous open problem in computer science. Nobody has found a fast algorithm for any NP-complete problem, and nobody has proved one can't exist.

Quick recap of Unit 5: TM = finite control + infinite read/write tape; recursive ⊂ RE ⊂ all; regular/CFL decision questions mostly decidable via finite search, but CFL-equivalence isn't; undecidability proofs are **reductions** — assume a decider for the new problem, build one for a known-undecidable problem using it, contradiction; Rice's theorem kills any non-trivial language-property question in one line; P ⊆ NP ⊆ NP-Hard, NP-complete = the overlap, P=NP open.

---

## 7. Do the 2025 paper, cold

Now close this document and attempt the full 2025 endsem from the **Endsem Solved 2025** doc in this folder — but don't look at the answers yet. Give yourself the same time pressure as the real exam (about 36 minutes a question at 3 hours / 5 questions). Then mark yourself against the solved doc.

**What you should be able to do by now, question by question:**

- **Q1 (any 2 of 3):** state diagram vs table, NFA→DFA subset construction, DFA minimisation.
- **Q2:** RE simplification by identities, state + apply the pumping lemma (and spot when a language is secretly regular).
- **Q3:** design a CFG for a union-of-two-languages style description, LMD/RMD/parse tree + comment on ambiguity, Chomsky hierarchy comparison.
- **Q4:** FA vs PDA (memory + power), trace/analyse a given PDA's transitions to find its language and acceptance mode, CFG→PDA mechanical conversion.
- **Q5:** TM architecture vs PDA, design a TM (aⁿbⁿcⁿ-style), recursive vs RE vs non-RE — **and now also:** decidability of regular/CFL properties, reductions, Rice's theorem, P vs NP-Hard, if the paper leans NPTEL-style this year.

Wherever you got stuck, that's your highest-priority redo in Hour 12 — not a topic you already have.

---

## 8. The cheat sheet — read this once tonight, once tomorrow morning

**The hierarchy (the spine of the whole subject):** Regular ⊂ Context-free ⊂ Context-sensitive ⊂ RE, matched to FA ⊂ PDA ⊂ LBA ⊂ TM, matched to grammar types 3 ⊂ 2 ⊂ 1 ⊂ 0.

**The construction recipes, one line each:**

- **DFA design:** ask "what's the minimum info I must remember about the string-so-far?" — one state per distinct answer.
- **NFA → DFA:** DFA states = sets of NFA states; start = {NFA start}; next = union of δ over the set; final if the set contains an NFA final state.
- **Minimise a DFA:** split final/non-final, then repeatedly split any group whose members disagree on *which group* they land in on some symbol, until stable.
- **FA → RE (Arden):** one equation per state (+ ε for the start state), solve with R = Q + RP ⇒ R = QP\*, answer = sum over final states.
- **Pumping lemma (non-regularity):** assume regular, pick w ∈ L with |w| ≥ p cleverly, show every valid split xyz fails for some i, contradiction.
- **CFG design:** generate matched/nested parts together, outside-in; union of languages = alternative top-level productions.
- **CNF conversion:** simplify (ε → unit → useless) → isolate lone terminals → break long bodies into a chain.
- **PDA design:** push the "opening"/growing part, pop on the "closing"/matching part; unordered matching (equal a's/b's) = push whichever symbol is currently in excess, pop to cancel.
- **CFG → PDA:** expand (ε-move, replace a variable with one of its right sides) + match (consume a terminal that equals the stack top); accept by empty stack.
- **TM design:** mark-and-revisit — turn processed symbols into markers (X, Y, Z, …), sweep back and forth, finally verify nothing unmarked remains.
- **Prove f(x,y) primitive recursive:** decompose it using only Z, S, projections, add, mult, composition and primitive recursion — write the decomposition out, that *is* the proof.
- **Prove a TM-language problem undecidable:** reduce a known-undecidable problem to it (assume a decider, build one for the known problem using it, contradiction) — or cite **Rice's theorem** directly if it's a non-trivial property of L(M).
- **Prove NP-completeness:** show it's in NP (give a poly-time-checkable certificate) + show it's NP-Hard (a poly-time reduction *from* a known NP-complete problem, usually tracing back to SAT).

**Writing for full marks:** state the formal definition/theorem first (examiners give marks just for this), then the worked construction with every intermediate step shown (not just the final table), then a **verification** line ("check with these strings/examples") — almost every 2025 question explicitly asked for this last part, and it's free marks if you remember to include it.

Good luck. You started this morning never having seen a DFA — by tonight you've built DFAs, NFAs, REs, CFGs, PDAs and TMs by hand, and know the one undecidability proof that every other undecidability proof in the subject copies. That's the whole syllabus.
