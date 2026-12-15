# Automata Theory Endsem 2025, Explained Simply

**Paper:** B.Tech Computer Engineering, Semester V, 3 hours. There are 5 questions with 3 parts each; you attempt **any two parts** of every question, and each part is worth 4.5 marks.

**How each answer is laid out:**

- **In plain words:** what the question is really asking.
- **The idea:** the one trick that solves it.
- **Write this:** the full answer, as you would write it in the exam.
- **Remember:** one line to keep in your head.

At the end of every question there's a box called **Also comes often**. It lists the questions on the same topic from the 2022 and 2024 papers, with short solutions. Those are your most likely questions this year.

**The examiner's favourite instruction is "verify your answer using suitable strings".** That means: take 2 or 3 small strings and run them through your machine or grammar, showing that the right ones are accepted and the wrong ones rejected. Always do it. It's easy marks.

---

## Question 1: Finite Automata

### Q1(a)

> Explain the role of state diagrams and state tables in representing finite automata. How does each representation help in understanding the behaviour of the automaton?

**In plain words:** a finite automaton can be drawn as a picture (diagram) or written as a table. Explain both and say what each is good for.

**The idea:** they show the same machine. The picture is easy to *understand*; the table is easy to *calculate with*.

**Write this:**

A finite automaton is M = (Q, Σ, δ, q₀, F):

- Q is the set of states;
- Σ is the input alphabet;
- δ is the transition function (which state to go to on each symbol);
- q₀ is the start state;
- F is the set of final states.

State diagrams and state tables are **two ways of writing the same δ**.

**State diagram:** a graph.

- Each state is a circle.
- Each move δ(p, a) = q is an arrow from p to q labelled a.
- The start state has an arrow coming in from nowhere.
- Final states are drawn as double circles.

Example: a DFA over {0, 1} that accepts strings **ending in 1**.

<img alt="DFA for strings ending in 1" src="images/at-dfa-ends1.svg" style="width:45%">

*How it helps:* you can see the behaviour at a glance. You can trace any string by following the arrows, and you can spot loops, dead states and unreachable states. It's best for designing a machine and understanding it.

**State table:** one row per state and one column per input symbol. Each cell holds the next state; → marks the start state and \* marks final states.

| State | 0 | 1 |
| --- | --- | --- |
| → q0 | q0 | q1 |
| \* q1 | q0 | q1 |

*How it helps:* it is complete and exact.

- You can check that every state has a move for every symbol (which a DFA needs).
- You can run strings mechanically.
- It is the form used by the algorithms (NFA to DFA, minimisation) and by programs (a 2-D array).

| State diagram | State table |
| --- | --- |
| Picture | Table |
| Shows paths and loops clearly | Shows every move exactly |
| Good for design and small machines | Good for algorithms and big machines |
| Gets messy with many states | Harder to "see" the pattern |

**Remember:** same machine, two views. The diagram is for understanding, the table is for computing.

### Q1(b)

> NFA with states {q0, q1, q2}, alphabet {0, 1}: δ(q0, 0) = {q0, q1}, δ(q0, 1) = {q0}, δ(q1, 1) = {q2}, δ(q2, 0) = {q2, q1}; q0 initial, q2 final. Convert it to its equivalent DFA and give the state table.

**In plain words:** an NFA can be in several states at once (one symbol can lead to two states). Make a normal DFA that does the same job.

**The idea (subset construction):** each DFA state is a **set** of NFA states, meaning "the NFA could be in any of these right now". Start with {q0}. For each set and each symbol, collect everywhere the members can go.

<img alt="NFA from the 2025 paper" src="images/at-nfa-2025.svg" style="width:55%">

**Write this:**

**Step 1: the NFA table** (∅ means no move).

| State | 0 | 1 |
| --- | --- | --- |
| → q0 | {q0, q1} | {q0} |
| q1 | ∅ | {q2} |
| \* q2 | {q1, q2} | ∅ |

**Step 2: build the DFA states one by one, starting from [q0].**

| DFA state | on 0 | on 1 |
| --- | --- | --- |
| [q0] | {q0, q1} → **[q0, q1]** new | {q0} → [q0] |
| [q0, q1] | {q0, q1} ∪ ∅ = [q0, q1] | {q0} ∪ {q2} → **[q0, q2]** new |
| [q0, q2] | {q0, q1} ∪ {q1, q2} → **[q0, q1, q2]** new | {q0} ∪ ∅ = [q0] |
| [q0, q1, q2] | {q0, q1} ∪ ∅ ∪ {q1, q2} = [q0, q1, q2] | {q0} ∪ {q2} ∪ ∅ = [q0, q2] |

No new state appeared in the last row, so stop.

**Step 3: final states** are the DFA states whose set **contains q2**: [q0, q2] and [q0, q1, q2].

**Step 4: the DFA state table.** Rename A = [q0], B = [q0, q1], C = [q0, q2], D = [q0, q1, q2].

| State | 0 | 1 |
| --- | --- | --- |
| → A | B | A |
| B | B | C |
| \* C | D | A |
| \* D | D | C |

<img alt="Equivalent DFA" src="images/at-dfa-2025.svg" style="width:72%">

**Verify:**

