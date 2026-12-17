# DarkNESS sLTA Ethernet daughterboard V3.2

V3.2 brings one 1000BASE-T Ethernet link from the DarkNESS sLTA detector readout board to a **straight, locking 10-contact Harwin Gecko**. The harness plugs in from above. The daughterboard fits the MagJack footprint at **J1400** and replaces the jack’s isolation, filtering and termination circuits.

[KiCad 10 project](variants/V3.2-vertical/gecko-ethernet-breakout.kicad_pro) · [Schematic](variants/V3.2-vertical/gecko-ethernet-breakout.kicad_sch) · [PCB layout](variants/V3.2-vertical/gecko-ethernet-breakout.kicad_pcb) · [Assembly BOM](docs/v3-2-assembly-bom.csv)

![V3.2 outward face with the straight Gecko on the left, four transformers in the center and ten staggered pin heads on the right](docs/v3-2-board.png)

*Outward face. The white dot beside J1 marks pin 1. The common-mode chokes and cable-side termination sit on the underside.*

## Required interfaces

Each pair runs from the sLTA PHY through a 1:1 transformer and a common-mode choke to J2. The table lists the positive contact first in each pair.

| Pair | J1400 / J1 (+, −) | Transformer | Choke | J2 Gecko (+, −) |
| --- | --- | --- | --- | --- |
| A | 1, 2 | T1 | L1 | 1, 2 |
| B | 3, 6 | T2 | L2 | 4, 5 |
| C | 4, 5 | T3 | L3 | 9, 10 |
| D | 7, 8 | T4 | L4 | 6, 7 |

- **J1** follows the sLTA PCB numbering. Pin 9 supplies the PHY center taps. Pin 10 is the sLTA ground return. C102 and C103 bypass the supply at these two pins.
- **J2** mates with the Harwin G125-2041096L0 cable housing. Looking down at the outward face with J2 on the left, contact 1 is at the lower right of J2. Contacts 3 and 8 share `PC2_GND`, which has no DC connection to sLTA ground on the daughterboard. This interface does not support PoE.

## Key components

| Reference | Part | Use |
| --- | --- | --- |
| J1 (P1–P10) | 10 × Mill-Max 5137-0-00-15-00-00-38-0 | Nail-head solder pins for the J1400 footprint |
| J2 | Harwin G125-MV11005L1P | Straight locking Gecko with 3 mm solder tails |
| T1–T4 | Bourns SM453229A-381N7Y | One isolation transformer per pair |
| L1–L4 | Bourns SRF2012A-801Y | One cable-side common-mode choke per pair |
| R101–R104, C101 | 4 × 75 Ω, 1% and 1 nF, 2 kV | Each cable-side center tap feeds a shared node through 75 Ω. C101 couples that node to sLTA ground. |
| C102, C103 | 100 nF and 1 nF, respectively | Local PHY center-tap bypass |

## Assembly and fit

The board measures **24.09 × 18.50 mm**. The finished thickness target at J2 is **1.60 ± 0.10 mm** for the locking barbs. The nominal gap to the sLTA is **2.50 mm**.

The base layout groups the ten pins as J1. The [stock-pin KiCad project](variants/V3.2-vertical/stock-pins/kicad/gecko-ethernet-breakout.kicad_pro) and [assembly BOM](docs/v3-2-assembly-bom.csv) list them individually. P1 through P10 correspond directly to J1 pins 1 through 10. See the [pin map and fit model](variants/V3.2-vertical/stock-pins/README.md).

1. **Fit the pins to the daughterboard.** Seat the heads flat on the outward face, hold the pins square and solder from the underside. Leave the tails untrimmed. At the nominal gap, they project about 1.43 mm beyond the top of the 2.091 mm sLTA board.
2. **Align the boards with power off.** The MagJack is J1400 on the sLTA PCB and J19 on its schematic. Match J1 pin 1 to J1400 pin 1. Engage both insulating guides through H1 and H2 and the corresponding sLTA shell holes **before any J1 pin enters the sLTA**. A reversed board puts a transformer winding across the PHY supply.
3. **Secure and solder.** Use insulated M1.4 supports to maintain the gap. Solder the ten tails from the top of the sLTA. Check latch engagement, cable access, pin continuity and ground separation before applying power.

## Routing and verification

The six-layer PCB targets 100 Ω differential impedance. The front and back layers carry most of the Ethernet routing. Pairs B and D also use In2.Cu. The PHY center-tap supply stays on the sLTA side of the transformers.

[![Six copper layers viewed from the outward face, with the four Ethernet pairs, center-tap supply and return planes color-coded](docs/v3-2-layers.png)](docs/v3-2-layers.png)

The [KiCad rules](variants/V3.2-vertical/gecko-ethernet-breakout.kicad_dru) require 0.30 mm clearance between PHY-side and cable-side copper on each layer and limit length mismatch to 0.05 mm per differential pair section.

Run the checks from the repository root with KiCad 10 and Python installed.

```sh
python tools/check.py --project-dir variants/V3.2-vertical
```

KiCad 10.0.6 reported no ERC or DRC violations, unconnected pads or schematic-to-PCB differences. All 32 nets and 78 pin assignments matched. The largest local mismatch was 0.0376 mm.

**Prototype status.** Physical fit, manufactured impedance and sustained 1000BASE-T operation still need verification on hardware.
