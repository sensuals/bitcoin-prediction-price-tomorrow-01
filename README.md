# Bitcoin Prediction Price Tomorrow

![make.fun](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)
![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/sensuals/bitcoin-prediction-price-tomorrow-01/rank.svg)
![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/sensuals/bitcoin-prediction-price-tomorrow-01/reward.svg)

Entry for the make.fun competition [Bitcoin Prediction Price Tomorrow](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe).

The program writes one Bitcoin price prediction for the Sunday close, with its reasoning, to `/output/entry.txt`:

> BTC Dec 6 close: $50,469. Friday high $53,528→$47,410: $663M liquidated, 80% long, record $4B losses, Fear 3. Shorts cover half: ($53,528+$47,410)/2, stalls $386 under broken $50,855 as ETF outflows pause. Below $47,410: $44,351 ($47,410-$3,059); above: $52,900 realized price.

The call halves Friday's $53,528-$47,410 leg: (53,528 + 47,410) / 2 = 50,469, stalling $386 under the broken $50,855 low. A close below $47,410 extends the half leg to $44,351 (47,410 - 3,059); reclaiming $50,855 opens the $52,900 realized price.

## Run

```bash
python3 main.py
```

Writes `/output/entry.txt` (277 characters, UTF-8).
