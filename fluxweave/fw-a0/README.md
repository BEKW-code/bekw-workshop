# THE 77 · #32 FLUXWEAVE · FW-A0

This bench compares the Copper Family’s two coil geometries using the same captive magnet and a matched motion profile. The baseline moves the magnet. The inversion holds it in place and moves the coil. The baseline fixture uses a fixed guide tube and 100 mm maximum commanded stroke with separate 106 mm hard-stop span. Smaller strokes are set at the drive.

## Motion study

**FW-A0-Motion.mp4** shows the moving magnet and moving coil in one six-second cutaway. Both use the same 100 mm relative stroke. The editable **FW-A0 Motion Study.blend** includes the animation. It depicts kinematics and omits the guard for visibility.

## Open and fabricate

- Open **FW-A0.FCStd** in FreeCAD. The two fixture modes appear side by side. The three STEP files export the stationary planar-coil fixture, the moving planar-coil fixture and the standalone cylindrical reference.
- **FW-A0.py** is the parametric CAD generator. It was executed with FreeCAD 1.0's Python modules. Millimeters are used throughout. Run with the output directory as the first argument.
- **FW-A0 Drawings.pdf** contains dimensioned fixture views and the synchronized electrical measurement schematic.
- **BOM.csv** specifies the starting component selections. Availability and prices are open. The CAD shows the guard envelope, mounting cleats and drive ports. Final fasteners, panel latches and the application-specific actuator coupling still need physical qualification.
- The STEP envelopes represent wound copper and the magnet as solids. Winding turns and screw threads are specified in the documentation.

## Assembly and service

Align the two tube pedestals on the base before locking them. With one pedestal loose, feed in the magnet shuttle, centering sleeve and stationary coil. Seat the tube in both bores and keep the pass-through holes coaxial. Pin the rod to the captive shuttle, close the screwed end cap, then set and positively secure the external stops. The collar faces must stop the motion before any shuttle or rod hardware reaches the guide ends. The clearance check used nominal geometry. Measure real bore and shuttle diameters after fabrication and verify free travel with the selected guard closed.

For inversion, secure the magnet at the midpoint using the stationary split rod clamp. Remove the coupon datum collars and attach the planar coupon to the moving fork at the two lower mounting holes. The fork slides on two Ø10 nonmagnetic rails at y = ±64 and z = 28. Its M4 ears are on the y = ±40 and z = 22 pattern. The moving rod enters through the offset guard port at y = 56 and z = 42. The two stops on each rail bound nominal center travel to ±53 mm. Use the lead lug and a flexible service loop with its fixed end at the enclosure. Check sweep clearance with actual wiring. Its drag belongs in the measured input. A moving-mount adapter for the cylindrical reference remains a separate variant.

The clear guard is split for service. Remove the lid with the drive disconnected to reach the stops and coil. Reinstall the lid and check closure before applying motion. The two CAD renderings remove the lid and the near side panel for visibility.

## Coil comparison

Use the same wire spool and magnet, the same measured path and the 28 mm bore in both coil formers. The nominal bore-to-magnet radial difference is 7.65 mm, including the guide and clearance. Actual magnetic coupling depends on winding position and travel. The source spec's optional 2, 4 and 8 mm gap sweep is deferred; the captive guide establishes the baseline clearance.

Wind the planar coupon as two layers of 50 turns where finished wire diameter allows. Wind the reference around 200 turns over five layers as a starting point. Confirm dimensions using actual insulated OD. Record turns, DC resistance, inductance and weighed copper mass. Trim or add cylindrical turns to bring copper mass within 5% of the planar coupon and record the final counts. This is the matched-copper test. An equal-turn comparison may be reported separately. Mark winding start and finish polarity and retain the measured lead length.

## Acquisition

Record synchronized time, position, force and coil voltage. Use the sign convention in which positive force acts to increase the recorded position. Force and displacement include guide and mounting losses. Record a mechanically matched no-magnet run to characterize fixture losses, and report raw and corrected input separately if applying a baseline correction.

1. Check coil resistance, isolation, magnet retention, stop action, guard clearance and acquisition calibration. Record a stationary trace to characterize the noise floor.
2. Start at 20 mm stroke and 0.05 m/s peak commanded speed. Progress toward 100 mm and 0.5 m/s only within the qualified fixture limits. Record actual speed and mark any stall or contact.
3. Log open-circuit voltage separately. Then connect one measured resistor across the coil and record at least five complete cycles for each condition. Start the load sweep around measured winding resistance. Choose sample rate from the narrowest pulse and check that calculated energy converges when sampling faster.
4. Compare matched runs using delivered joules per cycle, average watts, copper mass and signed mechanical work. Preserve the raw files, noise floor and uncertainty. Use the signed force integral over each complete cycle; negative work during deceleration can represent returned mechanical energy.
5. Repeat with the planar coil moving after qualifying the fork and wiring sweep. Compare rectifier options only after raw loaded measurements. Store independent raw and rectified traces.
6. Use one copy of **run-template.csv** per full cycle. Fill the top-level metadata fields in each row. **analyze_run.py** calculates resistive load energy and work for that file. The raw acquisition and uncertainty still determine whether the measured output exceeds the noise floor.

## Revision and evidence

**A0.2** uses Keth’ar’s #32 registry decision and adds the moving-coil carriage, fixed-magnet clamp, stop pairs and removable guard. The two mechanical modes were checked at 107 positions from one hard stop to the other. Physical fit, guard impact rating, flexible lead sweep, actuator coupling, output and endurance remain open. Testing uses a single baseline bore. FW-A0 covers room-temperature mechanical excitation.
