# Project memory

## Baseline

On 2 November 2026, V3 was selected from the retained V3P5 routing candidate. It carries forward the V3P4 placement and connector orientation with subsequent routing cleanup. V4P1 changes the connector placement and is a separate design, not an update to this baseline.

The interface is intended for one 1000BASE-T link. Preserve differential-pair membership and polarity, the pin-number viewing convention, and the separation of the existing electrical references. The board uses the right-angle connector placement; the installed orientation and mating access remain to be checked.

## Checks and open items

- The PCB rules limit the length mismatch within each of the twelve local pair sections to 0.05 mm. That check does not establish cumulative channel skew.
- The electrical design targets 100 ohms differential impedance. The allowable tolerance and correlation to fabricated hardware remain unresolved. Verify the stackup and measure impedance before acceptance.
- Verify continuity, pair mapping, isolation, and gigabit data transfer through the integrated path. Confirm mechanical fit and connector access with the actual mating hardware.
- The included 3D files are simplified integration envelopes, not manufacturer models or manufacturing drawings. Environmental and hardware qualification are not established.
