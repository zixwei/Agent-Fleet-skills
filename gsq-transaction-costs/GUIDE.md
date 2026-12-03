---
name: gsq-transaction-costs
description: Use when adding transaction costs to a gs_quant backtest action: ConstantTransactionModel, ScaledTransactionModel (by notional or risk), AggregateTransactionModel, plus backtest best practices.
---

> **Source:** adapted from Goldman Sachs' official `gs_quant` package v2.2.1 (Apache-2.0),
> `gs_quant/skills/gs-quant-overview/` — https://github.com/goldmansachs/gs-quant . Original text kept below.
>
> **Run code with the isolated venv:** `/workspace/stock-skills/gs-quant/.venv/bin/python script.py` (or `/workspace/stock-skills/gs-quant/.venv/bin/python -c "..."`). Never use system python, never `pip install` into it.
>
> **Credentials:** 🔒 The cost model objects are local, but they only take effect inside a gs_quant backtest, which needs a Marquee account.
> Never print, log, or hard-code `client_id` / `client_secret`; read them from environment variables (e.g. `GS_CLIENT_ID`, `GS_CLIENT_SECRET`) only if the user has supplied them.

> **Cross-references:** the original text refers to sibling files by name. Map them to Grok Bot skills:
> - `pricing.md` → skill `gsq-pricing`
> - `instruments.md` → skill `gsq-instruments`
> - `results.md` → skill `gsq-results`
> - `datasets.md` → skill `gsq-datasets`
> - `backtesting.md` → skill `gsq-backtesting`
> - `errors.md` → skill `gsq-errors`
> - `measure.md` → skill `gsq-measure`
> - `backtesting.md` section 8 (Transaction Costs) → skill `gsq-transaction-costs`

---

# gs_quant Backtesting Guide — excerpt (sections 8–9)

## 8. Transaction Costs

Actions accept `transaction_cost` and `transaction_cost_exit` parameters.

### ConstantTransactionModel — Fixed Cost

```python
from gs_quant.backtests.backtest_objects import ConstantTransactionModel

action = AddTradeAction(
    instrument,
    trade_duration='1m',
    transaction_cost=ConstantTransactionModel(500),
    transaction_cost_exit=ConstantTransactionModel(250),
)
```

### ScaledTransactionModel — Proportional Cost

Scale by instrument attribute or risk measure:

```python
from gs_quant.backtests.backtest_objects import ScaledTransactionModel
from gs_quant.risk import Price

# By notional: cost = notional_amount x 0.0001 (1bp)
action = AddTradeAction(
    instrument,
    trade_duration='1m',
    transaction_cost=ScaledTransactionModel(scaling_type='notional_amount', scaling_level=0.0001),
)

# By risk measure: cost = |Price| x 0.01 (1% of premium)
action = AddTradeAction(
    instrument,
    trade_duration='1m',
    transaction_cost=ScaledTransactionModel(scaling_type=Price, scaling_level=0.01),
)
```

### AggregateTransactionModel — Combine Models

```python
from gs_quant.backtests.backtest_objects import (
    AggregateTransactionModel,
    ConstantTransactionModel,
    ScaledTransactionModel,
)

# Total cost = fixed $100 + 0.5bp of notional
combined = AggregateTransactionModel(
    transaction_models=(
        ConstantTransactionModel(100),
        ScaledTransactionModel('notional_amount', 0.00005),
    ),
    # aggregate_type defaults to TransactionAggType.SUM; also supports MAX, MIN
)
action = AddTradeAction(instrument, trade_duration='1m', transaction_cost=combined)
```

Transaction costs appear in `backtest.result_summary` as the `'Transaction Costs'` column (cumulative) and are included in `'Total'`.

---

## 9. Best Practices

- **Always set `premium=0` on FX options** — see `instruments.md` for details
- **Match trade_duration to trigger frequency** for roll strategies (e.g. `'1m'` + `'1m'`)
- **Use `'expiration_date'`** to hold options until expiry
- **Order triggers correctly** — entry before hedge: `Strategy(None, [entry_trigger, hedge_trigger])`
- **Order actions within a trigger** — exit before add: `PeriodicTrigger(trig_req, [exit_action, add_action])`
- **Name your instruments** — names appear in trade_ledger and aid debugging
- **`frequency='1b'`** for daily P&L; trigger frequency and evaluation frequency are independent

---
