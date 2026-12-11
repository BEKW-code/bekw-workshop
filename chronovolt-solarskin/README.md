# Chronovolt SolarSkin · A0 engineering package

A first design pass for the **base iPhone 16, 6.1-inch**. The owner’s original [v2.0 specification](SPEC-V2.0.md) governs the product intent. The concept art governs the visual direction. A0 models the phone envelope and the major layers, and specifies a modular solar-to-USB bench experiment. The bench modules are intentionally external. The custom board outline shown in CAD is a space reservation for a later board.

## Review in this order

1. [Rear packaging geometry](mechanical/SolarSkin-A0.step), [dimensioned layout](mechanical/packaging.pdf), and [geometry checks](mechanical/geometry-check.json).
2. [Bench wiring drawing](electrical/bench-wiring.pdf), [connection table](electrical/wiring.csv), [parts candidates](electrical/bom.csv), and [bring-up instructions](electrical/README.md).
3. [Acceptance and measurement plan](tests/acceptance.md).

### Key assumptions and results

| Question | A0 answer |
|---|---|
| Handset | Apple publishes 147.6 × 71.6 × 7.80 mm. Corner radius, camera envelope, control positions and port clearance are provisional and need a physical survey. [Apple specs](https://support.apple.com/en-us/121029) |
| Rear PV window | 66 × 89 mm bounding rectangle, about 58.7 cm² gross. Active cell area will be smaller. The 60–90 cm² active target is open. |
| Rear stack | 0.8 mm carrier + 3.8 mm battery pocket + 0.6 mm separator + 0.8 mm laminate = **6.0 mm**, 1 mm above the spec target before fastener bosses and tolerances. The power board is beside the cell, so its height is counted in parallel. |
| Energy budget | This aperture would have an illustrative ceiling of about 1.17 W at 20% and 1,000 W/m² if it were all active. Actual module fill factor and temperature reduce that number. The bench panel is deliberately larger for the first power-path test. |
| Output | 5 V wired, source attachment through a USB-C controller in STD mode. At 2.5 W output, assumed 85% boost efficiency, and a 3.2 V buffer rail, budget about 0.92 A into the boost alone. |
| Verification | The generated solids and the reimported STEP are checked digitally. Battery, charging, tolerances, heat, protection, drop and ingress still require hardware. |

The first mechanical decision is whether to keep the 5 mm target by qualifying a thinner pack or to allow a deeper replaceable power cartridge. Do not trade away cell clearance or thermal provisions to meet a thickness number. The current camera clearance leaves limited PV area. A segmented panel around the camera is an option after the optical and antenna keepouts are surveyed.

The bench cell, cable, and protection hardware require procurement release after the exact part data are reviewed. This package contains module-level wiring; a fabrication-ready PCB, Gerbers, firmware, material and tolerance selections, and a production release remain open. Kinetic assist and wireless output are outside this A0 experiment.

### Regenerate CAD

Run `build.py` with the FreeCAD 1.x Python runtime and Part module. Dimensions are in millimeters. Open the STEP in FreeCAD for interchange; the script is the source for revising the dimensions.
