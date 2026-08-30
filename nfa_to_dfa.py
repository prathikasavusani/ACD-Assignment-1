# NFA to DFA conversion using Subset Construction

from collections import deque


# NFA transition table
nfa = {
    'q0': {
        '0': {'q0', 'q1'},
        '1': set()
    },

    'q1': {
        '0': set(),
        '1': {'q2'}
    },

    'q2': {
        '0': {'q2'},
        '1': {'q2'}
    }
}


start_state = frozenset({'q0'})
final_states = {'q2'}
alphabet = {'0', '1'}


# Store DFA states
dfa_states = {start_state}

# Store DFA transitions
dfa_transitions = {}

queue = deque([start_state])


while queue:

    current = queue.popleft()

    for symbol in alphabet:

        new_state = set()

        for nfa_state in current:
            new_state.update(
                nfa[nfa_state][symbol]
            )

        new_state = frozenset(new_state)

        dfa_transitions[(current, symbol)] = new_state

        if new_state not in dfa_states:
            dfa_states.add(new_state)
            queue.append(new_state)


# Print DFA states
print("DFA States:")

for state in dfa_states:
    print(set(state))


# Print DFA transitions
print("\nDFA Transitions:")

for (state, symbol), next_state in dfa_transitions.items():

    print(
        set(state),
        "--", symbol, "-->",
        set(next_state)
    )


# Find DFA final states
dfa_final_states = []

for state in dfa_states:

    if any(nfa_state in final_states for nfa_state in state):
        dfa_final_states.append(state)


print("\nDFA Final States:")

for state in dfa_final_states:
    print(set(state))
