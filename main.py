import os

# Saturday Dec 5 leg (CoinGlass daily candle): high 45,937 to low 41,777,
# a leg of 4,160, after Friday Dec 4 closed at 45,500 (Binance).
# Sunday short-covering halves the Saturday leg:
# (45,937 + 41,777) / 2 = 43,857, stalling 1,643 under Friday's close
# as sellers defend it while ETFs are shut. The symmetric half-leg
# extension below the low is 39,697; reclaiming Friday's close opens
# the symmetric extension above the high, 48,017.
SAT_HIGH = 45937
SAT_LOW = 41777
LEG = SAT_HIGH - SAT_LOW
HALF_LEG = LEG // 2
TARGET = (SAT_HIGH + SAT_LOW) // 2
FRIDAY_CLOSE = 45500
STALL_GAP = FRIDAY_CLOSE - TARGET
DOWNSIDE = SAT_LOW - HALF_LEG
UPSIDE = SAT_HIGH + HALF_LEG

ENTRY = (
    f"BTC Dec 6 close: ${TARGET:,}. Saturday ${SAT_HIGH:,}→"
    f"${SAT_LOW:,} (Reuters -13.8%); Friday closed ${FRIDAY_CLOSE:,}. "
    f"Shorts cover half: (${SAT_HIGH:,}+${SAT_LOW:,})/2, stalls "
    f"${STALL_GAP:,} under ${FRIDAY_CLOSE:,}, sellers defend it, "
    f"ETF shut, Fear 3. Below ${SAT_LOW:,}: ${DOWNSIDE:,} "
    f"(${SAT_LOW:,}-${HALF_LEG:,}); above ${FRIDAY_CLOSE:,}: "
    f"${UPSIDE:,} (${SAT_HIGH:,}+${HALF_LEG:,})."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
