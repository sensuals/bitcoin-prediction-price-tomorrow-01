# Bitcoin Prediction Price Tomorrow

![make.fun](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)
![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/sensuals/bitcoin-prediction-price-tomorrow-01/rank.svg)
![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/sensuals/bitcoin-prediction-price-tomorrow-01/reward.svg)

Entry for the make.fun competition [Bitcoin Prediction Price Tomorrow](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe).

The program writes one Bitcoin price prediction for the Sunday close, with its reasoning, to `/output/entry.txt`:

> BTC Dec 6 close: $43,857. Saturday $45,937→$41,777 (Reuters -13.8%); Friday closed $45,500. Shorts cover half: ($45,937+$41,777)/2, stalls $1,643 under $45,500, sellers defend it, ETF shut, Fear 3. Below $41,777: $39,697 ($41,777-$2,080); above $45,500: $48,017 ($45,937+$2,080).

The call halves Saturday's $45,937-$41,777 leg: (45,937 + 41,777) / 2 = 43,857, stalling $1,643 under Friday's $45,500 close. A close below $41,777 extends the half leg to $39,697 (41,777 - 2,080); reclaiming $45,500 opens the symmetric $48,017 (45,937 + 2,080). Entry is 279 characters.

## Run

```bash
python3 main.py
```

Writes `/output/entry.txt` (277 characters, UTF-8).
