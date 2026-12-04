import os

# Coinbase Dec 3 range: open 58,857, breakdown low 52,033.
# Midpoint (58,857 + 52,033) / 2 = 55,445; the breakdown-hour shelf
# printed at 55,883, which is 438 above the midpoint.
OPEN_PRICE = 58857
LOW_PRICE = 52033
SHELF = 55883
TARGET = (OPEN_PRICE + LOW_PRICE) // 2
SHELF_GAP = SHELF - TARGET

ENTRY = (
    f"Bitcoin closes Sunday at ${TARGET:,}, midpoint of Coinbase's Dec 3 fall "
    f"from ${OPEN_PRICE:,} to ${LOW_PRICE:,}. Quantum warnings moved 200 dormant BTC, no "
    f"signature break shown; buyers held $52,000; weekend short-covering "
    f"stalls ${SHELF_GAP} under ${SHELF:,} shelf. A close under $52,000 voids it to $48,000."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
