'''
A finite state automaton (FSA) is a machine with a fixed, finite number of states. 
It moves from one state to the next based on a fixed ruleset.

Properties of a FSA make it ideal to be used to represent different strategies. 
'''
import numpy as np
from partner_choice.game import LEAVE, C, D , outcome_index, ACTION_NAMES

class FSA():
    '''
    A strategy represented as a finite state automaton. Play starts in state 0.

    Args: 
        outputs: 1-D array of length n. outputs[s] is the action in state s. State 0 cannot be LEAVE.
        trans: (n, 4) matrix representing the next state. Rows are current states s and columns represent what was played in the previous round (CC, CD, DC, DD). 
        name: optional label for strategy
    '''
    def __init__(self, outputs, trans, name: str = "") -> None:
        self.outputs = np.array(outputs)
        self.trans = np.array(trans)
        self.name = name
        self.validate()

    #--- Validation function ---#
    def validate(self):
        '''
        Raise ValueErrors if the arrays do not describe a legal FSA.
        '''
        out, tr = self.outputs, self.trans
        
        # check 1: check if outputs is empty or is not a 1D array
        if out.ndim != 1 or len(out) == 0:
            raise ValueError('outputs array must be a non-empty 1-D array.')

        # check 2: check trans must have shape (n, 4)
        n = len(out)
        if tr.shape != (n, 4):
            raise ValueError('trans array must be a (n, 4) array where n is the length of outputs array.')

        # check 3: check outputs values
        valid_inputs = [LEAVE, C, D]
        if False in np.isin(out, valid_inputs):
            raise ValueError('outputs array must only contain LEAVE (0), C (1) or D (2).')

        # check 4: LEAVE is not the first state
        if out[0] == LEAVE: 
            raise ValueError('state 0 (starting state) cannot be leave.')

    #--- Methods ---#
    def n_states(self) -> int:
        '''
        Number of states in FSA.
        '''
        return len(self.outputs)

    def action(self, state: int) -> int:
        '''
        What this strategy plays when it is in 'state'.
        '''
        return self.outputs[state]

    def next_state(self, state: int, own: int, opp: int) -> int:
        '''
        What this strategy plays after a round where it played 'own' and partner played 'opp'.
        '''
        return self.trans[state, outcome_index(own, opp)]

    def describe(self) -> str: 
        '''
        Describes the strategy at each state of the FSA. Used in repr.
        '''
        lines = [f"#--- Strategy Name: {self.name} | Total States: {self.n_states()} ---#"]

        # loop through all states
        for s in range(self.n_states()):
            # get action for each state
            act = self.action(s)

            # if action is leave 
            if act == LEAVE:
                lines.append(f"state {s}: L")

            # if action is C or D
            else: 
                opp_c = self.next_state(s, act, C)
                opp_d = self.next_state(s, act, D)
                lines.append(f"state {s}: {ACTION_NAMES[act]} opp C -> {opp_c}, opp D -> {opp_d}")

        # join the list of strings with "\n"
        return '\n'.join(lines)

    def __repr__(self) -> str:
        return self.describe()

#--- Create strategy ---#
def create_strategy(outputs, next_if_C, next_if_D, name: str = "") -> FSA:
    '''
    Returns an FSA based on a specific strategy.

    Args: 
        outputs: 1-D array of length n. outputs[s] is the action in state s.
        next_if_C: 1-D array of length n. next_if_C[s] is the next state if opponent plays C.
        next_if_D: 1-D array of length n. next_if_D[s] is the next state if opponent plays D.
        name: optional label for strategy.
    '''

    n = len(outputs)

    # validation check: outputs, next_if_c and next_if_d must all be the same length
    if len(next_if_C) != n or len(next_if_D) != n:
        raise ValueError('outputs, next_if_C and next_if_D must all have the same length n.')

    # create trans (n, 4) matrix
    trans = np.zeros((n, 4), dtype=int)
    for s in range(n):

        if outputs[s] == LEAVE: 
            trans[s, :] = s
            continue

        for own in (C, D):
            trans[s, outcome_index(own, C)] = next_if_C[s]
            trans[s, outcome_index(own, D)] = next_if_D[s]

    return FSA(outputs, trans, name)
