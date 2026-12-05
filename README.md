# Open Crypto Intelligence Africa

**Open, explainable tools for cryptocurrency market literacy, trading-risk analysis, and transparent performance reporting.**

This independent public-interest project is being developed from Ghana to make practical market-analysis concepts easier to inspect, understand, and reuse.

## Why this project

Retail participants often encounter trading claims that are difficult to verify and risk explanations that are hard to understand. This project aims to publish small, auditable tools and educational material that help people:

- calculate and interpret basic trading performance metrics;
- understand how position size and stop distance affect potential loss;
- inspect assumptions and limitations instead of relying on unexplained scores;
- learn about market risk without being promised returns.

## Initial public prototype

The first release focuses on **offline, reproducible analysis**:

- a CSV-based trade-performance report;
- documented outcome definitions and exclusions;
- a clearly labelled synthetic example dataset;
- tests that make calculations independently verifiable.

No exchange connection, trading execution, wallet connection, user account, or live signal feed is included.

## Project principles

1. **Transparency:** publish formulas, assumptions, and limitations.
2. **Safety:** no profit guarantees, personalized recommendations, or automated execution.
3. **Privacy:** examples use synthetic data; never commit credentials, customer records, or private production data.
4. **Accessibility:** keep the tools lightweight and usable on ordinary devices.
5. **Public benefit:** tools should remain useful without a paid BagChaser subscription.

## Relationship to BagChaser

This is a separate open-source public-interest project informed by practical experience building BagChaser Futures Scanner. It is not the BagChaser production scanner and does not contain proprietary strategies, customer information, credentials, or production infrastructure.

The commercial BagChaser product and this public project are maintained separately. Public tools are intended to stand on their own.

## Getting started

The initial tools use Python's standard library. See [docs/GETTING_STARTED.md](docs/GETTING_STARTED.md).

## Status

Early prototype. Calculations and documentation are being developed and reviewed. Do not use this project as a basis for live trading decisions.

## Disclaimer

This project is for education and research only. It is not investment, financial, legal, or tax advice; it does not recommend buying or selling any asset; and it does not guarantee accuracy or trading results. Cryptocurrency trading, especially leveraged trading, can result in substantial or total loss. Users are responsible for independently checking calculations and making their own decisions.

## License

MIT. See [LICENSE](LICENSE).
