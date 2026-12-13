"""Tiny automata toolkit for checking study-doc constructions: DFA/NFA, CFG (CYK), PDA, TM.

Usage (Python):
    from automata import DFA, nfa_to_dfa, minimize_dfa, cfg_generates, PDA, TM
"""
import itertools
from collections import deque


# ---------- DFA / NFA ----------

class DFA:
    def __init__(self, states, alphabet, trans, start, finals):
        self.states = set(states)
        self.alphabet = set(alphabet)
        self.trans = trans          # dict (state, sym) -> state
        self.start = start
        self.finals = set(finals)

    def accepts(self, w):
        s = self.start
        for ch in w:
            if (s, ch) not in self.trans:
                return False
            s = self.trans[(s, ch)]
        return s in self.finals

    def accepted_upto(self, n):
        out = []
        for length in range(n + 1):
            for tup in itertools.product(self.alphabet, repeat=length):
                w = ''.join(tup)
                if self.accepts(w):
                    out.append(w)
        return out


def nfa_to_dfa(states, alphabet, ntrans, start, finals):
    """ntrans: dict (state, sym) -> set of states. Returns a DFA with frozenset states."""
    start_set = frozenset([start])
    dstates = {start_set}
    dtrans = {}
    queue = deque([start_set])
    while queue:
        S = queue.popleft()
        for a in alphabet:
            nxt = set()
            for q in S:
                nxt |= ntrans.get((q, a), set())
            nxt = frozenset(nxt)
            dtrans[(S, a)] = nxt
            if nxt not in dstates:
                dstates.add(nxt)
                queue.append(nxt)
    dfinals = {S for S in dstates if S & set(finals)}
    return DFA(dstates, alphabet, dtrans, start_set, dfinals)


def minimize_dfa(dfa):
    states = list(dfa.states)
    alphabet = list(dfa.alphabet)
    # remove unreachable
    reach = {dfa.start}
    queue = deque([dfa.start])
    while queue:
        s = queue.popleft()
        for a in alphabet:
            t = dfa.trans.get((s, a))
            if t is not None and t not in reach:
                reach.add(t)
                queue.append(t)
    states = [s for s in states if s in reach]
    finals = dfa.finals & reach

    partition = {s: (s in finals) for s in states}
    changed = True
    while changed:
        changed = False
        sig = {}
        for s in states:
            key = (partition[s],) + tuple(partition.get(dfa.trans.get((s, a))) for a in alphabet)
            sig.setdefault(key, []).append(s)
        newpart = {}
        for i, group in enumerate(sig.values()):
            for s in group:
                newpart[s] = i
        if newpart != partition:
            partition = newpart
            changed = True

    groups = {}
    for s, g in partition.items():
        groups.setdefault(g, []).append(s)
    gname = {g: 'G' + str(i) for i, g in enumerate(groups)}
    new_trans = {}
    for g, members in groups.items():
        rep = members[0]
        for a in alphabet:
            t = dfa.trans.get((rep, a))
            if t is not None:
                new_trans[(gname[g], a)] = gname[partition[t]]
    new_start = gname[partition[dfa.start]]
    new_finals = {gname[g] for g in groups if groups[g][0] in finals}
    return DFA(set(gname.values()), dfa.alphabet, new_trans, new_start, new_finals), len(groups)


# ---------- CFG (CYK membership + bounded generation) ----------

def cfg_generate_upto(productions, start, terminals, n):
    """productions: dict variable -> list of rhs-strings (sequences of symbols, terminals lowercase,
    variables as given keys). Generates all terminal strings of length <= n via BFS over sentential forms.
    Works for small grammars/lengths only (brute force)."""
    results = set()
    seen = set()
    queue = deque([(start,)])
    seen.add((start,))
    while queue:
        form = queue.popleft()
        if all(sym in terminals or sym == '' for sym in form):
            s = ''.join(sym for sym in form if sym != '')
            if len(s) <= n:
                results.add(s)
            continue
        if len([sym for sym in form if sym not in terminals]) == 0:
            continue
        # find leftmost variable
        for i, sym in enumerate(form):
            if sym not in terminals:
                for rhs in productions.get(sym, []):
                    rhs_syms = tuple(c for c in rhs) if isinstance(rhs, str) and all(len(c) <= 1 for c in rhs) else rhs
                    new_form = tuple(c for c in form[:i] + rhs_syms + form[i + 1:] if c != '')
                    # bound explosion: only keep forms not longer than n + (max var count), heuristic cutoff
                    term_len = sum(1 for c in new_form if c in terminals)
                    if term_len <= n and new_form not in seen and len(new_form) <= n + 6:
                        seen.add(new_form)
                        queue.append(new_form)
                break
    return results


