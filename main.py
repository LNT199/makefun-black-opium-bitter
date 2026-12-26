"""Print a small-batch perfume recipe featuring bitter coffee and vanilla."""

from pathlib import Path

entry = """50.00g at 18% oils: 9.00g concentrate + 41.00g perfumer's alcohol; 0.01g scale, 50ml amber glass.
Base 5.70g: black coffee CO2 2.40, vanilla absolute 2.40, patchouli 0.60, cedarwood 0.30.
Heart 2.10g: jasmine absolute 1.20, orange blossom absolute 0.90.
Top 1.20g: pear accord 0.70, pink pepper 0.50.
Coffee+vanilla are 53% of the oils; florals and pear are capped, so it reads bitter gourmand, not dessert.
Method: alcohol first; stir in base, then heart, top last. Cap, shake 30 seconds. Macerate dark and cool 14 days, shaking daily; chill 48 hours, paper-filter, cure 7 more days.
Day-7 gate: on a blotter at 30 minutes, coffee must arrive before vanilla. If dessert comes first, add 0.20g coffee CO2 + 0.91g alcohol and restart the 7-day cure; if coffee is harsh, add no vanilla, just cure 7 more days.
Patch-test one spray inside the elbow, wait 24 hours, stop if red or itchy. External use only; keep from eyes and flame; check each supplier's IFRA leave-on limit."""

if __name__ == "__main__":
    print(entry)
    try:
        Path("/output/entry.txt").write_text(entry, encoding="utf-8")
    except OSError:
        pass