| String | DFA run | Result | Why (NFA) |
| --- | --- | --- | --- |
| 01 | A → B → C | accept | q0 → q1 → q2 |
| 010 | A → B → C → D | accept | q0 → q1 → q2 → q2 |
| 011 | A → B → C → A | reject | the path in q2 dies on 1 |
| 1 | A → A | reject | only q0 reachable |

**Remember:** DFA state = set of NFA states. A set is final if it contains an NFA final state.

### Q1(c)

> Minimise the DFA over {0, 1}: A (0→B, 1→C), B (0→A, 1→D), C (0→E, 1→F, final), D (0→E, 1→F), E (0→E, 1→F, final), F (0→F, 1→F), start A. Verify your answer using suitable strings.

**In plain words:** some states behave exactly alike. Find them and merge them to get the smallest DFA.

**The idea (partition method):** first split the states into final and non-final. Then keep splitting any group whose members go to *different* groups on some symbol. When nothing splits any more, each group becomes one state.

**Write this:**

**Step 1: reachability.** From A we reach B and C; from B, D; from C, E and F. All six states are reachable, so none are removed.

**Step 2: P₀ (final vs non-final):** G1 = {C, E}, G2 = {A, B, D, F}.

**Step 3: P₁.** For each state, look at which group it goes to on 0 and on 1:

| State | on 0 | on 1 |
| --- | --- | --- |
| C | E → G1 | F → G2 |
| E | E → G1 | F → G2 |
| A | B → G2 | C → **G1** |
| B | A → G2 | D → G2 |
| D | E → **G1** | F → G2 |
| F | F → G2 | F → G2 |

C and E match, so they stay together. In G2: A has the pattern (G2, G1), D has (G1, G2), and B and F both have (G2, G2).

P₁ = {C, E} {A} {D} {B, F}

**Step 4: P₂.** Check B and F again using P₁: B on 0 goes to A, but F on 0 goes to F. Those are different groups, so **split B and F**. C and E still match (0 → {C, E}, 1 → F).

P₂ = {C, E} {A} {B} {D} {F}

**Step 5: P₃.** Only {C, E} could still split, and C and E still go to the same places. Nothing changes, so **stop**.

**Minimised DFA:** 5 states, with C and E merged into CE.

| State | 0 | 1 |
| --- | --- | --- |
| → A | B | CE |
| B | A | D |
| \* CE | CE | F |
| D | CE | F |
| F | F | F |

<img alt="Minimised DFA" src="images/at-min-dfa-2025.svg" style="width:66%">

F is a **dead state**: once the machine is there it can never accept.

**Verify** (the original and minimised DFAs give the same answers):

| String | Original | Minimised | Result |
| --- | --- | --- | --- |
| 1 | A → C | A → CE | accept |
| 10 | A → C → E | A → CE → CE | accept |
| 11 | A → C → F | A → CE → F | reject |
| 010 | A → B → D → E | A → B → D → CE | accept |
| 011 | A → B → D → F | A → B → D → F | reject |

**Remember:** split final from non-final, keep splitting, merge what never splits. Here only C ≡ E.

> **Also comes often (Question 1)**
>
> - **"Mathematical definition of FA + structure with a block diagram"** (2022 Q1(a), 2024 Q1(a)). Answer: the 5-tuple above, plus a block diagram of an input tape → read head → finite control (state) → accept or reject. A DFA has exactly one move per symbol, an NFA can have several.
> - **"Minimise with the Matrix Method only"** (2022 Q1(c), 2024 Q1(c)). This is the same job done with a table of state pairs:
>   1. Draw a triangle table with one cell per pair of states.
>   2. Mark every (final, non-final) pair.
>   3. Then, for each unmarked pair (p, q) and each symbol, if (δ(p, a), δ(q, a)) is already marked, mark (p, q). Repeat until no new marks appear.
>   4. The unmarked pairs are equivalent; merge them.
>
>   On the 2025 DFA only (C, E) stays unmarked, so it gives the same answer.
>
> - **"Design a DFA for a regular expression"** (2022 Q1(b), 2024 Q1(b)). First say in words what strings the RE describes, then draw the DFA, then verify with 2 accepted and 1 rejected string. For example, ((1+0)\*0) + 0 means "ends in 0", which needs 2 states: the last symbol was 0 (final) or it wasn't.

---

## Question 2: Regular Expressions and the Pumping Lemma

### Q2(a)

> Simplify the regular expression ((a+b)\*a(a+b)\*) + ((a+b)\*b(a+b)\*) using regular expression identities.

**In plain words:** make this long expression short, using the standard RE rules.

**The idea:**

- (a+b)\*a(a+b)\* means "contains at least one a".
- (a+b)\*b(a+b)\* means "contains at least one b".
- Joined together: "contains at least one letter", which is every string except the empty one.

**Write this:** let R = (a + b). The expression is R\*aR\* + R\*bR\*.

| Step | Expression | Rule used |
| --- | --- | --- |
| 1 | R\*aR\* + R\*bR\* | given |
| 2 | R\*(a + b)R\* | distributive law (take R\* out on both sides) |
| 3 | R\*RR\* | a + b = R |
| 4 | RR\*R\* | R\*R = RR\* |
| 5 | RR\* | R\*R\* = R\* |
| 6 | R⁺ | RR\* = R⁺ |

**Answer: (a + b)⁺ = (a + b)(a + b)\*,** which is every non-empty string over {a, b}.

