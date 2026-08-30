# NFA: Accepts strings containing 01

def nfa(string):
    current_states = {'q0'}

    for symbol in string:
        next_states = set()

        for state in current_states:

            if state == 'q0' and symbol == '0':
                next_states.add('q0')
                next_states.add('q1')

            elif state == 'q1' and symbol == '1':
                next_states.add('q2')

            elif state == 'q2':
                if symbol == '0' or symbol == '1':
                    next_states.add('q2')

        current_states = next_states

    return 'q2' in current_states


string = input("Enter a binary string: ")

if nfa(string):
    print("String Accepted")
else:
    print("String Rejected")