# web3coverage open data

Free datasets on the crypto and Web3 market, collected and updated by [web3coverage.com](https://web3coverage.com).

License: [CC BY 4.0](LICENSE). Free to use, including commercially. Please cite as **"Data: web3coverage"** with a link to https://web3coverage.com.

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

## Updates

The hiring index gets a new file each month. The listings file is refreshed regularly.
