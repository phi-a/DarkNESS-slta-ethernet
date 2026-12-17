# V3.2 cut-pin and support study

**The prototype uses [Mill-Max 5137 pins](../assembly/README.md).** This study covers cut pins and the optional carrier. Its 5.391 mm stop is too shallow for the 6.020 mm stock tails below the daughterboard. Both configurations require [both guides to engage before any pin enters the sLTA](../docs/assembly.md#assembly-hold-point).

![Dimensioned outward plan, J1 carrier and vertical pin section](fit-study.png)

[Vector drawing](fit-study.svg) · [Guide fit](V3.2V-guide-fit.step) · [Carrier fit](V3.2V-coupon-fit.step) · [Carrier, pins and foot](carrier-pins-foot.step) · [Individual pins](J1-pins.step)

All dimensions are in mm. The plan uses KiCad board coordinates. X increases rightward and Y downward. STEP uses X, −Y and Z with the breakout B face at Z = 0. The daughter extends to +1.60 and the nominal parent spans −2.50 to −4.591. The stand-alone jig has its own local origin on the stop face. The fit models use the PCB's drilled outline, nominal thicknesses and simplified bodies. The rectangular dummy includes the 14 parent J1400 holes only.

## Option 1 · removable guide

Use the [guide STEP](J1-removable-guide.step) with a flat, clean non-wetting stop. Its 30 × 24 base is 3.291 deep. A 2.10 rise gives a nominal seat-to-stop height of 5.391. Ten Ø0.60 bores have an entry flare. Two Ø1.45 pegs locate the breakout at H1/H2. The guide shown here increases the old nominal 5.10 stop height by 0.291 for the longer leads. Confirm the jig material, thermal limits and release method with the assembler. Permanent H1/H2 hardware is absent during this step.

1. Measure the parent at the pad field, daughter and actual spacers. Choose straight, deburred Ø0.50 hard brass or phosphor-bronze pins with a solderable finish acceptable for the assembly process. Confirm finish, straightness and cut quality. Set stop height and length below.
2. Seat the fully populated daughter outward side up on the guide. Check peg engagement, B-side clearance and the J1 pin-1 mark. Seat pins 1 and 10 against the stop, load the remaining eight, check all tips and tack the ends. Recheck square seating before soldering the rest from the outward face.
3. Cool in position and lift straight off. Inspect both sides, clean, and check projection and squareness against a ten-hole gauge made to the approved parent minimum finished size and position limits. All ten should enter together without bending or force. The fit STEP gives 0.70 nominal separation to C101 and 0.05 radial pin clearance in the guide.
4. Use the separate, long insulated pilots for installation. The short jig pegs stay in the jig. With the parent and daughter aligned, a guide protruding more than the longest measured lead plus the breakout thickness and handling allowance can engage both boards while all leads are still clear. Use an installation fixture that maintains this engagement. Verify on the dummy that the reversed assembly cannot descend.

## Lead length and tolerance budget

| Quantity | Nominal | Set from |
| --- | ---: | --- |
| Daughter thickness | 1.600 | Finished coupon including the seat surfaces |
| Gap | 2.500 | Measured spacer stack at the pin field |
| Parent thickness | 2.091 | Parent drawing, verify locally |
| Parent TOP projection | 0.800 | Proposed visible end for inspection |
| Daughter outward projection | 0.500 | Proposed visible end for inspection |
| Guide seat to stop | **5.391** | Gap + parent thickness + parent projection |
| Cut length | **7.491** | Stop height + daughter thickness + daughter projection |

These targets are for fit trials. Obtain the assembler's accepted limits for lead protrusion, burrs, joint fill, coplanarity and fit before fixing the cut length. Do not infer dimensions from KiCad's exported board solid.

With stop height S, cut length L, gap g and local thicknesses tₚ and td, the parent projection is S − g − tₚ and the outward projection is L − S − td. For an illustrative unmeasured lot, take stop ±0.020, gap ±0.100, parent ±0.209, incremental bow ±0.086, daughter ±0.100 and cut ±0.050. Worst-case parent projection is **0.385 to 1.215** and outward projection is **0.330 to 0.670**. These are assumed process variations for sensitivity analysis. If the measured gap includes local bow, count that contribution once.

Nominal radial room is 0.050 in the jig, 0.100 in the daughter, 0.060 in the carrier and 0.1945 in the 0.889 parent holes. Example only, if the parent hole loses 0.076 and the lead gains 0.010 in diameter, radial room falls to 0.1515. A combined radial error of 0.020 fixture position + 0.050 play + 0.050 bow + 0.050 hole position = 0.170 exceeds that allowance. The example does not demonstrate interchangeability. Measure completed pin fields and use the full-pattern gauge before approaching the parent.

## Optional permanent parts

The [carrier](J1-carrier.step) is an insulating 4.75 × 14.00 × 2.50 plate concept. Trial material is unplated, unclad FR-4 or suitable polyimide laminate. Qualify machining, cleanliness, temperature and outgassing for the intended use. Ten Ø0.62 through bores follow J1 exactly. In the two columns, centers are X = 119.812 for odd pins and 117.272 for even pins. Y = 102.286 + 1.270 × (pin number − 1). The relieved web is 1.60 thick with 0.45 clearance on each face. Keep solder out of the bores. Inspect fillet height and clean first, then trial-fit the carrier over the finished free pins. Stop if it traps flux, binds, rocks or loads a joint.

The original X = 116.00 edge would overlap C101's land by 0.30. Moving the edge to X = 116.65 for the full length leaves 0.35 to that land. The opposite edge is at 121.40, 0.19 from the PCB edge. The left bore wall is 0.312 nominal. Check both dimensions against machining and placement tolerances.

| Feature | X interval | Y interval |
| --- | --- | --- |
| Plate envelope | 116.65–121.40 | 101.00–115.00 |
| Seat 1, both faces | 117.22–117.91 | 101.96–102.48 |
| Seat 2, both faces | 120.95–121.40 | 101.00–111.98 |
| Seat 3, both faces | 116.65–117.91 | 109.71–110.10 |
| Seat 4, both faces | 116.65–117.91 | 112.24–112.65 |
| J2 foot envelope | 102.60–105.35 | 105.92–108.45 |
| Foot parent relief, 0.35 deep | 103.40–104.27 | 105.92–108.45 |
| Foot daughter relief, 0.35 deep | 102.60–103.40 | 107.40–108.45 |

The [insulating compression foot](J2-foot.step) sits just inboard of the Gecko tails and latch slots. One recess straddles the parent's CCD_VDRAIN_DIGPOT_SDO trace at X = 103.8354. The other clears the PC2 ground via at (102.75, 108.00). Aim for 2.50 **installed** height. Match the hard parts to measured H1/H2 spacers, gap and bow. Deduct any qualified bond line from the foot's solid height and retain the foot against migration. Do not stack adhesive on the depicted height or let the center support preload either board. Establish contact with pressure film on the coupon. Support J2 during mating and removal. The foot cannot carry extraction tension.

## Fit evidence and limits

| Item | Nominal clearance |
| --- | ---: |
| Carrier to C101 land / simplified body | 0.350 / 0.500 |
| Carrier to R101 land / body | 0.500 / 0.575 |
| Carrier to R104 land / body | 0.400 / 0.475 |
| Carrier to R102 or R103 land / body | 0.575 / 0.925 |
| Carrier to nearest unrelated parent pad, C1427–C1430 | 0.750 in plan |
| Foot to nearest unrelated parent pad, C1431 | 3.757 in plan |
| Foot to modeled J2 | 1.125 |
| J2 tails and C101 to flat dummy | 1.100 each |

The projected seating rectangles clear the screened tracks, vias and pads on both faces by at least 0.302 nominal. The parent check uses the supplied Altium bottom-side component and plated-hole geometry, straight bottom tracks and via diameters. It omits pours, free arcs, unmodeled bodies, buildup and tolerance. Check RTD1400, C1431, L37 and neighboring components on the populated parent. The coupon is a flat fit reference. The largest uncertainty is real hardware with solder and local bow.

The bare KiCad assembly had 190 component-pair checks, the guide trial 406 and the nominal coupon 496. No positive-volume overlap was found. Prove the guides-first sequence, gauge fit, solder and wash process, retention and load path on dummy hardware. If evaluating the carrier, compare cycles with and without the foot and record displacement at J1 and J2. The review proposes 100 mating cycles followed by inspection, pull testing and joint sections. Agree on forces, cycle count, limits and the test article before qualification. Equal sharing among ten leads cannot be assumed.
