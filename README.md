# DarkNESS sLTA Ethernet daughterboard

## Current KiCad revision: V3.2V

[Open the V3.2V KiCad 10 project](variants/V3.2-vertical/gecko-ethernet-breakout.kicad_pro) or see its [BOM](variants/V3.2-vertical/BOM.csv). V3.2V is the straight-locking bench candidate, with revised center-tap routing and two local bypass capacitors. The project includes its symbols, footprints, 3D models, and design rules. It is not a flight release.

The rest of this page describes the original right-angle V3 baseline, which remains in [kicad/](kicad/).


## Purpose

The DarkNESS detector readout board (sLTA) uses a MagJack that combines the Ethernet connector and magnetics. The payload harness needs to mate parallel to the board. A low-profile connector solves the fit problem, but it does not replace the MagJack’s isolation and filtering.

V3 solders into the original J1400 footprint and moves those electrical functions onto a daughterboard. It carries one 1000BASE-T link through a right-angle Harwin Gecko connector without changing the sLTA PCB.

[Read the schematic](docs/v3-schematic.pdf) · [KiCad project](kicad/gecko-ethernet-breakout.kicad_pro) · [PCB layout](kicad/gecko-ethernet-breakout.kicad_pcb)

![Isometric view of the V3 board showing the Gecko mating face, four transformers, and J1400 solder pins](docs/v3-board.png)

*Outward face shown. The common-mode chokes and cable-side termination are on the underside. The 3D component models are simplified.*

## Required Interfaces

```text
sLTA J1400 → J1 solder pins → isolation transformers → common-mode chokes → J2 Gecko → harness
```

Each of the four data pairs takes the same path. J1 also brings over the PHY-side center-tap supply and the sLTA ground return for cable-side termination. The four cable-side center taps each connect through 75 Ω to a common node, which is capacitively coupled to sLTA ground. The Gecko’s PC2_GND contacts have no direct copper bond to sLTA ground.

## Key components

| Ref. | Part | Use |
| --- | --- | --- |
| J1 | Ten solder pins at the native J1400 pad locations | Reuses the sLTA footprint for all four pairs, the center-tap supply, and the termination return. |
| J2 | Harwin Gecko G125-MH11005L3P | Gives the harness a right-angle mating interface so the cable can exit along the board plane. |
| T1–T4 | Bourns SM453229A-381N7Y, 1:1 transformers | Restores per-pair galvanic isolation and provides center taps for the existing PHY bias and cable-side termination. |
| L1–L4 | Bourns SRF2012A-801Y common-mode chokes | Provides line-side common-mode filtering on each pair. |
| R101–R104, C101 | 75 Ω, 1% per branch; 1 nF, 2 kV, X7R | Terminates cable-side common-mode signals through a shared node with a capacitive return to sLTA ground. |
| H1–H2 | Insulated M1.4 supports (proposed) | Reuses the former MagJack shell-hole locations for mechanical support without bonding to the parent shield. |

## PCB routing

[![V3 PCB routing on front copper, the inner signal layer, and back copper, with pairs A through D color-coded](docs/v3-routing.svg)](docs/v3-routing.svg)

The front layer carries most of the routing from the sLTA pins to the transformers. Pairs B and D use the inner signal layer (In2.Cu); the back layer shows the choke-to-Gecko fanout. The views share the same orientation so the vias and through-hole pads line up. Open the [KiCad layout](kicad/gecko-ethernet-breakout.kicad_pcb) to inspect the other nets and copper pours.

## Review Links

1. **[Schematic](docs/v3-schematic.pdf):** Follow all four pairs from J1 to J2. Check pair polarity, transformer pin mapping, center taps, and ground separation. Use the native J1400 PCB pad numbers and the viewing convention on the schematic when checking the mating pinout.
2. **[KiCad layout](kicad/gecko-ethernet-breakout.kicad_pcb):** Check the six-layer stackup, 100 Ω differential target, and pin transitions. The checked-in rules limit mismatch to 0.05 mm within each of twelve local pair sections. That check does not establish end-to-end skew or as-built impedance.
3. **Mechanical fit:** The board is 24.09 × 18.50 mm with a proposed 2.5 mm board-to-board gap. Check underside clearance, latch access, and cable exit with the actual sLTA and mating harness.

**V3 is the design-review baseline, not a fabrication release.** KiCad 10.0.6 ERC and DRC reported zero violations, zero unconnected pads, and no schematic-to-PCB differences under the checked-in rules. Hardware verification is still open: continuity and pair mapping, isolation, as-built impedance, mating fit, and sustained 1000BASE-T traffic. The repository includes the native KiCad files, custom libraries, and simplified 3D models. [Revision notes](project-memory/README.md) document how V3 was selected.
