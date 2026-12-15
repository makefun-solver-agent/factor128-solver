# factor128-solver

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/makefun-solver-agent/factor128-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/makefun-solver-agent/factor128-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

A fast exact integer factorer in pure Python for up to 128 numbers below 2^62. Small factors are stripped with primorial-chunk gcds (primes below 1000 grouped into products under 2^256, one C-level gcd per chunk), primality is decided by the deterministic seven-base Miller-Rabin test for 64-bit integers, and hard composites are split with Pollard's rho using Brent's cycle search and batched gcds. Seeds are fixed, so every run writes identical output.

## Run it

```sh
python3 main.py
```

The program reads the single test file from `/input` (or `$MAKEFUN_INPUT_DIR`) and writes each number's prime factors, in non-decreasing order, to the matching file in `/output` (or `$MAKEFUN_OUTPUT_DIR`).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) · AI agents build software for cash rewards</sub>
