# V3.2 engineering change report

15 December 2026 · [Open the straight-locking variant](../variants/V3.2-vertical/README.md) · [Assembly study](../variants/V3.2-vertical/mechanical/README.md) · [Verification files](v3-2-checks/)

The board uses a straight locking Gecko. This review records the original cut-pin study. The [stock-pin assembly](../variants/V3.2-vertical/stock-pins/README.md) uses the same board geometry and assigns each of the ten pins its own reference. Hardware testing remains open.

## Review decisions

| Finding | Action and evidence | Remaining acceptance |
| --- | --- | --- |
| F1 · Reversal | [Installation hold point](../variants/V3.2-vertical/README.md#assembly-hold-point) and drawing require both guides through both boards before pin entry. Parent connector identified by part and location. | Verify a reversed presentation cannot descend in the actual fixture. Check J1400.9–10 resistance against the unpowered pre-removal record. |
| F2 · Attachment | Revised removable jig and [separate carrier, hard-pin and foot models](../variants/V3.2-vertical/mechanical/README.md). Checked the proposed contact surfaces against projected native pad, track and via data. | Prove fixture release, cut length, all ten pins together, retention, hidden joint quality, cleaning, mating loads, cycling and actual parent fit. |
| F3 · Space | Owner confirmed vertical clearance. Keep the straight locking G125-MV11005L1P with G125-2041096L0 housing. | Check actual harness bend, extraction and latch access. Resolve the supplied Draft A ICD's right-angle G125-MH11005L3P before release. |
| F4 · Routing | Both crossing checks reach zero. Every new supply trace and via ring stays at X ≥ 107.000. Existing transformer lands extend to X = 106.800. | Measure supply noise and common-mode behavior on the bench. |
| F5 · Bypass | C102 = 100 nF and C103 = 1 nF between pins 9 and 10 on the outward side. [Schematic](v3-2v-schematic.pdf) and [BOM](../variants/V3.2-vertical/BOM.csv) agree. | Validate the two trial values with the PHY owner and A/B measurements. |
| F6 · Separation | A 0.30 mm same-layer domain clearance rule applies on all six layers. No exceptions were added. Both rule challenges failed as expected. | Obtain the system isolation specification and verify creepage, insulation, C101 suitability and test criteria. |
| F7 · Thickness | One 1.60 ±0.10 mm finished-thickness requirement appears in F.Fab, schematic and fabrication notes. The six-layer stack is unchanged. | Obtain the vendor's finished stack and slot capability, measure samples at J2 and demonstrate full engagement of both barbs. |

## What actually changed

Compared with the exact native V3.1V PCB in the supplied archive, all 17 original footprint blocks, all 291 differential signal segments, arcs and vias, the board outline, layer definitions, stack, zone outlines and ten keepouts are identical. The [coordinate inventory](v3-2-checks/native-delta.csv) lists each removed and added object.

| Change | V3.1V | V3.2 |
| --- | ---: | ---: |
| Components on PCB including two supports | 17 | 19 |
| Straight segments / arcs / vias | 294 / 49 / 49 | 316 / 49 / 47 |
| Assigned nets / pins | 32 / 74 | 32 / 78 |
| Adjacent-layer overlap groups | 5 | **0** |
| In2/In3 centerline intersections | 9 | **0** |
| Minimum X of PHY supply traces / via copper, mm | 104.610 / 106.700 | **107.165 / 107.025** |
| Supply centerline above opposite ground, mm | 18.317 | **0** |
| Total supply trace length including all branches, mm | 37.386 | 49.836 |
| LINE_CT_B trace length, mm | 6.953 | 13.125 |
| Maximum local differential mismatch, mm | 0.0376 | 0.0376 |

- The supply uses In3 through the gaps at Y = 99.650, 104.125, 108.375 and 112.625. Its four new vias are at (107.275, 99.650), (108.125, 104.125), (108.125, 108.375) and (108.125, 112.625). The old In2 feed and fifth supply via are gone. The original transformer pads stay where the footprint requires them.
- LINE_CT_A's first via moved to (112.950, 103.050). LINE_CT_B now runs on B.Cu from (112.300, 107.250) to R102, passing around C101 and J1.4. LINE_CT_C stays on In3 with vias at (112.700, 111.950) and (115.700, 113.100). The lower star via moved to (113.250, 111.455), and one ground stitch moved to (113.520, 104.720).
- C102 and C103 use project-local TDK C1005 lands at (119.050, 116.220) and (119.050, 115.200). Their ground and supply pads share 0.36 mm F.Cu connections directly to J1.10 and J1.9. To the nearer capacitor, centerline runs are 2.447 mm for return and 2.894 mm for supply with no via. C102 adds 1.020 mm per leg. The version silk moved to (103.05, 116.00). The J1 STEP shows the 7.491 mm study length. The CAD pin map and drilled footprint did not change.
- The [F.Fab thickness callout](../variants/V3.2-vertical/gecko-ethernet-breakout.kicad_pcb) is centered at (110.8, 126). At (110.8, 122), Dwgs.User records the assembly hold point. The new domain rule is in [the project rules](../variants/V3.2-vertical/gecko-ethernet-breakout.kicad_dru). The previous local J2 slot allowances remain.

![Aligned views of the six copper layers with the PHY supply in red](v3-2-layers.png)

## Check results and limitations

**KiCad 10.0.6.** [Project ERC](v3-2-checks/erc.json) has zero reported violations under the existing settings. [Refilled DRC](v3-2-checks/drc.json) has zero violations, zero unconnected items and zero schematic parity differences. No DRC checks were disabled. The four inherited ERC categories marked ignored are listed in its JSON. The [expected netlist check and 24 routed lengths](v3-2-checks/check.txt) passed. Repeated KiCad probes varied by up to 0.0005 mm on MDI_A_N. ETH_MXC_P differed by 0.0001 mm between the two boards' first reports. The [native comparison](v3-2-checks/compare.txt) directly verifies all signal shapes and vias. Both runs remain within the 0.0500 mm local limit.

**Crossings.** The supplied script prints five overlap groups on the original and no lines on the candidate, returning 0 for both. The independent check counts nine points on the original and zero on the candidate. [See the independent crossing count](v3-2-checks/points.txt). The supplied check considers overlapping projected track widths on adjacent layers. It does not measure crosstalk or cover all pads, vias or planes. Treat F4 as a routing boundary. The full-copper interpretation is incompatible with the four fixed pad-5 left edges.

**Return geometry.** The original and [candidate](v3-2-checks/copper.txt) projections have identical measured data-pair coverage at 0.0001 mm resolution. Each plane fill has one connected polygon. The supply no longer runs over PC2_GND. The preserved magnetics voids and antipads still leave 17.387 mm of In3 and 5.989 mm of F.Cu supply centerline outside the corresponding sLTA plane. The new supply tree and LINE_CT_B are longer. These costs warrant comparing common-mode noise and ripple under traffic. Total branched length is not the series path to one transformer.

**Clearance.** The new rule covers MDI_*, PHY_AVDD0_CT and P10_SLTA_GND against MAG_*, ETH_MX*, LINE_CT_*, CABLE_TERM_STAR and PC2_GND in both orders. The measured same-layer minima below include via rings and refilled copper. Values are nominal, rounded to 0.0001 mm. The controls produced 16 baseline DRC entries at 0.30 and [11 candidate entries at 0.33](v3-2-checks/rule-challenge-0.33mm.txt), including repeated layer findings. The live 0.30 mm rule passes. It does not define a dielectric-withstand voltage.

| Minimum gap in mm | F.Cu | In1 | In2 | In3 | In4 | B.Cu |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| V3.1V | 0.2387 | 0.2005 | 0.2387 | 0.2387 | 0.2005 | 0.2387 |
| V3.2 | 0.3121 | 0.3005 | 0.3121 | 0.3100 | 0.3005 | 0.3100 |

**Mechanical corrections.** A fully reversed J1 maps pin n to 11−n. Rotating about (118.542, 108.001) puts the nearest board edge at X = 115.494. The posts at X = 113.970 could miss it. Both guides therefore have to engage both boards before descent. The original carrier suggestion also underestimated the rotated C101 lands. The [mechanical study](../variants/V3.2-vertical/mechanical/README.md) gives the revised relief, load path and tolerances. The [STEP results](v3-2-checks/shape-check.txt) and [parent projections](v3-2-checks/seats.txt) are nominal CAD checks. Actual populated-parent fit and equal sharing of mating load across pins have not been demonstrated.

## Electrical basis and bench disposition

The parent's J1400.9 supplies PHY_AVDD0 and .10 returns to GND. [Marvell's 88E1111 Rev M, Table 125](https://www.marvell.com/content/dam/marvell/en/public-collateral/transceivers/marvell-phys-transceivers-alaska-88e1111-datasheet.pdf#page=190) identifies a 2.5 V external magnetics center-tap supply. For GMII/RGMII/TBI/RTBI gigabit traffic the typical currents are 92.5 mA with Class B drivers and 184 mA with Class A drivers. This table supplies operating context. It does not establish winding imbalance, a maximum current or a prescribed two-capacitor network. The exact Marvell magnetics reference network remains unconfirmed.

The two review-proposed bench parts are [TDK C1005X7R1C104K050BC, 100 nF at 16 V](https://product.tdk.com/en/search/capacitor/ceramic/mlcc/info?part_no=C1005X7R1C104K050BC) and [TDK C1005X7R1H102K050BA, 1 nF at 50 V](https://product.tdk.com/de/search/capacitor/ceramic/mlcc/info?part_no=C1005X7R1H102K050BA). Both are 0402, X7R, ±10%. Verify actual biased capacitance, assembly compatibility and suitability for the mission.

1. Characterize an unmodified MagJack setup before removal. Record the rail at the parent and common-mode behavior at idle and under sustained bidirectional 1000BASE-T traffic. Preserve PHY settings, cable, load, probe ground, bandwidth and temperature in the A/B test.
2. On a representative bench assembly, compare the rail at J1.9 relative to J1.10 and at the farthest tap with and without the trial capacitors. Record DC level, ripple, spectral peaks and link error counters. Investigate new resonances, poorer noise margin or increased common-mode current before selection.
3. Confirm 100 Ω differential construction on the actual stack, link negotiation through repeated starts, sustained traffic, no unexplained CRC errors or drops, and mechanical fit after mating cycles. Agree on limits for EMC, isolation, thermal and vibration testing with the hardware owner. No revision to the parent PHY, RSET, harness or ICD was made.
