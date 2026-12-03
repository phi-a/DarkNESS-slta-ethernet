# DarkNESS sLTA Ethernet daughterboard

A compact KiCad daughterboard that adapts the DarkNESS detector readout board (sLTA) to a right-angle harness connector while retaining the electrical functions of its original Ethernet jack.

[View the schematic PDF](docs/v3-schematic.pdf) · [Open the KiCad project](kicad/gecko-ethernet-breakout.kicad_pro) · [Inspect the PCB layout](kicad/gecko-ethernet-breakout.kicad_pcb)

**V3 is the design-review baseline.** It is not a fabrication release or flight-qualified hardware.

## The problem

The original MagJack combined the cable connector and Ethernet magnetics in one part. DarkNESS needed a harness connection that could mate parallel to the board. Swapping the connector alone would remove the isolation and filtering built into the jack. The replacement had to retain all four gigabit Ethernet pairs, use the existing sLTA mounting footprint, and leave room for the mating connector and cable.

## The design

The daughterboard solders into the existing J1400 footprint. It puts one transformer and one common-mode choke on each data pair, then routes the four pairs to a right-angle Harwin Gecko connector.

```text
sLTA J1400 → J1 solder pins → four isolation transformers
           → four common-mode chokes → J2 Gecko → Ethernet harness
```

![V3 KiCad render showing the Gecko connector at left, four transformers in the middle, and J1400 solder pins at right](docs/v3-board.png)

*Outward face of the V3 board. The common-mode chokes and termination are on the underside. The render uses simplified component models.*

- **Reuse the parent-board interface.** J1 carries eight data conductors, the PHY-side center-tap supply, and the termination return. The Gecko ground contacts have no direct copper bond to sLTA ground.
- **Preserve the differential paths.** The six-layer layout targets 100 Ω differential impedance. KiCad checks a 0.05 mm length-mismatch limit within each of the twelve local pair sections. This is a routing check, not an end-to-end skew or measured impedance result.
- **Make room to mate the harness.** The 24.09 × 18.50 mm board clears space for a connector that mates along the board plane. Insulating supports locate the daughterboard; underside clearance, latch access, and cable exit still need a physical fit check.

## Review the board

1. **Schematic:** Trace all four pairs from the native sLTA pads through the magnetics to the mating harness. Check polarity and the separation of the ground references.
2. **Layout:** Open the project in KiCad 10.0.6 to inspect the pair routing, layer transitions, stackup, and connector clearances. The custom libraries and simplified 3D models are in the repository.
3. **Hardware:** Confirm the as-fabricated impedance, check continuity and isolation, trial-fit the actual harness, and verify sustained 1000BASE-T traffic through the assembled link.

KiCad ERC and DRC reported zero violations, zero unconnected pads, and no schematic-to-PCB differences under the checked-in rules. [Project memory](project-memory/README.md) records the V3 revision decision and remaining acceptance work. Only V3 is included here.
