'''
Play two strategies s_i and s_j against each other.

Since strategies are deterministic, the sequence of play here is fixed. We include the property of 
exogenous break-up (where the pair survives each round with probability delta).

For each round: 
    1. Both players read their action from current state
    2. Both players get their stage payoff 
    3. Both players move to the next state
    4. Repeat until either player leaves or sequence ends via infinite loop.
'''

import numpy as np
import math
from partner_choice.game import stage_payoff, LEAVE, ACTION_NAMES
from partner_choice.fsa import FSA
import typing

class PairResult():
    '''
    Results of a match between two strategies s_i and s_j.

    Attributes: 
        T            : total rounds WITHOUT exogenous break up
        L            : total rounds WITH exogenous break up
        V_i          : expected total payoff to strategy i
        V_j          : expected total payoff to strategy j
        actions      : list of (action_i, action_j), one per round played
        cycle_start  : number of rounds before start of cycle
        cycle_length : number of rounds in cycle 
        delta        : probability of pair survival 
    '''
    #--- Attributes of PairResult ---#
    def __init__(self, T : float, V_i: float, V_j: float, L: float, 
                 actions: list[tuple[int, int]], 
                 cycle_start: typing.Optional[int], 
                 cycle_length: typing.Optional[int], delta: float) -> None:
        self.T = T                              
        self.V_i = V_i
        self.V_j = V_j
        self.L = L
        self.actions = actions
        self.cycle_start = cycle_start
        self.cycle_length = cycle_length
        self.delta = delta

    #--- Methods of PairResult ---#
    def end_in_leave(self) -> bool:
        '''
        Returns 'True' if match ended in someone leaving, else 'False'.
        '''
        return False if self.T == math.inf else True

    def avg_i(self) -> float:
        '''
        Average payoff per round for strategy i over the match, V_i / L.
        '''
        return self.V_i / self.L

    def avg_j(self) -> float: 
        '''
        Average payoff per round for strategy j over the match, V_j / L.
        '''
        return self.V_j / self.L

    def history(self) -> str:
        '''
        Returns a string of actions where '|' represents where the cycle starts.
        
        Eg. DD CC | CC
        '''
        rounds = [ACTION_NAMES[a] + ACTION_NAMES[b] for a, b in self.actions]

        # match ends via infinite loop
        if self.cycle_start is not None:
            rounds.insert(self.cycle_start, '|')

        # match ends via leave
        else: 
            rounds.append('L')

        return " ".join(rounds)


    def __repr__(self) -> str:
        T = 'inf' if self.T == math.inf else self.T
        return (f'T = {T} | V_i = {self.V_i:.6g} | V_j = {self.V_j:.6g} | L = {self.L:.6g}\n'
                f'history = {self.history()}')

def calc_V(delta: float, payoff_i: list[float], payoff_j: list[float], 
           cycle_start: typing.Optional[int] = None, 
           cycle_length: typing.Optional[int] = None) -> tuple[float, float]:
    '''
    Calculates the expected total payoff for both strategy i and j. Returns V_i and V_j.
    '''
    # vector weights (delta): [1, delta, delta^2, ... ]
    n = len(payoff_i)
    vec_delta = delta ** np.arange(n)

    # vector payoffs 
    vec_payoff_i = np.array(payoff_i)
    vec_payoff_j = np.array(payoff_j)

    #--- case (1): end by leaving ---#
    if cycle_start is None or cycle_length is None:
        V_i = np.dot(vec_delta, vec_payoff_i)
        V_j = np.dot(vec_delta, vec_payoff_j)
        return V_i, V_j

    #--- case (2): end by infinite loop ---#
    # calc value of prefix (round 0, ... , cycle_start - 1)
    prefix_i = np.dot(vec_delta[:cycle_start], vec_payoff_i[:cycle_start])
    prefix_j = np.dot(vec_delta[:cycle_start], vec_payoff_j[:cycle_start])

    # calc value of one cycle (cycle_start, ... , n - 1)
    cycle_i = np.dot(vec_delta[cycle_start:], vec_payoff_i[cycle_start:])
    cycle_j = np.dot(vec_delta[cycle_start:], vec_payoff_j[cycle_start:])

    # value of infinite sum (cycles)
    S_i = cycle_i / (1 - delta**cycle_length)
    S_j = cycle_j / (1 - delta**cycle_length)

    # V = prefix + S
    V_i = prefix_i + S_i
    V_j = prefix_j + S_j
    return V_i, V_j 


def play(s_i: FSA, s_j: FSA, b: float, delta: float) -> PairResult:
    '''
    Play strategy s_i againts s_j and returns a PairResult.

    Args:
        s_i, s_j : FSA objects (from fsa.py)
        b        : benefit of cooperation 
        delta    : probability of pair survival via exogenous break-up after each round. 0 < delta < 1
    '''

    # validation check: delta not in range (0, 1)
    if not 0 < delta < 1:
        raise ValueError('delta must be strictly between 0 and 1.')

    #--- Set Up ---#
    state_i, state_j = 0, 0
    states_seen = {}        # {(state_i, state_j) : round number}
    actions, payoff_i, payoff_j = [], [], []
    t = 0               # track number of rounds
    cycle_length, cycle_start = None, None

    #--- Match Loop ---#
    while True:
        # Ending conditions
        # (1) infinite loop 
        if (state_i, state_j) in states_seen:
            cycle_start = states_seen[(state_i, state_j)]
            cycle_length = t - cycle_start
            T = math.inf
            L = 1 / (1 - delta)

            V_i, V_j = calc_V(delta, payoff_i, payoff_j, cycle_start, cycle_length)
            break

        # read action
        action_i, action_j = s_i.action(state_i), s_j.action(state_j)

        # (2) partner leaves
        if action_i == LEAVE or action_j == LEAVE: 
            # set values for T, L 
            T = t
            L = (1 - delta**T) / (1 - delta)

            V_i, V_j = calc_V(delta, payoff_i, payoff_j)
            break

        # update actions and payoffs
        actions.append((action_i, action_j))
        states_seen[(state_i, state_j)] = t

        payoff_i.append(stage_payoff(action_i, action_j, b))
        payoff_j.append(stage_payoff(action_j, action_i, b))

        # move strategies to next state
        state_i = s_i.next_state(state_i, action_i, action_j)
        state_j = s_j.next_state(state_j, action_j, action_i)

        t += 1

    return PairResult(T, V_i, V_j, L, actions, cycle_start, cycle_length, delta)