**Check by meaning:** "has an a" or "has a b" is the same as "has at least one symbol". ✓

**Remember:** translate each part into words first, then use the identities to reach that answer.

### Q2(b)

> State and define the Pumping Lemma for regular languages. Also evaluate its effectiveness and limitations in proving non-regularity of languages.

**In plain words:** write the lemma, show how it is used, and say what it can and can't do.

**The idea:** a DFA has only p states. If it reads a string longer than p, it must visit some state twice, which means there is a **loop**. You can go round a loop any number of times (or skip it), and the DFA still accepts. That loop is the "y" that gets pumped.

<img alt="Pumping lemma picture" src="images/at-pumping.svg" style="width:62%">

**Write this:**

**Statement:** if L is regular, there is a constant p ≥ 1 (the pumping length) such that **every** string w ∈ L with |w| ≥ p can be split as w = xyz where:

1. |y| ≥ 1 (the loop is not empty),
2. |xy| ≤ p (the loop is within the first p symbols),
3. xyⁱz ∈ L for every i ≥ 0 (going round the loop any number of times stays in L).

**How to use it to prove a language is not regular (by contradiction):**

1. Assume L is regular, with pumping length p.
2. Choose a string w ∈ L with |w| ≥ p.
3. Show that **every** allowed split xyz can be pumped out of L for some i.
4. That contradicts the lemma, so L is not regular.

**Example: L = {aⁿbⁿ : n ≥ 0}.** Take w = aᵖbᵖ. Since |xy| ≤ p, y contains only a's: y = aᵏ with k ≥ 1. Then xy²z = aᵖ⁺ᵏbᵖ has more a's than b's, so it is not in L. That is a contradiction, so L is **not regular**.

**Effectiveness:**

- simple and mechanical, and works for the classic non-regular languages: aⁿbⁿ, palindromes, ww, aⁿ²;
- shows exactly what an FA lacks: unbounded counting with finite memory;
- needs no automaton to be built, just one well-chosen string.

**Limitations:**

- It is only a **necessary** condition, not a sufficient one. Every regular language satisfies it, but **some non-regular languages satisfy it too**. So it **can never prove that a language is regular**.
- Success depends on choosing the right string; a bad choice proves nothing.
- You must handle **every** possible split, which can take many cases.
- Stronger tools: the Myhill–Nerode theorem and closure properties.

**Remember:** long string → repeated state → loop → pump it. It is only for proving NOT regular.

### Q2(c)

> Apply the pumping lemma to analyse the regularity of L = {w ∈ {a, b}\* | w contains an equal number of occurrences of the substrings "ab" and "ba"}.

**In plain words:** is this language regular or not? The examiner hopes you will blindly "prove" it non-regular. **Don't.** It is regular.

**The idea:** read a string left to right. Each change from a to b creates one "ab"; each change from b to a creates one "ba". These changes **alternate**, so the two counts are either equal or differ by 1.

- They are **equal** when the string **starts and ends with the same letter**: abba has ab: 1, ba: 1 ✓; aba has 1 and 1 ✓.
- They differ when the first and last letters differ: ab has ab: 1, ba: 0 ✗.

**Write this:**

**Observation:** switches between a and b alternate (a→b, b→a, a→b, …), so #ab and #ba differ by at most 1. They are equal exactly when the first and last symbols are the same, or when the string has length 0 or 1. So:

**L = ε + a + b + a(a+b)\*a + b(a+b)\*b**

This is a regular expression, so **L is regular**.

