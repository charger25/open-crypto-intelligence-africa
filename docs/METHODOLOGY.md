# Performance methodology

## Scope

The initial report calculates a simple outcome-based win rate from a user-provided CSV file. It is an offline educational utility, not a signal validator or a claim about any trading service.

## Definitions

- **Win:** a closed trade explicitly labelled `win`.
- **Loss:** a closed trade explicitly labelled `loss`.
- **Open:** a trade that has not reached a final outcome.
- **Invalid:** a record explicitly excluded by the dataset owner under documented rules.

## Formula

`win_rate_pct = wins / (wins + losses) * 100`

Only wins and losses form the denominator. Open and invalid records are reported separately and excluded. Unknown or blank labels are skipped and counted.

## Limitations

- The tool trusts labels supplied in the CSV; it does not independently verify fills or market prices.
- Win rate does not measure average win, average loss, expectancy, drawdown, or risk-adjusted return.
- Fees, funding, spread, slippage, partial fills, and leverage may materially change real results.
- Small, selectively collected, or unrepresentative samples can mislead.
- Comparisons require consistent definitions and collection windows.

Future extensions must publish formulas, assumptions, limitations, and tests before presenting results.
