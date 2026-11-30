'''
Play two strategies s_i and s_j against each other.

Since strategies are deterministic, the sequence of play here is fixed. We include the property of 
exogenous break-up (where the pair survives each round with probability delta).

For each round: 
    1. Both players read their action from current state
    2. Both players get their stage payoff 
    3. Both players move to the next state
    4. Repeat until either player leaves or sequence ends via break-up.
'''

import numpy as np
from partner_choice.game import LEAVE, stage_payoff

