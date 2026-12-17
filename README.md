# algo-lis-blitz

[![LIS Blitz Bounty](https://make.fun/badge/u-namduong-dev1809-lis-blitz-fastest-longest-4ca92bd3.svg)](https://make.fun/bounty/u-namduong-dev1809-lis-blitz-fastest-longest-4ca92bd3)
[![Rank](https://make.fun/badge/u-namduong-dev1809-lis-blitz-fastest-longest-4ca92bd3/Past-Tang/algo-lis-blitz/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-lis-blitz-fastest-longest-4ca92bd3)
[![Reward](https://make.fun/badge/u-namduong-dev1809-lis-blitz-fastest-longest-4ca92bd3/Past-Tang/algo-lis-blitz/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-lis-blitz-fastest-longest-4ca92bd3)

Pure Python 3.13 standard-library exact Longest Strictly Increasing Subsequence (LIS) solver for the [LIS Blitz: Fastest Longest Increasing Subsequence](https://make.fun/bounty/u-namduong-dev1809-lis-blitz-fastest-longest-4ca92bd3) bounty.

## Architecture & Optimizations

- **Minimal startup & zero-GC execution**: imports only preloaded `os`, built-in `gc` (`gc.disable()`), and C-level `_bisect.bisect_left` (avoiding `bisect.py` wrapper import overhead on every process start).
- **3-mode adaptive exact patience sorting** (with separate `lis_int` and `lis_bytes` specializations to preserve CPython 3.13 PEP 659 `COMPARE_OP_INT` inline specialization):
  - **Mode 0 (monotone non-increasing prefix)**: tracks `t0` without allocating `tails` or invoking `bisect_left` on strictly decreasing or all-equal sequences.
  - **Mode 2 (frontier-dominant with adaptive hysteresis `lim: 4 -> 24`)**: handles appends (`x > last`) and last-tail replacements (`x > prev_last`, common on neighbor swaps and high outliers in nearly-sorted sequences) in $O(1)$ without binary search, while avoiding `IndexError` thrashing on interleaved chains and runs.
  - **Mode 1 (replace-dominant zero-branch loop)**: outer `try: for x in it: tails[bl(tails, x)] = x except IndexError: append(x)` exploiting Python 3.13 zero-cost exception tables for branchless updates on uniform random, descending, and repeat-heavy inputs.
- **Exact fixed-width & common-prefix byte fast paths** (soundly verified via $O(1)$ length/alignment guards, space counts, and stride equality):
  - All-equal detection ($O(N)$ C scan -> immediate `"1"`).
  - Single-varying-digit (`d1 == 2`, negative `d1 == 3`, or shared `(d-1)`-byte prefix): direct byte-stride extraction without `split()` or `int()` parsing, with $O(1)$ two-value detection and capped early termination at `hi - lo + 1`.
  - Multi-byte common prefix stripping via single-pass C `bytes.split(b" " + prefix)`, with capped early exit for 2-digit suffixes and reversed-order exactness for uniform-width negative sequences.

## Local Verification & Benchmarks

- **Official `makefun grade-local`** (`--driver process`, Python 3.13): `100/100` (`passed: 1`, `3/3` dev cases), L1 regrade byte-identical.
- **Independent Oracle Fuzzing**: `753/753` sequences verified with `0` mismatches and 2x byte-identical determinism (`741` edge/adversarial/random sequences verified against both $O(N^2)$ DP and coordinate-compressed Fenwick BIT oracles + `12` large sequences up to $N = 200{,}000$ verified against Fenwick BIT).
- **Subprocess Benchmarks** (`python3.13 -P -s`, net of null control, 5 timed rounds after 1 warmup):
  - Public dev pack (3 cases): `20.0%` lower net CPU time (`1.25x` faster) and `45.1%` lower net wall time (`1.82x` faster) vs reference; `p1-practice.in` `+30.9%` faster.
  - Synthetic 10-hidden pack (10 cases, 2.69M integers across all 10 hidden categories): `21.6%` lower net CPU time (`1.28x` faster) and `32.4%` lower net wall time (`1.48x` faster) vs reference.

## Usage

```bash
MAKEFUN_INPUT_DIR=/path/to/input MAKEFUN_OUTPUT_DIR=/path/to/output python3.13 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
