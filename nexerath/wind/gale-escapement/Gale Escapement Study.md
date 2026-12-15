# NEXERATH Wind 07B · Gale Escapement

A wind-wound gravity drive for metered irrigation. The two-stage rotor sits above the stone arch. On the left, a guided ballast travels inside its own frame. The center carries the visible gear train, anchor and pendulum. On the right, copper cups on a slow wheel pick up water from a supply trough and tip it into an irrigation gutter.

## Power path

- **Wind and store.** The windshaft drives a reduction and one-way winding input that raises the ballast. The discharge train is held while winding, so the cups pause in this version.
- **Hold.** A dedicated load-holding mechanism holds the weight until a discharge is requested. The winding input disengages before the output is released.
- **Discharge.** The descending ballast pulls the chain. Its sprocket supplies torque to the gear train and output. The pendulum and escapement meter rotation, and the train also returns a small impulse to the pendulum to sustain its swing. The pendulum ends up setting the pace while gravity supplies the work.

## Blender study

- **01 | Gale Escapement** shows the complete sculpture.
- **02 | Weight Drive and Pendulum** removes the front arch for the mechanism view. Press Space to watch discharge. The animation shows the input stationary, one-second escapement ticks, a 2 s pendulum period, and approximately 77 mm of weight descent through a six-second close-up. The winding and changeover mechanisms are represented by housings. Gear teeth, chain wrap, pallet contact and cup filling are illustrative.
- **03 | Wind and Store** shows the preceding charging phase. The rotor turns, the chain reverses, and the ballast rises with the output held. The video shows charge first and discharge second. The short strokes show sequencing and do not size the wind drive.
- The modeled effective pendulum length is about 0.994 m. A simple pendulum of that effective length has a small-angle period near 2.0 s. A physical pendulum will need trim and a measured rate.

## Energy and first bench gate

A 50 kg ballast and 2 m usable drop are example sizing inputs, not a specified load for the Blender geometry. They store approximately 981 J, or 0.27 Wh. Released over ten minutes, that is about 1.6 W at the weight before drive and escapement losses. At an assumed 50% net mechanical efficiency the cup wheel would receive about 0.8 W. The six-second scene demonstrates sequencing and is not calibrated to the ten-minute example.

Start with a low-energy guarded bench model and a captured dummy weight on an independent catch. Measure rewind torque, holding behavior, pendulum rate under load, and delivered water per cup. Test interruptions and changeovers between winding and discharge. Confirm upper and lower travel limits and an independent safe stop. Size a real rotor and ballast only after measuring losses and output requirements. The structures, line or chain, brake, guards, end stops and physical gear train need engineering before any field model.
