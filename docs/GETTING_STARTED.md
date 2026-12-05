# Getting started

## Requirements

- Python 3.9 or newer
- No third-party packages are required

## Run a performance report

From the repository root:

```bash
python tools/performance_report.py examples/sample_trades.csv
```

The tool prints a summary of closed, valid outcomes. It does not connect to an exchange or place trades.

## Input CSV format

Required column:

- `outcome`: one of `win`, `loss`, `open`, or `invalid` (case-insensitive)

Optional column:

- `net_return_pct`: net percentage return for a closed trade, if known. This field is informational in the initial version and is not used to infer outcomes.

Rows marked `open` or `invalid` are excluded from the win-rate denominator and shown separately. Blank or unknown outcomes are reported as skipped rows.

## Important interpretation

Win rate alone does not establish whether a strategy is profitable. It does not account for position sizing, fees, funding, slippage, leverage, or the relative size of wins and losses. Always inspect the underlying assumptions and a sufficiently large, representative sample.
