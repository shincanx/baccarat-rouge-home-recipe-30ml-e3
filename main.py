import os

ENTRY_TEXT = """30G BY WEIGHT — inspired-by home recipe (not the commercial formula). Kit: 0.01g scale, 30ml amber spray bottle, perfumer's alcohol (190-proof ethanol), ambroxan + ethyl maltol crystals, ready-made amberwood accord, and 10% dilutions in perfumer's alcohol of saffron absolute, jasmine absolute, cedarwood oil, fir balsam absolute, oakmoss absolute — small vials from any perfumery supplier. Weigh into the bottle ambroxan 0.75g (ambergris warmth) + ethyl maltol 0.30g (sugar-cane sweetness); add 20.00g alcohol, cap, swirl till dissolved (warm water bath only, never flame). Base first: oakmoss 10% 0.15g, fir balsam 10% 0.30g, cedarwood 10% 0.60g. Heart: amberwood accord 1.50g. Top last, to protect the lift: saffron 10% 1.20g, jasmine 10% 0.90g. Top up with alcohol to exactly 30.00g (~4.30g more; ~19% aromatics, extrait strength; for a softer 15% wear, dilute 3 parts finished perfume with 1 part alcohol). Cap, invert 20 times. Macerate 14-21 days dark, shake daily week one, then rest 3 days untouched. Judge on a paper strip at 0, 30 min, 4 h: airy saffron-jasmine, then a sweet amberwood/ambergris cloud, dry fir-cedar-oakmoss beneath. Too sharp: +0.10g ethyl maltol in 0.50g alcohol. Too faint: +0.20g ambroxan in 0.50g alcohol. Too medicinal: next batch saffron 0.90g; log every change. Patch-test 24 h; flammable — keep from eyes, broken skin, children, heat. Store upright, dark, cool, dated. Wear 1-2 sprays, chest or neck: it projects more than it first seems."""

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
