# V3.2 · Straight locking Ethernet breakout

15 December 2026 · DarkNESS sLTA · First prototype build

[Stock-pin project](stock-pins/kicad/gecko-ethernet-breakout.kicad_pro) · [Assembly BOM](stock-pins/kicad/BOM.csv) · [Base PCB](gecko-ethernet-breakout.kicad_pcb) · [Schematic PDF](../../docs/v3-2v-schematic.pdf) · [Six layers](../../docs/v3-2-layers.png) · [Change report](../../docs/v3-2v-review.md)

![V3.2 outward face with locking Gecko on the left and two bypass capacitors near pins 9 and 10 on the right](../../docs/v3-2-board.png)

**Selected for the first build.** The project owner confirmed clearance for the vertical connection on 15 December. J2 is the straight [G125-MV11005L1P](https://www.harwin.com/products/G125-MV11005L1P). Use the [G125-2041096L0 cable housing](https://www.harwin.com/products/G125-2041096L0). The mating axis is normal to the outward face. The nominal stack from the parent is 2.50 + 1.60 + 7.90 = 12.00 mm before bend space. Check full insertion, access to both latches, strain relief and removal with the actual harness. The supplied Draft A ICD still specifies the right-angle connector. Resolve that difference before release.

## Assembly hold point

**Fit both insulating supports or guide dowels in the former shell holes before any J1 pin enters the parent.** Both guides must already pass through H1/H2 and the parent while the pin tips are clear. Keep the assembly unpowered. Loose posts on the parent alone can miss the edge of a reversed breakout.

1. Locate the bottom-side HFJT1-1G01RL MagJack by part and physical location. This is **J1400 on the parent PCB, J19 on its schematic and BOM**. Avoid using PCB designator J19 as the removal instruction. Photograph pin 1. Record unpowered J1400.9 to J1400.10 resistance before removal, including meter polarity and settling time. Follow the parent owner's rework process. Preserve the existing bias, termination, decoupling, shield separation and RTD.
2. **Use the [Mill-Max 5137 assembly](stock-pins/README.md).** Seat the ten heads on the outward face and solder from the underside. Leave the tails untrimmed. Check that the pins enter a ten-hole gauge together. The cut-pin guide in the mechanical study has a shallower stop and will interfere with the stock pins.
3. **Stop before insertion.** Match the dot at J1.1 to J1400.1. Check both staggered rows and verify H1 → shell 11 and H2 → shell 12. Use two sufficiently long insulating pilots and restrain the board until both ends of each pilot engage. Restrain the pilots against withdrawal during descent. Prove this sequence on a dummy parent with a deliberate reversed presentation first. If either guide can be bypassed, stop and correct the fixture. Never force the leads or pull the boards together with screws.
4. With both guides engaged, lower the breakout squarely to its measured spacers. Maintain alignment while installing the insulated fasteners. Do not contact PHYSHIELD electrically. Support the assembly, turn it over and solder from the parent TOP using the agreed alloy and thermal profile. Inspect both faces of the daughter before closure. Validate hidden joints, fill, cleaning and absence of reflow damage by inspection, X-ray and coupon section as appropriate.
5. **Before power**, verify the pin map by continuity to the corresponding parent pads, the expected transformer winding connections, absence of unintended ground or shield bonds, and J1400.9 to .10 resistance using the original meter setup. Compare with the pre-removal record after the capacitors settle. Stop on a new low-resistance path or unexplained difference. A 180° reversal places T1's primary across the PHY supply and ground. Correct any issue before applying power.

## Contact map

Read the outward face with J2 to the left. J2's left column reads **10, 9, 8, 7, 6** from top to bottom. The right column reads **5, 4, 3, 2, 1**. The square land and dot mark 1 at lower right. Check the housing drawing and continuity by contact number when terminating the cable.

| Pair | J1 + / − | J2 + / − |
| --- | --- | --- |
| A | 1 / 2 | 1 / 2 |
| B | 3 / 6 | 4 / 5 |
| C | 4 / 5 | 9 / 10 |
| D | 7 / 8 | 6 / 7 |

J1.9 feeds PHY_AVDD0_CT. J1.10 is P10_SLTA_GND. C102 and C103 bypass only these two nets. C101 remains the termination capacitor. J2.3 and J2.8 share PC2_GND with no DC bond to sLTA ground on the breakout. Confirm both returns at the actual PC2.3 X6 end. No PoE.

![Underside of the V3.2 board, without the proposed carrier and foot](../../docs/v3-2v-underside.png)

## Fabrication controls

**Finished board thickness 1.60 ±0.10 mm at J2.** The F.Fab note and schematic specify this target. [Harwin DRG-00182](https://www.harwin.com/api/download?document=https%3A%2F%2Fcontent.harwin.com%2Fm%2F62fd8add13144f50%2Foriginal%2FDRG-00182-Technical-Drawing-Datasheet-G125-MVXXX05LXP-pdf.pdf) identifies the 3.00 mm tail and 1.6 mm L1 latch. The ±0.10 mm procurement tolerance is a project proposal. Have the fabricator confirm the finished stack and measure first articles. Test full barb engagement at the supplied thickness extremes.

- Maintain the six copper layers, controlled 100 Ω differential target and transformer keepouts. Get the fabricator's stack calculation and coupon data. The listed copper and dielectric dimensions sum to 1.5544 mm, inside the target band. Resolve the finished build with the fabricator before ordering.
- J2 uses ten Ø0.55 plated contact holes and two unsoldered, non-plated 1.90 × 1.00 mm slots spaced 7.50 mm apart. Verify slot registration and the four existing 0.275 mm minimum slot-to-end-pad allowances. The perimeter clearance remains 0.50 mm.
- The 0.30 mm inter-domain rule applies on every copper layer. The system isolation requirement, creepage, withstand test, materials and assembly process are open. No high-voltage or flight rating is claimed.
- The [base BOM](BOM.csv) represents J1 as one footprint. The [assembly BOM](stock-pins/kicad/BOM.csv) identifies ten Mill-Max pins. H1 and H2 are mounting holes. The integrator fits the insulated hardware.

## Recheck

Run `python tools/check.py --project-dir variants/V3.2-vertical` from the repository root. The [change report](../../docs/v3-2v-review.md) describes the routing checks and remaining bench tests.

## Fabrication files

The [bare PCB ZIP](../../fabrication/V3.2V/DarkNESS-V3.2V-PCB.zip) contains the same copper, mask, legend, outline and drills for both pin assemblies. Use the [stock-pin project](stock-pins/README.md) for the prototype.

**Cut-pin study only.** The [original assembly ZIP](../../fabrication/V3.2V/DarkNESS-V3.2V-assembly.zip), [build drawing](../../output/pdf/DarkNESS-V3.2V-build.pdf) and [guide study](mechanical/README.md) describe the earlier cut-to-length pins. Their cutting instructions and guide stop do not apply to the Mill-Max assembly.
