# Automata and Compiler Design

This repository contains Python implementations of important concepts from Automata Theory.
To view the code explanation : https://drive.google.com/file/d/1a627zU01b7fc-scp7xXOyKzEoMRfJsCI/view?usp=sharing

## Programs Included

### 1. DFA – Deterministic Finite Automaton

The DFA program accepts binary strings that end with `1`.

**Example:**

```text
Input: 1011
Output: String Accepted
```

A DFA has exactly one transition for every state and input symbol.

---

### 2. NFA – Nondeterministic Finite Automaton

The NFA program accepts binary strings containing the substring `01`.

**Example:**

```text
Input: 101
Output: String Accepted
```

An NFA can have multiple possible transitions for the same state and input symbol.

---

### 3. NFA to DFA Conversion

The NFA is converted into an equivalent DFA using the **Subset Construction Method**.

In this method, each DFA state represents a set of NFA states.

**Example:**

```text
{q0} → {q0,q1} → {q2}
```

A DFA state is considered a final state if it contains an NFA final state.

---

## Project Structure

```text
automata-and-complier-design/
│
├── DFA/
│   └── dfa.py
│
├── NFA/
│   └── nfa.py
│
├── NFA_to_DFA/
│   └── nfa_to_dfa.py
│
└── README.md
```

## Technologies Used

* Python
* Git
* GitHub

## How to Run

### DFA

```bash
python DFA/dfa.py
```

### NFA

```bash
python NFA/nfa.py
```

### NFA to DFA

```bash
python NFA_to_DFA/nfa_to_dfa.py
```

## Concepts Covered

* Deterministic Finite Automaton (DFA)
* Nondeterministic Finite Automaton (NFA)
* Transition Functions
* Final States
* Regular Languages
* Subset Construction
* NFA to DFA Conversion
