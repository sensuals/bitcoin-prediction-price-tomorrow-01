import os

# Friday Dec 4 leg: high 53,528 to low 47,410, a leg of 6,118.
# Short-covering halves the leg: (53,528 + 47,410) / 2 = 50,469.
# The broken Dec 3 low 50,855 caps the bounce 386 above the call;
# the symmetric half-leg extension below the low is 44,351, and
# reclaiming 50,855 opens the 52,900 realized price.
FRIDAY_HIGH = 53528
FRIDAY_LOW = 47410
LEG = FRIDAY_HIGH - FRIDAY_LOW
HALF_LEG = LEG // 2
TARGET = (FRIDAY_HIGH + FRIDAY_LOW) // 2
BROKEN_LOW = 50855
STALL_GAP = BROKEN_LOW - TARGET
DOWNSIDE = FRIDAY_LOW - HALF_LEG
REALIZED_PRICE = 52900  # aggregate cost basis of all coins

ENTRY = (
    f"BTC Dec 6 close: ${TARGET:,}. Friday high ${FRIDAY_HIGH:,}→"
    f"${FRIDAY_LOW:,}: $663M liquidated, 80% long, record $4B losses, "
    f"Fear 3. Shorts cover half: (${FRIDAY_HIGH:,}+${FRIDAY_LOW:,})/2, "
    f"stalls ${STALL_GAP:,} under broken ${BROKEN_LOW:,} as ETF outflows "
    f"pause. Below ${FRIDAY_LOW:,}: ${DOWNSIDE:,} "
    f"(${FRIDAY_LOW:,}-${HALF_LEG:,}); above: ${REALIZED_PRICE:,} "
    f"realized price."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
