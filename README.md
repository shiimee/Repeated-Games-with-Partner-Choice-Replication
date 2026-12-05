# Repeated Games with Partner Choice (Replication)

Still in progress.

## partner_choice

Main code that defines the strategies and simulations. 

- `game.py`: action codes (leave, cooperate, defect) and prisoner's dilemma payoffs
- `fsa.py`: strategies written as finite state automata
- `fsa_draw.py`: draws strategies as state diagrams 
- `strategies.py`: the strategies from the paper (AllC, AllD, TFT, STFT, g1, c1, dC, D-leave), built with `fsa.py`. Run it directly to print them and draw their state diagrams
- `pairplay.py`: plays two strategies against each other. The match runs until someone leaves or the pair of states repeats (an infinite cycle), and returns a `PairResult`.

## tests

Scripts for checking the code.

- `test_pairplay.py`: checks `play()` against hand-worked matches (b = 3, delta = 0.8), such as c1 vs c1, c1 vs AllD, TFT vs STFT and AllD vs D-leave. Prints PASS or FAIL for each value

To run them from the project folder:

    venv/bin/python -m foldername.filename

Needs numpy and matplotlib.

## Reference

This repository is an independent Python replication of:

> Graser, C., Fujiwara-Greve, T., García, J., & van Veelen, M. (2025).
> Repeated games with partner choice. *PLoS Computational Biology*, 21(2), e1012810.
> https://doi.org/10.1371/journal.pcbi.1012810

The authors' original Julia code is available at
https://github.com/cjgraser/Repeated-Games-and-Partner-Choice.
