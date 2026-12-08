import os

FORMULA = "DAILY SOLANA RESEARCH LOOP — 06:00 UTC, hourly refresh. 1) Helius webhooks stream mints/swaps, RPC confirms; Birdeye prices/vol, DexScreener pairs, Jupiter depth. 2) Filter: 24h vol >$500k, liquidity >$100k, holders +5%/day, top 10 <35%, dev <10% supply. 3) Score 0–10: momentum 40%, liquidity 30%, holders 30%; ≥7 alerts; GPT-4o-mini writes the 18:00 digest. 4) Telegram: sev-1 instant, rest batched; dedupe per mint, 6h cooldown, max 5/day, quiet 00:00–06:00 UTC except sev-1. 5) Retry 3x backoff; gaps → skip + log; 3 straight failures → PagerDuty; batch Birdeye, $50/mo cap, pause at 80%."

def main():
    if not 1 <= len(FORMULA) <= 600:
        raise SystemExit(f"formula is {len(FORMULA)} chars, must be 1-600")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {path}: {len(FORMULA)} characters")

if __name__ == "__main__":
    main()
