'''
Defines action codes and one-shot prisoner's dilemma payoff functions.

Other module imports these from here.
'''
import numpy as np


#--- Action Codes ---#
# LEAVE = 0:     player ends the partnership
# C     = 1:     cooperate
# D     = 2:     defect

LEAVE, C, D = 0, 1, 2
ACTION_NAMES = {LEAVE: 'L', C: 'C', D: 'D'}

#--- Functions ---#
ACCEPTABLE_INPUTS = (C, D)

def outcome_index(own: int, opp: int) -> int:
    '''
    Returns the index [0, 1, 2, 3] depending on what actions were taken by both players in a single interaction.

    Joint actions in the round (own action, opponent's action):
    
    index 0 = (C, C) both cooperated
    index 1 = (C, D) I cooperate, opponent defect
    index 2 = (D, C) I defect, opponent cooperate
    index 3 = (D, D) both defect

    Args: 
        own: my action this round 
        opp: opponent's action this round
    '''

    # detect edge case: input not C or D
    if own not in ACCEPTABLE_INPUTS or opp not in ACCEPTABLE_INPUTS:
        raise ValueError('own and opp must be C(1) or D(2)')

    # table of outcomes
    outcomes = {
        (C,C): 0, 
        (C,D): 1, 
        (D,C): 2,
        (D,D): 3
    }

    return outcomes[(own, opp)]

def payoff_matrix(b: float) -> np.ndarray:
    '''
    Returns a 2x2 prisoner's dilemma payoff matrix as defined in S1 text.
    
    Rows are my action, columns are opponenet's action such that:

                   opp C    opp D
        own C   [   b,       0   ]     reward R = b,   sucker S = 0
        own D   [   b + 1,   1   ]     temptation T = b+1, punishment P = 1

    Args:
        b: benefit of cooperation 
    '''

    # detect edge case: b <= 1 (not a prisoner's dilemma)
    if b <= 1: 
        raise ValueError("Where P (Punishment) = 1, b must be greater than 1 for a prisoner's dilemma")

    return np.array([[b, 0.0],
                    [b + 1.0, 1.0]])

def stage_payoff(own: int, opp: int, b: float) -> float: 
    '''
    Returns the payoff for one round given my action and opponent's action. 

    Args:
        own: my action this round
        opp: opponent's action this round
        b: benefit of cooperation
    '''

    # detect edge case: input not C or D
    if own not in ACCEPTABLE_INPUTS or opp not in ACCEPTABLE_INPUTS:
            raise ValueError('own and opp must be C(1) or D(2)')

    return float(payoff_matrix(b)[own - 1, opp - 1])
