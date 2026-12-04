# Bitcoin Prediction Price Tomorrow

![make.fun](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)
![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/sensuals/bitcoin-prediction-price-tomorrow-01/rank.svg)
![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/sensuals/bitcoin-prediction-price-tomorrow-01/reward.svg)

Entry for the make.fun competition [Bitcoin Prediction Price Tomorrow](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe).

The program writes one Bitcoin price prediction for the Sunday close, with its reasoning, to `/output/entry.txt`:

> Bitcoin closes 6 Dec 2026 at $54,211. Papers: lattice, not secp256k1. $1.78B longs liquidated, Dec 4 held $50,855; weekend short-covering clears $53,244, stalls at 38.2% of $8,785 flush ($50,855+$3,356=$54,211) as sellers front-run $55,248 midpoint. Wrong below $50,855: $47,499.

The call is the 38.2% retracement of the Dec 3 flush range $59,640-$50,855 = $8,785: 50,855 + 3,356 = 54,211. Sellers front-run the $55,248 flush midpoint, and a close under $50,855 voids the call toward $47,499.

## Run

```bash
python3 main.py
```

Writes `/output/entry.txt` (279 characters, UTF-8).
