# DFA: Accepts binary strings ending with 1

def dfa(string):
    state = 'q0'

    for symbol in string:

        if state == 'q0':
            if symbol == '0':
                state = 'q0'
            elif symbol == '1':
                state = 'q1'
            else:
                return False

        elif state == 'q1':
            if symbol == '0':
                state = 'q0'
            elif symbol == '1':
                state = 'q1'
            else:
                return False

    return state == 'q1'


string = input("Enter a binary string: ")

if dfa(string):
    print("String Accepted")
else:
    print("String Rejected")