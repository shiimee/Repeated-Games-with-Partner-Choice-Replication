# Repeated Games with Partner Choice (Replication)

Still in progress.

## partner_choice/

Main code that defines the strategies and simulations. 

- `game.py`: action codes (leave, cooperate, defect) and prisoner's dilemma payoffs
- `fsa.py`: strategies written as finite state automata
- `fsa_draw.py`: draws strategies as state diagrams 
- `pairplay.py`: plays two strategies against each other (not done yet)

## tests/

Scripts for checking the code.

- `test_fsa.py`: builds the strategies from the paper (AllC, AllD, TFT, g1, c1, dC), prints them and draws them

To run it from the project folder:

    python -m tests.test_fsa

Needs numpy and matplotlib.

## Reference

This repository is an independent Python replication of:

> Graser, C., Fujiwara-Greve, T., García, J., & van Veelen, M. (2025).
> Repeated games with partner choice. *PLoS Computational Biology*, 21(2), e1012810.
> https://doi.org/10.1371/journal.pcbi.1012810

The authors' original Julia code is available at
https://github.com/cjgraser/Repeated-Games-and-Partner-Choice.
