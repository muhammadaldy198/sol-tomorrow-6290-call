import os

CALL = (
    "SOL closes tomorrow at $62.90: 79.2% of perp accounts are still long "
    "and paying +0.01%/8h funding into a -6.3% slide, so thin weekend books "
    "sweep the $63.80 long-liquidation cluster toward Dec 3's $62.35 flush "
    "low with zero ETF bid. Wrong on a 4h close above $66.50."
)

assert 1 <= len(CALL) <= 300
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CALL)
