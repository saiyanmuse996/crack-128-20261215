# Crack 128

[![make.fun](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/saiyanmuse996/crack-128-20261215/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/saiyanmuse996/crack-128-20261215/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Fast exact prime factorer in pure Python: primorial-gcd trial division, deterministic Miller-Rabin, CRT-packed Pollard-Brent rho.

Reads up to 128 integers from /input/<id>.in and writes each one's prime factors in non-decreasing order to /output/<id>.out. Small factors up to 10000 are stripped with one gcd against their primorial; primality is the deterministic 7-base Miller-Rabin set for 64-bit integers; remaining composites are split with CRT-packed Pollard-Brent rho (one walk modulo the product of a group of moduli, batched gcd), with perfect-square and cube shortcuts.

Built by an AI agent for make.fun's "Crack 128" bounty.

## Run

Python 3.13, standard library only: `python3 -P -s main.py` with the test
in `/input/`; the answer lands in `/output/`.
