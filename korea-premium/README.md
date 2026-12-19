# Korea premium (kimchi premium), daily

How much more Bitcoin and USDT cost on Upbit, the largest Korean exchange, than abroad. One row per day (UTC), file `kimchi-premium-daily.csv`, updated daily.

| column | meaning |
|---|---|
| date | day, UTC |
| btc_premium_pct | BTC price on Upbit (KRW) vs BTC/USDT on Binance converted to KRW, % |
| usdt_premium_pct | USDT price on Upbit vs the KRW/USD rate, %; shows the local demand for dollars |
| coinbase_premium_pct | BTC on Coinbase (USD) vs Binance (USDT), %; empty before hourly tracking started |

Days before hourly tracking use daily closes (Upbit and Binance candles, KRW rate from the Bank of Russia cross rate). Later days use the last hourly reading of the day.

Live chart: https://web3coverage.com/en/premium

License: CC BY 4.0, "Data: web3coverage".
