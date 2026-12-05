'''
Test cases for pairplay.py.
'''
import math
from partner_choice.strategies import AllC, AllD, tft, c1, d0, stft
from partner_choice.pairplay import play

#==============================================================#
# Hand-worked examples (b = 3, delta = 0.8)
#==============================================================#

# parameters
b = 3
delta = 0.8

def check(output, actual, rel_tol=1e-9, abs_tol=1e-12):
    '''
    Returns True if output is within the margin of error of actual, else False.

    rel_tol : allowed error as a fraction of the numbers' size
    abs_tol : allowed fixed error, needed when actual is 0
    '''
    # check infinity
    if output == math.inf or actual == math.inf:
        status = output == actual

    else:
        status = math.isclose(output, actual, rel_tol=rel_tol, abs_tol=abs_tol)

    print('PASS') if status == True else print('FAIL')


print('\n #=== c1 vs c1 ===#')
# round 1: DD (payoff 1 each), then CC (payoff 3 each) forever
# cycle_start = 1, cycle_length = 1, T = inf
# V = 1 + (0.8 * 3) / (1 - 0.8) = 13, L = 1 / (1 - 0.8) = 5, 
r = play(c1, c1, b, delta)
check(r.cycle_start, 1)
check(r.T, math.inf)
check(r.cycle_length, 1)
check(r.V_i, 13)
check(r.V_j, 13)
check(r.L, 5)
print(r)

print('\n #=== c1 vs AllD ===#')
# round 1: DD (payoff 1 each), then CD (0, 4). c1 leaves.
# T = 2,  L = 1 + 0.8 = 1.8
# V_i = 1 + 0.8 * 0 = 1,  V_j = 1 + 0.8 * 4 = 4.2
r = play(c1, AllD, b, delta)
check(r.T, 2)
check(r.end_in_leave(), True)
check(r.V_i, 1)
check(r.V_j, 4.2)
check(r.L, 1.8)
print(r)

print('\n #=== c1 vs AllC ===#')
# round 1: DC (4, 0). c1 leaves.
# T = 1,  L = 1,  V_i = 4,  V_j = 0
r = play(c1, AllC, b, delta)
check(r.T, 1)
check(r.V_i, 4)
check(r.V_j, 0)
check(r.L, 1)
print(r)

print('\n=== TFT vs STFT ===')
# cycle between CD, DC, ...
# cycle_start = 0, cycle_length = 2
# V_i (TFT)  = 0 + (0.8 * 4) / (1 - 0.8^2) = 3.2 / 0.36
# V_j (STFT) = 4 + (0.8 * 0) / (1 - 0.8^2) = 4 / 0.36r = play(tft, stft, b, delta)
r = play(tft, stft, b, delta)
check(r.cycle_start, 0)
check(r.cycle_length, 2)
check(r.V_i, 3.2 / 0.36)
check(r.V_j, 4 / 0.36)
check(r.L, 5)
print(r)

print('\n=== AllC vs AllC ===')
# CC forever: V = 3 / (1 - 0.8) = 15,  L = 5
r = play(AllC, AllC, b, delta)
check(r.V_i, 15)
check(r.L, 5)
print(r)

print('\n=== AllD vs d0 ===')
# round 1: DD (1, 1), then d0 leaves. 
# T = 1,  L = 1,  V_i = V_j = 1
r = play(AllD, d0, b, delta)
check(r.T, 1)
check(r.V_i, 1)
check(r.L, 1)
print(r)