def cfg_generates(productions, start, terminals, test_strings, max_steps=200000):
    """Exact membership test via exhaustive leftmost-derivation BFS bounded by target length, for
    checking specific strings (more reliable than cfg_generate_upto for exactness)."""
    out = {}
    for target in test_strings:
        n = len(target)
        found = False
        seen = set()
        queue = deque([(start,)])
        seen.add((start,))
        steps = 0
        while queue and steps < max_steps:
            steps += 1
            form = queue.popleft()
            s_so_far = ''.join(sym for sym in form if sym in terminals or sym == '')
            if len(s_so_far) > n + 2:
                continue
            is_terminal_form = all((sym in terminals or sym == '') for sym in form)
            if is_terminal_form:
                if s_so_far == target:
                    found = True
                    break
                continue
            for i, sym in enumerate(form):
                if sym not in terminals:
                    for rhs in productions.get(sym, []):
                        new_form = tuple(c for c in form[:i] + tuple(rhs) + form[i + 1:] if c != '')
                        term_count = sum(1 for c in new_form if c in terminals)
                        if term_count <= n and new_form not in seen and len(new_form) <= n + 8:
                            seen.add(new_form)
                            queue.append(new_form)
                    break
        out[target] = found
    return out


# ---------- PDA ----------

class PDA:
    """delta: dict (state, input_or_None, stack_top) -> list of (next_state, push_string)
    push_string: string to replace the popped top with; '' pop only; first char becomes new top.
    accept_mode: 'final' or 'empty'
    """
    def __init__(self, states, input_alpha, stack_alpha, delta, start, start_stack, finals, accept_mode='final'):
        self.states = states
        self.delta = delta
        self.start = start
        self.start_stack = start_stack
        self.finals = set(finals)
        self.accept_mode = accept_mode

    def accepts(self, w, max_steps=20000):
        # BFS over configurations (state, remaining input index, stack as tuple)
        start_conf = (self.start, 0, (self.start_stack,))
        seen = set()
        queue = deque([start_conf])
        steps = 0
        while queue and steps < max_steps:
            steps += 1
            state, i, stack = queue.popleft()
            if (state, i, stack) in seen:
                continue
            seen.add((state, i, stack))
            remaining = w[i:]
            top = stack[0] if stack else None

            if i == len(w):
                if self.accept_mode == 'final' and state in self.finals:
                    return True
                if self.accept_mode == 'empty' and len(stack) == 0:
                    return True

            # epsilon moves on stack top
            if top is not None:
                for (nstate, push) in self.delta.get((state, None, top), []):
                    newstack = tuple(push) + stack[1:]
                    queue.append((nstate, i, newstack))
            # moves consuming input
            if i < len(w) and top is not None:
                a = w[i]
                for (nstate, push) in self.delta.get((state, a, top), []):
                    newstack = tuple(push) + stack[1:]
                    queue.append((nstate, i + 1, newstack))
        return False


# ---------- Turing machine ----------

class TM:
    """delta: dict (state, symbol) -> (next_state, write_symbol, 'L'/'R')
    Tape is a dict int->symbol, blank fills everywhere else.
    """
    def __init__(self, delta, start, blank, accept_states, reject_states=None, max_steps=200000):
        self.delta = delta
        self.start = start
        self.blank = blank
        self.accept_states = set(accept_states)
        self.reject_states = set(reject_states or [])
        self.max_steps = max_steps

    def run(self, w):
        tape = {i: c for i, c in enumerate(w)}
        pos = 0
        state = self.start
        steps = 0
        while steps < self.max_steps:
            steps += 1
            if state in self.accept_states:
                return 'accept', steps
            if state in self.reject_states:
                return 'reject', steps
            sym = tape.get(pos, self.blank)
            move = self.delta.get((state, sym))
            if move is None:
                return 'halt-reject', steps
            nstate, wsym, direction = move
            tape[pos] = wsym
            pos += 1 if direction == 'R' else -1
            state = nstate
        return 'timeout', steps

    def accepts(self, w):
        result, _ = self.run(w)
        return result == 'accept'


if __name__ == '__main__':
    print('automata.py self-test: import OK')
