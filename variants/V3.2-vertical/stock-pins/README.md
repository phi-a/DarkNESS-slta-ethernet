# V3.2 stock-pin assembly

[KiCad 10 project](kicad/gecko-ethernet-breakout.kicad_pro) · [Schematic](kicad/gecko-ethernet-breakout.kicad_sch) · [PCB](kicad/gecko-ethernet-breakout.kicad_pcb) · [Assembly BOM](kicad/BOM.csv) · [Pin map](pin-map.csv) · [Fit model](5137-nominal-fit.step)

Use this project to assemble ten **Mill-Max 5137-0-00-15-00-00-38-0** pins per breakout alongside the straight locking Harwin Gecko. P1 through P10 replace the grouped J1 reference one for one. The [export comparison](verification/verification.json) covers the six layers, drills, masks, paste, legend, outline and 78 pin assignments.

Seat all ten heads flat on the outward face. Hold the pins square and solder from the underside. Leave the full tails in place. Each pin extends 7.620 mm below its head, giving 6.020 mm below the 1.60 mm board. A 2.50 mm gap and a 2.091 mm sLTA thickness leave 1.429 mm of exposed lead.

The [nominal fit check](verification/nominal-fit.json) uses a drilled dummy parent. Check the ten pins as a group before installation. Follow the [assembly hold point](../README.md#assembly-hold-point) when approaching the sLTA.

The [full placement file](verification/positions.csv) includes the through-hole parts. The [SMT subset](verification/SMT-positions-mm.csv) contains just the 15 surface-mount placements. Both files use millimetres in top view with Y negated relative to the [pin map](pin-map.csv). H1 and H2 are mounting holes.

To verify the individual terminals against the J1 contact map, run the checker from the repository root.

```sh
python tools/check.py --project-dir variants/V3.2-vertical/stock-pins/kicad
```

[Electrical check](verification/erc.json) · [Design rule check](verification/drc.json) · [Base design and fabrication files](../README.md#fabrication-files)
