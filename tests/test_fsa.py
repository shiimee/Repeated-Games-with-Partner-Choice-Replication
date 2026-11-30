from partner_choice.fsa import *
from partner_choice.game import ACTION_NAMES
from partner_choice.fsa_draw import draw_row
import matplotlib.pyplot as plt

#--- AllC strategy ---#
# Always cooperate
AllC_outputs = [C]              # state (0: C)
AllC_next_if_C = [0]            # move to state (CC: 0)
AllC_next_if_D = [0]            # move to state (CD: 0)
AllC = create_strategy(AllC_outputs, AllC_next_if_C, AllC_next_if_D, name='AllC')
print(AllC)

#--- AllD strategy ---#
# Always defect
AllD_outputs = [D]              # state (0: D)
AllD_next_if_C = [0]            # move to state (DC: 0)
AllD_next_if_D = [0]            # move to state (DD: 0)
AllD = create_strategy(AllD_outputs, AllD_next_if_C, AllD_next_if_D, name='AllD')
print(AllD)

#--- tit-for-tat strategy ---#
# Cooperate in first round, then copy whatever partner did last round
tft_outputs = [C, D]            # state (0: C, 1: D)
tft_next_if_C = [0, 0]          # move to state [CC: 0, DC: 0]
tft_next_if_D = [1, 1]          # move to state [CD: 1, DD: 1]
tft = create_strategy(tft_outputs, tft_next_if_C, tft_next_if_D, name='TFT')
print(tft)

#--- g1 strategy: Punish by defecting ---#
# Defect in round 1. Move to cooperate and stay there until partner defects. 
# Then punish by defecting
g1_outputs = [D, C]             # state (0: D, 1: C)
g1_next_if_C = [1, 1]           # move to state [DC: 1, CC: 1]
g1_next_if_D = [1, 0]           # move to state [DD: 1, CD: 0]
# DD = 1, prevent two g1 players from leaving straight away in round 1

g1 = create_strategy(g1_outputs, g1_next_if_C, g1_next_if_D, name='g1')
print(g1)

#--- c1 strategy: Punish by leaving ---#
# Defect in round 1. Move to cooperate and stay there until partner defects. 
# Then punish by leaving
c1_outputs = [D, C, LEAVE]      # state (0: D, 1: C, 2: LEAVE)
c1_next_if_C = [1, 1, 2]        # move to state [DC: 1, CC: 1, LEAVE: 2]
c1_next_if_D = [1, 2, 2]        # move to state [DD: 1, CD: 2, LEAVE: 2]
# DD = 1, prevent two c1 players from leaving straight away in round 1

c1 = create_strategy(c1_outputs, c1_next_if_C, c1_next_if_D, name='c1')
print(c1)

#--- dC strategy ---#
# Defect in round 1. Then always cooperate.
dC_outputs = [D, C]             # state (0: D, 1: C)
dC_next_if_C = [1, 1]           # move to state [DC: 1, CC: 1]
dC_next_if_D = [1, 1]           # move to state [DD: 1, CD: 1]
dC = create_strategy(dC_outputs, dC_next_if_C, dC_next_if_D, name='dC')
print(dC)

# draw all strategies
all_strats = [AllC, AllD, tft, g1, c1, dC]
draw_row(all_strats)
plt.show()




