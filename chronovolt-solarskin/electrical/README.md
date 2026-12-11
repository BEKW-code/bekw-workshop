# SUNSPARK · A0 bench wiring

## Bench architecture

The charger breakout uses BQ24074 input-voltage regulation and load sharing to prove solar harvesting. Its fixed input regulation is a first bench candidate. Measure how its operating point compares with the panel’s maximum-power point. Select full MPPT for the integrated design if needed to meet its energy gate.

The named boost stage is a candidate for a **current-limited lab setup**. The Pololu module lacks output short protection and can feed through in off or fault conditions. S1 is a physical disconnection before the boost. Use an external current-limited 5 V protection/disconnect stage after the boost; component selection and protection coordination are open. Leave the phone disconnected until the output gate is cleared.

## Connections and settings

Use [the connection table](wiring.csv) and [the wiring drawing](bench-wiring.pdf) together.

- Verify the solar panel open-circuit voltage and connector polarity against the charger documentation before connection. Connect solar to the charger DC input only. Leave the charger USB inlet empty for the solar-only tests.
- The protected 1S pack must be rated for 4.2 V charge termination, the chosen charge current, the required discharge current at the lowest intended pack voltage, and the intended temperature limits. Qualify its protection and connector polarity before use. Set charge current within the pack data sheet using the charger’s ISET configuration. The 500 mA board preset may exceed the rate of some slim 500 mAh packs.
- Enable thermistor input using the Adafruit hardware guide. Fit the pack-matched 10 kΩ NTC between THERM and charger GND. Use separate temperature probes for the cell and phone. Thermistor response and cutoff must be verified.
- Route charger OUT through an appropriately rated DC fuse or protected disconnect and a manual switch to regulator VIN. Keep a common ground and place voltage/current test points at PV input, cell and USB output. Use rated leads and strain relief.
- Power the USB-C evaluation board through J4 per TI guide §4. The guide specifies a **center-negative** barrel input. Confirm polarity with a meter first. Set J2/J5/J9 for J4 input, J6 for enable, and J8/J11 for STD advertisement per figures 3, 5 and 6. Observe CC attach, detach and VBUS. The board’s internal current limit in STD mode is about **1.7 A**, so STD selection does not provide a 500 mA physical limit. Confirm the upstream source and protective stage can sustain the applicable load or disconnect cleanly under fault without violating the advertised source mode.
- Bring up output from a current-limited lab supply first. Add a load sweep and reverse-feed test before connecting the protected cell and phone. The manual switch demonstrates deliberate output enable; automated reserve, thermal and low-voltage release are integration requirements.

### References

- [Adafruit 4755 pinout and charge settings](https://learn.adafruit.com/adafruit-bq24074-universal-usb-dc-solar-charger-breakout/pinouts)
- [Pololu U3V16F5](https://www.pololu.com/product/4941)
- [TI EVM user guide SLVUAI0A](https://www.ti.com/lit/pdf/SLVUAI0)
- [USB-IF document library](https://www.usb.org/documents)
