"""Letter to My Future Self: Trust the Plan, Not the Panic — make.fun entry for u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc.

Writes one original line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

LINE = 'Dear future me, remember the night you panic-sold at the bottom, hands shaking over the sell button, and swore off every green candle forever — the lesson was never to fear the market, it was to write your plan down before the fear arrives. So next time the chart bleeds red, read this first, breathe, and trust the plan, not the panic. Love, past you.'

def main():
    # Mirror the competition gate: entry.txt must be 1-500 chars, not only whitespace.
    assert 1 <= len(LINE) <= 500 and LINE.strip(), "LINE fails the 1-500 char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