**Applying the pumping lemma:** take p = 5, the number of states of the DFA below. For any w ∈ L with |w| ≥ 5, choose x = the first symbol, y = the second symbol and z = the rest. Then |xy| = 2 ≤ p and |y| = 1. Pumping y up or down never changes the first or the last symbol, so xyⁱz still starts and ends with the same letter and stays in L for every i. **The lemma is satisfied, so it cannot show non-regularity.** That is consistent with L being regular. (The lemma by itself can't prove regularity; the DFA does.)

**DFA proving regularity** (it remembers the first letter and the latest letter):

| State | Meaning | a | b | Final |
| --- | --- | --- | --- | --- |
| → q0 | empty so far | qa | qb | yes |
| qa | started a, last a | qa | qa′ | yes |
| qa′ | started a, last b | qa | qa′ | no |
| qb | started b, last b | qb′ | qb | yes |
| qb′ | started b, last a | qb′ | qb | no |

**Verify:**

- abba: q0 → qa → qa′ → qa′ → qa, **accept** (ab = ba = 1).
- abab: ends in qa′, **reject** (2 vs 1).
- baab: ends in qb, **accept**.

**Remember:** "equal ab and ba" means "same first and last letter". It's regular, and that's the trap.

> **Also comes often (Question 2)**
>
> - **"Write the RE for…"** (2022 Q2(a), 2024 Q2(a)):
>   - even number of 0s: **1\*(01\*01\*)\***
>   - number of 1s a multiple of 3: **0\*(10\*10\*10\*)\***
>   - 0s in multiples of 3: **1\*(01\*01\*01\*)\***
>   - not containing 10: **0\*1\***
>
>   Give the reason in words: "each 0 is paired, 1s can appear anywhere".
>
> - **"State and prove Arden's theorem, and use it to get the RE of an automaton"** (2022 Q2(b), 2024 Q2(b); asked in both years).
>   - *Statement:* if P and Q are REs and P does not contain ε, then R = Q + RP has the unique solution **R = QP\***.
>   - *Proof:* put R = QP\* into the right side: Q + QP\*P = Q(ε + P\*P) = QP\*, so it is a solution. For uniqueness, keep substituting R = Q + RP into itself to get R = Q(ε + P + … + Pᵏ) + RPᵏ⁺¹. Since P has no ε, every string in RPᵏ⁺¹ is longer than k, so for a string of length k it must come from the Q(…) part. Hence R = QP\* and nothing else.
>   - *Use:* write one equation per state (state = Σ source · symbol over incoming arrows, + ε for the start state), solve with the rule, and add up the final states.
>   - *Example:* q1 = ε + q2 b and q2 = q1 a give q1 = ε + q1 ab, so q1 = (ab)\* and **q2 = (ab)\*a**.
> - **"Pumping lemma on aⁿbᵐ with n > m"** (2024 Q2(c)). Take w = aᵖ⁺¹bᵖ. Then y = aᵏ, and pumping **down** (i = 0) gives aᵖ⁺¹⁻ᵏbᵖ with p + 1 − k ≤ p, so n > m fails. **Not regular.**

---

## Question 3: Context-Free Grammars

### Q3(a)

> Design a context-free grammar for L = {aⁿbᵐ | n ≥ 1, m ≥ 1, n = m or n = 2m}. Verify your answer using suitable sentences.

**In plain words:** write rules that produce a's followed by b's, where either the counts are equal or there are twice as many a's.

**The idea:** "or" means **two separate grammars joined at S**. To keep counts matched, add the a's and b's **in the same step**, from the outside in.

**Write this:** L = L₁ ∪ L₂, where L₁ = {aⁿbⁿ : n ≥ 1} and L₂ = {a²ᵐbᵐ : m ≥ 1}.

```
S → A | B
A → aAb | ab        (one a with each b: n = m)
B → aaBb | aab      (two a's with each b: n = 2m)
```

G = ({S, A, B}, {a, b}, P, S).

**Verify:**

| Sentence | n, m | Derivation |
| --- | --- | --- |
| ab | 1, 1 | S ⇒ A ⇒ ab |
| aabb | 2, 2 | S ⇒ A ⇒ aAb ⇒ aabb |
| aab | 2, 1 | S ⇒ B ⇒ aab |
| aaaabb | 4, 2 | S ⇒ B ⇒ aaBb ⇒ aaaabb |

Strings **not** generated: abb (n = 1, m = 2), aaab (n = 3, m = 1), ε. All of these are correctly outside L.

**Remember:** "or" means S → S₁ | S₂. Matched counts mean putting the letters on both sides in the same rule.

### Q3(b)

> S → NP VP, NP → Det N, VP → V NP, Det → the, N → man | telescope, V → saw. Give the LMD, RMD and derivation tree for "the man saw the telescope", and comment on ambiguity.

**In plain words:** derive the sentence twice: once always replacing the **leftmost** variable (LMD), once always replacing the **rightmost** (RMD). Draw the tree. Then say whether any sentence has two different trees.

**Write this:**

**Leftmost derivation (LMD):**

```
S ⇒ NP VP ⇒ Det N VP ⇒ the N VP ⇒ the man VP ⇒ the man V NP
  ⇒ the man saw NP ⇒ the man saw Det N ⇒ the man saw the N
  ⇒ the man saw the telescope
```

**Rightmost derivation (RMD):**

```
S ⇒ NP VP ⇒ NP V NP ⇒ NP V Det N ⇒ NP V Det telescope
  ⇒ NP V the telescope ⇒ NP saw the telescope
  ⇒ Det N saw the telescope ⇒ Det man saw the telescope
  ⇒ the man saw the telescope
```

**Derivation (parse) tree:**

<img alt="Parse tree" src="images/at-parse-tree.svg" style="width:62%">

**Ambiguity:**

- A grammar is ambiguous if some string has **two different parse trees** (or two different LMDs).
- Here the LMD and RMD build the **same tree**, just in a different order. S, NP and VP each have only one rule, and for N and V only the option matching the next word can be used.
- So every sentence has exactly one tree, and the **grammar is unambiguous**. It generates only 4 sentences: (the man / the telescope) saw (the man / the telescope).
- Ambiguity would appear if we added prepositional phrases (NP → NP PP, VP → VP PP). Then "the man saw the man with the telescope" gets two trees, depending on who has the telescope.

**Remember:** LMD and RMD differing is normal. Ambiguity means two **trees** for the same string.

### Q3(c)

> Compare and contrast the computational power and grammar restrictions of the four Chomsky language types.

**In plain words:** the four types of grammar, how strict their rules are, and which machine handles each.

**The idea:** fewer restrictions on the rules means more languages, which needs a stronger machine.

<img alt="Chomsky hierarchy" src="images/at-chomsky.svg" style="width:78%">

**Write this:**

**Type 3 ⊂ Type 2 ⊂ Type 1 ⊂ Type 0**

| Type | Grammar | Rule restriction | Machine | Example |
| --- | --- | --- | --- | --- |
| 0 | Unrestricted | α → β, no restriction (α has a variable) | Turing machine | halting-problem languages |
| 1 | Context-sensitive | α → β with \|α\| ≤ \|β\| (a variable is replaced only in a given context) | Linear bounded automaton | aⁿbⁿcⁿ |
| 2 | Context-free | A → γ (one variable on the left) | Pushdown automaton | aⁿbⁿ, balanced brackets |
| 3 | Regular | A → aB or A → a | Finite automaton | a\*b\*, strings ending in 01 |

**Computational power:**

- **Type 3 / FA:** finite memory (the state) only, so it can't count without limit. It can't do aⁿbⁿ.
- **Type 2 / PDA:** adds a stack, so it can match one pair of counts (aⁿbⁿ). It can't match two (aⁿbⁿcⁿ).
- **Type 1 / LBA:** a read/write tape as long as the input, so it can do aⁿbⁿcⁿ. Membership is still decidable.
- **Type 0 / TM:** an unlimited tape, the most powerful model (Church–Turing thesis). It may never halt, so membership can be undecidable.

**Remember:** 3-2-1-0 = FA, PDA, LBA, TM. Each one strictly contains the one before.

> **Also comes often (Question 3)**
>
> - **"Explain ambiguity with an example + the Chomsky classification"** (2022 Q3(a)); **"relation between language, grammar and automata"** (2024 Q3(b)).
>   - Use E → E + E | E \* E | id: the string id + id \* id has two trees, so the grammar is ambiguous.
>   - A grammar **generates** a language, an automaton **accepts** it, and each Chomsky type pairs a grammar with a machine (the table above).
>
>   <img alt="Two parse trees for id + id * id" src="images/at-ambiguity.svg" style="width:66%">
>
> - **"CFG for aⁿbᵐ, m ≥ n ≥ 0"** (2024 Q3(a)): **S → aSb | B, B → bB | ε**. The first rule matches a's with b's; B adds extra b's.
> - **"Simplify the CFG" / "Convert to CNF"** (2022 Q3(c), 2024 Q3(c); asked in both years).
>   - **Simplify** in this order:
>     1. remove ε-rules (find the nullable variables, add copies of rules without them);
>     2. remove unit rules A → B (give A all of B's rules);
>     3. remove useless symbols (first the ones that never reach a terminal string, then the unreachable ones).
>   - **CNF** means every rule is A → BC or A → a:
>     1. simplify first;
>     2. replace terminals inside long rules by new variables Cₐ → a;
>     3. break long rules into pairs.
>   - Example: S → aSb | ab becomes **S → AX | AB, X → SB, A → a, B → b**.
>   - Name every step and its rule as you go; marks are given per step.

---

## Question 4: Pushdown Automata

### Q4(a)

> Using a labelled block diagram, explain the differences between FA and PDA in terms of memory and recognition power. Also describe how the stack helps recognise non-regular languages, with an example.

**In plain words:** draw both machines, compare them, and show how the stack lets a PDA count.

**The idea:** a PDA is an FA **plus a stack** (a pile of plates: you can only add or remove at the top). The stack can grow without limit, so a PDA can count.

<img alt="FA vs PDA block diagram" src="images/at-fa-vs-pda.svg" style="width:85%">

**Write this:**

| Basis | Finite automaton | Pushdown automaton |
| --- | --- | --- |
| Parts | input tape, read head, finite control | the same **plus a stack** |
| Memory | only the current state (finite) | state + unlimited stack (only the top is visible) |
| Tuple | (Q, Σ, δ, q₀, F) | (Q, Σ, Γ, δ, q₀, Z₀, F): adds the stack alphabet Γ and the start symbol Z₀ |
| A move depends on | state, input | state, input (or ε), **top of the stack** |
| Languages | regular | context-free (strictly more) |
| Determinism | DFA = NFA | DPDA weaker than NPDA |

**How the stack helps:** L = {aⁿbⁿ : n ≥ 1} is not regular. A machine must remember n, which can be any size, and an FA has only finitely many states. A PDA uses the stack as a counter:

1. For each a, **push** an a.
2. For each b, **pop** an a.
3. If the input ends exactly when only Z₀ is left, the counts matched: **accept**.

Trace for aabb: (q0, aabb, Z₀) ⊢ (q0, abb, aZ₀) ⊢ (q0, bb, aaZ₀) ⊢ (q1, b, aZ₀) ⊢ (q1, ε, Z₀) ⊢ (qf, ε, Z₀): **accept**.

For aab, an a is left on the stack, so it is rejected. Last-in-first-out is exactly the shape of nesting, like brackets.

**Remember:** FA = no memory except the state. PDA = state + stack, so it can count one thing.

### Q4(b)

> δ(q0, a, Z₀) = (q0, aZ₀); δ(q0, a, a) = (q0, aa); δ(q0, b, a) = (q1, ε); δ(q1, b, a) = (q1, ε); δ(q1, ε, Z₀) = (qf, Z₀). Find the language and the acceptance mode.

**In plain words:** read each move, work out what the machine is doing, then say what strings it accepts. Also say whether it accepts by reaching a final state or by emptying its stack.

**How to read a move:** δ(state, input, top of stack) = (new state, what replaces the top). For example, (q0, aZ₀) means "push a on top of Z₀", and ε means "pop".

**Write this:**

| Move | Meaning |
| --- | --- |
| δ(q0, a, Z₀) = (q0, aZ₀) | first a: push a |
| δ(q0, a, a) = (q0, aa) | more a's: push a |
| δ(q0, b, a) = (q1, ε) | first b: pop an a, move to q1 (no more a's allowed) |
| δ(q1, b, a) = (q1, ε) | more b's: pop an a |
| δ(q1, ε, Z₀) = (qf, Z₀) | only Z₀ left: go to qf, **Z₀ stays** |

**Language: L = {aⁿbⁿ : n ≥ 1}.**

**Acceptance: by final state.** The machine reaches qf but Z₀ is never popped, so the stack never becomes empty.

**Traces:**

- aabb: (q0, aabb, Z₀) ⊢ (q0, abb, aZ₀) ⊢ (q0, bb, aaZ₀) ⊢ (q1, b, aZ₀) ⊢ (q1, ε, Z₀) ⊢ (qf, ε, Z₀). **Accept.**
- aab: stuck at (q1, ε, aZ₀), not in qf. **Reject.**
- abb: reaches (qf, b, Z₀) with a b still unread, and qf has no moves. **Reject.**
- ε or ba: there is no first move. **Reject.**

(For empty-stack acceptance, the last move would be δ(q1, ε, Z₀) = (q1, ε).)

**Remember:** if Z₀ stays and the machine goes to qf, it accepts by final state. If Z₀ gets popped, it accepts by empty stack.

### Q4(c)

> Convert the CFG S → aSb | bSa | ε into an equivalent PDA, showing all steps of the standard algorithm. Highlight merits and demerits of this method for this CFG.

**In plain words:** there's a fixed recipe that turns any grammar into a PDA. Apply it, trace one string, and list the pros and cons.

**The idea:** the stack holds the part of the derivation that still has to be matched. If a **variable** is on top, replace it by one of its rules (**expand**). If a **letter** is on top, it must match the next input letter (**match**, then pop).

**Write this:** the PDA is M = ({q}, {a, b}, {S, a, b}, δ, q, S, ∅), with S as the starting stack symbol and acceptance by **empty stack**.

**Step 1: expand rules** (one per production of S):

- δ(q, ε, S) = {(q, aSb), (q, bSa), (q, ε)}

**Step 2: match rules** (one per terminal):

- δ(q, a, a) = (q, ε)
- δ(q, b, b) = (q, ε)

(For final-state acceptance, add δ(p, ε, Z₀) = (q, SZ₀) to start and δ(q, ε, Z₀) = (f, Z₀) to finish.)

<img alt="PDA built from the CFG" src="images/at-pda-cfg.svg" style="width:48%">

**Trace for abab** (derivation S ⇒ aSb ⇒ abSab ⇒ abab):

| Step | (state, input left, stack) | Rule |
| --- | --- | --- |
| 0 | (q, abab, S) | start |
| 1 | (q, abab, aSb) | expand S → aSb |
| 2 | (q, bab, Sb) | match a |
| 3 | (q, bab, bSab) | expand S → bSa |
| 4 | (q, ab, Sab) | match b |
| 5 | (q, ab, ab) | expand S → ε |
| 6 | (q, b, b) | match a |
| 7 | (q, ε, ε) | match b, stack empty: **accept** |

**Merits:**

- mechanical, and works for every CFG;
- needs only one state and 5 moves here;
- each run follows a leftmost derivation, so it is clearly correct (this is the basis of top-down parsing).

**Demerits for this CFG:**

- **non-deterministic:** with S on top there are 3 choices, so the PDA must guess. In the trace it had to pick S → ε at exactly step 5;
- the ε-moves read no input;
- empty-stack acceptance needs extra moves if final-state acceptance is wanted;
- left-recursive grammars (A → Aa) would make it loop.

**Remember:** variable on top → expand; letter on top → match and pop.

> **Also comes often (Question 4)**
>
> - **"Mathematically define a PDA"** (2022 Q4(a), 2024 Q4(a)). M = (Q, Σ, Γ, δ, q₀, Z₀, F) with δ: Q × (Σ ∪ {ε}) × Γ → finite subsets of Q × Γ\*. A **configuration** (instantaneous description) is (state, remaining input, stack), and one move is written ⊢, as in the traces above.
> - **"PDA for equal numbers of a's and b's"** (2022 Q4(a)). Keep the surplus letter on the stack:
>   - δ(q, a, Z₀) = (q, aZ₀) and δ(q, b, Z₀) = (q, bZ₀)
>   - δ(q, a, a) = (q, aa) and δ(q, b, b) = (q, bb)
>   - δ(q, a, b) = (q, ε) and δ(q, b, a) = (q, ε)
>   - δ(q, ε, Z₀) = (qf, Z₀)
>
>   Verify with abba (accept) and aab (reject).
>
> - **"Convert a CFG to PDA, with advantages and disadvantages"** (2022 Q4(c), 2024 Q4(c)). This is exactly Q4(c) above: the same two steps for any grammar. 2024 also asked to check a string "using the tabular approach", which means a trace table like the abab one.
> - **"DPDA for strings not containing 1001"** (2022 Q4(b)). That language is regular, so build its DFA (states for how much of 1001 has been seen) and leave the stack untouched in every move.

---

## Question 5: Turing Machines and Computability

### Q5(a)

> Explain the architecture, components and salient features of a Turing Machine. Analyse how it differs from a PDA in computational power.

**In plain words:** describe what a TM is made of, list its features, and say why it is stronger than a PDA.

<img alt="Turing machine architecture" src="images/at-tm-arch.svg" style="width:60%">

**Write this:**

**Architecture:**

- an **infinite tape** divided into cells, holding the input with blanks B after it;
- a **read/write head** that moves one cell left or right per step;
- a **finite control** that holds the current state.

**Formal definition:** M = (Q, Σ, Γ, δ, q₀, B, F)

| Symbol | Meaning |
| --- | --- |
| Q | states |
| Σ | input alphabet |
| Γ | tape alphabet (includes Σ, B and marker symbols like X, Y) |
| δ | Q × Γ → Q × Γ × {L, R} |
| q₀ | start state |
| B | blank |
| F | final states |

**One move:** δ(q, X) = (p, Y, R) means: in state q reading X → write Y, move right, go to state p. The machine halts when no move is defined, and accepts if it halts in a final state.

**Salient features:**

- unlimited memory (the tape);
- reads **and writes**, moving both ways, so it can revisit data;
- **may never halt** on some inputs;
- a **universal TM** can simulate any other TM (the idea behind the stored-program computer);
- multi-tape and non-deterministic TMs have the **same power** as the basic TM;
- **Church–Turing thesis:** anything an algorithm can compute, a TM can compute;
- accepts Type 0 (recursively enumerable) languages.

**TM vs PDA:**

| | PDA | TM |
| --- | --- | --- |
| Memory | stack, only the top visible, read-only input | tape, any cell reachable, read and write |
| Languages | context-free | recursively enumerable (strictly more) |
| Example beyond it | none | aⁿbⁿcⁿ, ww |
| Determinism | NPDA > DPDA | NTM = DTM |
| Halting | always halts | may loop forever |

**Why the TM is stronger:** popping destroys information. A PDA uses up its stack matching a's with b's, so it cannot then check the c's. A TM can go back and re-read as often as it likes. (Even a PDA with **two** stacks equals a TM.)

**Remember:** tape + head + control; writing and moving both ways is what makes it stronger than a PDA.

### Q5(b)

> Design a Turing machine that accepts L = {aⁿbⁿcⁿ | n ≥ 1}. Verify your answer with suitable examples.

**In plain words:** build a TM that accepts abc, aabbcc, aaabbbccc and so on, and rejects everything else.

**The idea: tick off one of each per round.** Cross out one a (write X), one b (Y) and one c (Z), walk back, and repeat. When the a's run out, check that nothing unmarked is left.

**Write this:**

**States:**

- **q0:** mark an a (or, if only Y's remain, go to the final check);
- **q1:** move right to find a b;
- **q2:** move right to find a c;
- **q3:** move left back to the X;
- **q4:** final check that only Y's and Z's remain;
- **qf:** accept.

| State | a | b | c | X | Y | Z | B |
| --- | --- | --- | --- | --- | --- | --- | --- |
| → q0 | q1, X, R | | | | q4, Y, R | | |
| q1 | q1, a, R | q2, Y, R | | | q1, Y, R | | |
| q2 | | q2, b, R | q3, Z, L | | | q2, Z, R | |
| q3 | q3, a, L | q3, b, L | | q0, X, R | q3, Y, L | q3, Z, L | |
| q4 | | | | | q4, Y, R | q4, Z, R | qf, B, R |

An empty cell means there is no move: the TM halts and **rejects**.

M = ({q0, q1, q2, q3, q4, qf}, {a, b, c}, {a, b, c, X, Y, Z, B}, δ, q0, B, {qf}).

<img alt="TM for a^n b^n c^n" src="images/at-tm-anbncn.svg" style="width:78%">

**Verify aabbcc** (the state is written just before the symbol being read):

```
[q0]aabbcc -> X[q1]abbcc -> Xa[q1]bbcc -> XaY[q2]bcc -> XaYb[q2]cc
-> XaY[q3]bZc -> ... -> [q3]XaYbZc -> X[q0]aYbZc        (round 1 done)
-> XX[q1]YbZc -> XXY[q1]bZc -> XXYY[q2]Zc -> XXYYZ[q2]c
-> XXYY[q3]ZZ -> ... -> X[q3]XYYZZ -> XX[q0]YYZZ        (round 2 done)
-> XXY[q4]YZZ -> XXYY[q4]ZZ -> XXYYZ[q4]Z -> XXYYZZ[q4]B -> ACCEPT
```

- **aabbc:** in round 2, q2 reaches the blank without finding a c. There's no move, so **reject**.
- **abcc:** after round 1 the tape is XYZc; q4 meets a c. There's no move, so **reject**.

**Remember:** mark a → X, b → Y, c → Z; walk back; repeat; finally check only Y's and Z's remain.

### Q5(c)

> Analyse the differences between recursive, recursively enumerable and non-recursively enumerable languages. How are these related to Turing machines?

**In plain words:** three classes of languages, sorted by how well a TM can handle them.

**The idea:**

- **Recursive:** a TM always answers yes or no.
- **RE:** a TM always says yes when the answer is yes, but might run forever when the answer is no.
- **Not RE:** no TM can even do that much.

<img alt="Recursive, RE and all languages" src="images/at-classes.svg" style="width:72%">

**Write this:**

**Recursive (decidable):** some TM **halts on every input**. It accepts strings in L and rejects the rest, so membership is always answered. Examples: every regular and context-free language, aⁿbⁿcⁿ, "is n prime?".

**Recursively enumerable (semi-decidable):** some TM **halts and accepts every string in L**, but on strings not in L it may **loop forever**. Equivalently, some TM can list all strings of L. Example: the halting language HALT = {&lt;M, w&gt; : M halts on w}. Simulate M on w: if it halts, say yes; if it runs forever, we wait forever.

**Non-RE:** **no TM** recognises it. Example: the complement of HALT, {&lt;M, w&gt; : M does **not** halt on w}.

| | Recursive | RE, not recursive | Not RE |
| --- | --- | --- | --- |
| TM that… | always halts | halts on yes, may loop on no | none exists |
| Example | aⁿbⁿcⁿ | HALT | complement of HALT |
| Closed under complement | yes | no | n/a |

**Key relations:**

- Recursive ⊂ RE ⊂ all languages, and both inclusions are strict.
- **L is recursive ⇔ L and its complement are both RE** (run both TMs side by side; one of them must halt).
- So if L is RE but not recursive (like HALT), its complement is **not RE**.
- Type 0 grammars generate exactly the RE languages.

**Remember:** always halts = recursive; halts on yes = RE; nothing works = not RE.

> **Also comes often (Question 5)** (asked in **both** 2022 and 2024, but not in 2025, so it's due)
>
> - **"What are primitive recursive functions? Show f is primitive recursive"** (2022 Q5(b): xy + 2y; 2024 Q5(b): 2x + y).
>   - *Basic functions:* zero Z(x) = 0, successor S(x) = x + 1, projection Pᵢ(x₁, …, xₙ) = xᵢ.
>   - *Two ways to build new functions:*
>     - **composition**, plugging functions into each other;
>     - **primitive recursion**, f(x, 0) = g(x) and f(x, y+1) = h(x, y, f(x, y)).
>   - A function is primitive recursive if it can be built from the basics this way. Addition is: add(x, 0) = x, add(x, y+1) = S(add(x, y)).
>   - **f(x, y) = 2x + y:** f(x, 0) = 2x = add(x, x), which is primitive recursive by composition. f(x, y+1) = 2x + y + 1 = **S(f(x, y))**. So f is primitive recursive.
>   - **f(x, y) = xy + 2y:** f(x, 0) = 0 = Z(x). f(x, y+1) = x(y+1) + 2(y+1) = f(x, y) + x + 2 = **S(S(add(x, f(x, y))))**. So f is primitive recursive.
>   - Check with numbers: f(3, 2) = 3·2 + 2·2 = 10. From the recursion, f(3, 0) = 0, f(3, 1) = 0 + 3 + 2 = 5, f(3, 2) = 5 + 3 + 2 = 10 ✓.
> - **"TM for string reverse append (w → wwᴿ)"** (2022 Q5(a), 2024 Q5(a)).
>   - Repeatedly take the **rightmost unprocessed** original letter, mark it (a → X, b → Y), and copy it to the end of the tape as a small letter (x or y).
>   - Working from right to left writes the copies in reverse order.
>   - When no unmarked original letters are left, sweep right and change X, x back to a and Y, y back to b.
>   - Example: ab → aYy → XYyx → **abba**.
> - **"TM for multiplication"** (2022 Q5(a)): for each 1 of n, copy all of m onto the end (repeated addition), marking as you go.
> - **"Explain the Halting Problem, RE languages and NP-hard problems"** (2022 Q5(c), 2024 Q5(c)).
>   - **Halting problem:** "does TM M halt on input w?" is **undecidable**. Proof:
>     1. Suppose a TM H decides it.
>     2. Build D, which on input &lt;M&gt; runs H(M, &lt;M&gt;) and does the opposite: if H says "halts", D loops; if H says "loops", D halts.
>     3. Then D on &lt;D&gt; halts exactly when it doesn't halt. That is a contradiction, so H cannot exist.
>   - **P** is solvable in polynomial time.
>   - **NP** means a solution can be *checked* in polynomial time.
>   - **NP-hard** means every NP problem reduces to it in polynomial time.
>   - **NP-complete** means it is in NP and NP-hard. Examples: SAT, vertex cover, clique.
>
>   <img alt="Halting problem diagonalisation" src="images/at-halting.svg" style="width:66%">

---

## What repeats every year (your priority list)

| Question | Asked in 2022, 2024 and 2025 | Asked in 2022 and 2024 (likely back) |
| --- | --- | --- |
| Q1 | FA definition / diagram vs table; DFA minimisation | design a DFA from an RE; matrix method by name |
| Q2 | pumping lemma (statement or proof) | Arden's theorem (state, prove, apply); RE for "even 0s / multiples of 3" |
| Q3 | design a CFG for aⁿbᵐ with a condition; ambiguity / Chomsky | simplify the CFG / CNF |
| Q4 | CFG → PDA with merits and demerits; PDA design | PDA formal definition |
| Q5 | TM design (aⁿbⁿcⁿ or reverse-append); recursive vs RE | primitive recursive functions; halting problem; P vs NP-hard |

If you can do every **Write this** above, plus the **Also comes often** boxes, you have covered almost every part asked in the last three papers.
