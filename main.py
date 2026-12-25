"""Kitchen Perfumery: inspired-by Santal 33 formula.

Deterministic, standard-library only. Writes the formula text to
/output/entry.txt for the make.fun gate (1-1000 UTF-8 characters).
"""

from pathlib import Path

ENTRY = """Santal 33-inspired kitchen perfumery (10.00 g concentrate)
Top (0.80 g): cardamom oil 0.20 g; Hedione 0.60 g.
Heart (1.70 g): violet leaf absolute (10%) 0.20 g; alpha-isomethyl ionone 0.50 g; Iso E Super 1.00 g.
Base (7.50 g): Polysantol 3.00 g; Ebanol 1.50 g; Javanol 0.30 g; cedarwood Virginia 0.70 g; Ambroxan (10%) 0.50 g; ethylene brassylate 1.40 g; isobutyl quinoline (10%) 0.10 g.
Dilution: stir concentrate into 48.82 g perfumer's alcohol = 58.82 g at 17% by weight.
Method: weigh base, heart, then top into glass; swirl until clear, add alcohol, cap and shake gently. Macerate sealed, cool and dark, 2-4 weeks, shaking gently the first 3 days; rest 48 hours, filter only if cloudy, then bottle.
Safety: patch-test finished perfume on intact inner forearm, wait 24 hours; keep off broken/irritated skin, stop if irritation occurs. Use potent materials only at stated dilutions, external use only, alcohol is flammable; keep away from flame.
"""


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError(f"entry gate failed: {len(text)} characters")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
