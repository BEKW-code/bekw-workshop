# A0 acceptance and measurement plan

Record date, operator, parts and revisions, instrument models, irradiance or lux, temperature, and raw CSV. All physical gates are pending.

| ID | Procedure | Pass requirement |
|---|---|---|
| PV-01 | Record dark current, V_OC, I-V and maximum-power point under defined irradiance. Compare the charger operating point. | No unintended reverse energy flow. The charger operates within its input limits. Record how close its operating point is to measured P_MAX. |
| EN-01 | Disconnect external input, immobilize the setup, disconnect output, and expose it to measured light. Log pack voltage/current over a 30-minute run and a dark control. | Positive integrated Wh into storage above measurement uncertainty in light. No standby charging claim from voltage rise alone. |
| OUT-01 | Start with a current-limited source and an electronic load. Verify USB-C attach/detach, VBUS, both plug orientations and load transients. | Output holds the voltage/current conditions required for the configured source mode. Disconnects cleanly and safely on faults. |
| OUT-02 | Repeat using the qualified pack and a USB meter, then the base iPhone 16. Run at high and low reserve. | Real phone accepts power repeatably. Record delivered Wh, stable duration and clean shutdown behavior. |
| TH-01 | Instrument PV, pack surface and phone back. Test outside the enclosure first, then test an assembled unit under full sun plus representative device load. | Each interface stays within the relevant component limits or shuts down safely. No sustained restart oscillation. |
| FIT-01 | Record phone geometry from measurement, inspect camera/flash controls, plug access, speaker and radio keepouts. Fit a dummy mass and unpowered shell. | No interference with controls and connectors; compare measured rear thickness and clearances with current design targets. |
| SAFE-01 | Validate source reversal, overcurrent, battery cutoff, temperature limits and failure recovery using controlled equipment. | Faults isolate the affected path without unsafe current or thermal behavior. |
| MECH-01 | Once boards and cells are qualified, screen shell retention, bending, abrasion, drop and weather resistance. | Record observed damage, loss of continuity and ingress. Publish a rating only after its required verification. |

Energy in watt-hours is the time integral of measured voltage times signed current divided by 3,600 when time is in seconds. Log storage input and USB output separately.
