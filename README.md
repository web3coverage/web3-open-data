# web3coverage open data

Free datasets on the crypto and Web3 market, collected and updated by [web3coverage.com](https://web3coverage.com).

License: [CC BY 4.0](LICENSE). Free to use, including commercially. Please cite as **"Data: web3coverage"** with a link to https://web3coverage.com.

## Latest numbers

Refreshed every day from the files below.

<!-- LATEST:START -->
| | | Date |
|---|---|---|
| Open Web3 jobs | 1,200, 25% remote | 2027-01-02 |
| Bitcoin premium in Korea | +2.12% | 2027-01-01 |
| Newest Korean listing | USDGO on Upbit | 2026-12-31 |
| Next airdrop claim deadline | Grass | 2027-01-22 |
<!-- LATEST:END -->

## Research

Short summaries of our research with numbers and sources: where the biggest exchanges are licensed, crypto hacks of 2026 compared across seven trackers, prices after Korean exchange listings, Web3 hiring in December 2026. See [research/](research/).

## Datasets

### Web3 Hiring Index (`web3-hiring-index/`)

A monthly snapshot of open jobs at Web3 companies, taken from public job boards (Greenhouse, Ashby, Lever). One file per month, `YYYY-MM.csv`.

| column | meaning |
|---|---|
| section | `total`, `area` (job family), `skill`, `location`, `company` |
| name | name of the area, skill, location or company |
| roles | number of open roles |
| share_pct | share of all open roles, % |
| remote_pct | share of remote roles, % |
| median_salary_usd | median yearly salary where the posting states it |
| salary_sample | number of postings with a stated salary |

Live page: https://web3coverage.com/jobs/report

`daily.csv` is the same count day by day since 7 December 2026, for all jobs and for each job family (`total` and `area` rows). It has the columns above plus `date` (UTC). Days without a snapshot are missing, not filled in.

`YYYY-MM-seniority-remote.csv` covers the same jobs by seniority and by where remote candidates may live. Added after a reader asked for it.

| section | meaning |
|---|---|
| level | seniority; `not stated` if the posting does not say |
| remote | remote roles: all, with a stated region, and open to the USA only |
| remote_region | countries or regions named in remote postings; one job can name several, so shares add up to more than 100% |

Levels and regions are extracted from the job text by an AI model and can contain errors. `share_pct` for `level` and `remote` is the share of the group: all jobs, all remote jobs, or remote jobs with a stated region for `USA only` and `remote_region`.

### Crypto exchange licence registries (`exchange-registries/`)

Official regulator lists of crypto exchanges for 10 jurisdictions (India, Turkey, Indonesia, EU MiCA, Kenya, Pakistan, Thailand, Kazakhstan, Uzbekistan, Brazil) in one CSV, with the source of every row. Details in `exchange-registries/README.md`.

Live page: https://web3coverage.com/en/exchanges

### Korea premium, daily (`korea-premium/`)

How much more BTC and USDT cost on Upbit than abroad, one row per day since September 2026, plus the Coinbase premium. Details in `korea-premium/README.md`.

Live chart: https://web3coverage.com/en/premium

### Korean exchange listings (`korea-exchange-listings/`)

New KRW listings on Upbit and Bithumb and how the price moved after listing. Prices come from the exchanges' public APIs. The base price is the volume-weighted average price (VWAP) of the first trading day, because the opening auction price is often far off.

| column | meaning |
|---|---|
| exchange | `upbit` or `bithumb` |
| symbol, name | coin |
| listing_date | first trading day (UTC) |
| day1_vwap_krw | VWAP of the first day, KRW |
| day1_high_pct | day 1 high vs base, % |
| day1_close_pct | day 1 close vs base, % |
| day7_pct, day30_pct | close on day 7 / day 30 vs base, % (empty if not reached yet) |
| days_listed | days since listing at export time |
| now_pct | last price vs base, % |

Live pages: https://web3coverage.com/listings and https://web3coverage.com/premium

## Examples

[examples/korea_listings_after_a_month.py](examples/korea_listings_after_a_month.py) reads the listings table and shows where coins traded 30 days after an Upbit or Bithumb listing. Python 3.9+, no packages. The table keeps a rolling window of about 200 days, so the numbers move.

## Updates

Every day: Korean listings, Korea premium, airdrops and the daily hiring series. Each month: a new hiring index file. The licence registries are updated by hand when regulators change their lists.

Found a mistake or need another cut of the data? [Open an issue](https://github.com/web3coverage/web3-open-data/issues).
