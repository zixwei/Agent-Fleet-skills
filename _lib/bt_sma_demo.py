"""Educational Backtrader demo: SMA(10/30) crossover on daily bars from AKShare (no orders to any broker).
usage: python bt_sma_demo.py <symbol> [us|a] [start YYYYMMDD]"""
import sys, akshare as ak, backtrader as bt, pandas as pd
sym = sys.argv[1] if len(sys.argv) > 1 else "AAPL"; mkt = sys.argv[2] if len(sys.argv) > 2 else "us"
start = sys.argv[3] if len(sys.argv) > 3 else "20240101"
if mkt == "us":
    df = ak.stock_us_daily(symbol=sym, adjust="qfq"); df["date"] = pd.to_datetime(df["date"])
else:
    df = ak.stock_zh_a_hist(symbol=sym, period="daily", start_date=start, adjust="qfq")
    df = df.rename(columns={"日期": "date", "开盘": "open", "最高": "high", "最低": "low", "收盘": "close", "成交量": "volume"})
    df["date"] = pd.to_datetime(df["date"])
df = df[df["date"] >= pd.to_datetime(start)].set_index("date")[["open", "high", "low", "close", "volume"]]
class SmaCross(bt.Strategy):
    def __init__(self): self.x = bt.ind.CrossOver(bt.ind.SMA(period=10), bt.ind.SMA(period=30))
    def next(self):
        if not self.position and self.x > 0: self.buy()
        elif self.position and self.x < 0: self.close()
c = bt.Cerebro(); c.addstrategy(SmaCross); c.adddata(bt.feeds.PandasData(dataname=df))
c.broker.setcash(100000); c.addsizer(bt.sizers.PercentSizer, percents=95)
c.addanalyzer(bt.analyzers.DrawDown, _name="dd"); c.addanalyzer(bt.analyzers.TradeAnalyzer, _name="ta")
r = c.run()[0]
print(f"{sym} bars={len(df)} {df.index[0].date()}..{df.index[-1].date()} final_value={c.broker.getvalue():.0f} (start 100000) "
      f"max_drawdown={r.analyzers.dd.get_analysis().max.drawdown:.1f}% trades={r.analyzers.ta.get_analysis().get('total',{}).get('total',0)}")
print("Historical simulation only; not a forecast or advice.")
