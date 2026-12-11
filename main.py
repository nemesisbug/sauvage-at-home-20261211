import os
from pathlib import Path

TEXT = """SAUVAGE-INSPIRED HOME BLEND (not Dior's formula)
For 30 ml at about 15% perfume oils: 4.5 ml oils + 25.5 ml perfumer's alcohol (190-proof).
Oils: Calabrian bergamot FCF 1.2 ml; Sichuan pepper 0.4 ml; lavender 0.9 ml; star anise 0.2 ml; ambroxan (10% in alcohol/IPM) 1.3 ml; perfumery vanilla 0.5 ml.
Order: add ambroxan and vanilla to the alcohol and swirl; add lavender, pepper, and anise; add bergamot last. Cap and shake gently.
Macerate 14 days in a cool, dark place, shaking daily; rest 48 hours and filter only if cloudy. Final dilution: about 15%, eau de parfum strength.
Safety: patch-test for 24 hours and stop if irritated. Alcohol is flammable—keep away from flame and heat, ventilate, and keep from eyes, children, and pets. Store capped, upright, cool, and dark; use within 6 months."""


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
