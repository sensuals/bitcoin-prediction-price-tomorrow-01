import os

# Dec 3 flush range (Binance tape): high 59,640, low 50,855, a range of 8,785.
# A 38.2% retracement from the low: 50,855 + 3,356 = 54,211.
# Flush midpoint 55,248 is the supply sellers front-run; the same
# extension below the low, 47,499, is the invalidation target.
HIGH = 59640
LOW = 50855
RANGE = HIGH - LOW
RETRACE = (RANGE * 382 + 500) // 1000
TARGET = LOW + RETRACE
DOWNSIDE = LOW - RETRACE
MIDPOINT = (HIGH + LOW + 1) // 2
BOUNCE_HIGH = 53244

ENTRY = (
    f"Bitcoin closes 6 Dec 2026 at ${TARGET:,}. Papers: lattice, not "
    f"secp256k1. $1.78B longs liquidated, Dec 4 held ${LOW:,}; weekend "
    f"short-covering clears ${BOUNCE_HIGH:,}, stalls at 38.2% of ${RANGE:,} "
    f"flush (${LOW:,}+${RETRACE:,}=${TARGET:,}) as sellers front-run "
    f"${MIDPOINT:,} midpoint. Wrong below ${LOW:,}: ${DOWNSIDE:,}."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
