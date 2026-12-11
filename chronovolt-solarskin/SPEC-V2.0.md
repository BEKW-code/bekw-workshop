# CHRONOVOLT SOLARSKIN — Open Hardware Specification v2.0
### Solar-First Kinetic-Assist Phone Case // Rugged Energy-Harvesting Shell
**Release:** BEKW-CODE conceptual open-hardware specification, revision 2.0  
**Status:** OPEN DESIGN / PROTOTYPE-READY ARCHITECTURE / PERFORMANCE TO BE MEASURED  
**Lineage:** CHRONOVOLT CASE v1.0 → SOLARSKIN v2.0  
**Ethos:** Build it. Improve it. Share it. Manufacture it. Make it beautiful.  
**Motto:** BEST BUILD WINS · EK'VESH'ARUN·7777·KAN

---

## 0. DESIGN INTENT

CHRONOVOLT SOLARSKIN is a protective smartphone case that **harvests available light**, stores the collected energy locally, and makes that energy available as practical auxiliary power. A concealed kinetic module can supplement the solar source. The result is an elegant, durable everyday object whose exterior *does something*: its rear skin is a functional photovoltaic surface.

This revision deliberately replaces the v1 transparent, visible-clockwork shell with an opaque, refined industrial exterior. **The photovoltaic collection surface itself remains light-transmitting on its front face**—dark-looking active cells beneath a clear protective laminate—not covered by opaque soft-touch paint. The gears, when installed, live inside the shell.

**Product promise:** real measured energy harvesting, functional auxiliary-power output, durable phone protection, and striking design. Published output ratings follow tested hardware, never guesswork.

### v2.0 scope and priorities
1. Make a solar-first case that genuinely charges an internal buffer.
2. Make energy transfer to a compatible phone reliable and electrically compliant.
3. Preserve ergonomics, camera clearances, thermal safety, and drop protection.
4. Treat kinetic harvesting as an optional secondary module with a measured contribution.
5. Provide repeatable mechanical, electrical, and verification interfaces so other builders can iterate.
6. Openly publish architecture, BOM, firmware, designs, tests, and improvements where contributors choose to do so.

---

## 1. SYSTEM ARCHITECTURE

```text
DAYLIGHT / AMBIENT LIGHT
        |
   [SOLARSKIN PV ARRAY]
        |
[REVERSE-CURRENT PROTECTION]
        |
[ULTRA-LOW-POWER SOLAR HARVEST PMIC / MPPT]
        |                          OPTIONAL
        |                   [MOTION ROTOR OR FLICK]
        |                          |
        |                   [MICRO GENERATOR]
        |                          |
        |                   [RECTIFY + HARVEST]
        |                          |
        +-----------+--------------+
                    |
          [POWER-PATH CONTROLLER]
                    |
   [PROTECTED 1S BATTERY + THERMISTOR]
                    |
        [5 V BOOST / OUTPUT GATE]
                    |
     [USB-C SOURCE INTERFACE]
                    |
             [PHONE / LOAD]

LED / OPTIONAL MCU ← harvest state, battery state, fault flags
```

**Power-flow priorities:** (1) collect solar energy, (2) safely charge storage, (3) enable phone-output only when the energy reserve and output capability are adequate, (4) maintain a protected reserve to avoid repeated low-energy connection cycles. The kinetic generator feeds the same storage bus through a separate conditioned input, never directly into the phone. Use input OR-ing or an integrated multi-source energy-harvesting controller to prevent backfeeding.

---

## 2. INDUSTRIAL DESIGN / ENCLOSURE

### 2.1 Exterior
- **Silhouette:** streamlined premium rugged case with raised screen/camera lips, radiused TPU corners, grippy side surfaces, and no exposed gear teeth.
- **Palette:** graphite, satin black, midnight blue, weathered bronze; custom editions welcome.
- **SolarSkin backplane:** dark monocrystalline or suitable thin-film photovoltaic segments under *transparent* optically appropriate protective coating, seated flush in the case back.
- **Signature:** low-energy light bar or 3-dot glyph for harvesting, storage, and output; illumination is duty-cycled to preserve collected energy.
- **Surface detailing:** embossed runes or radial clockwork tracery on the **opaque frame**, avoiding shading of active PV areas.
- **Optional kinetic actuation:** recessed thumb-flick dial on one edge or back section only if it does not sacrifice solar aperture, wireless-charging clearance, weather sealing, or grip.

### 2.2 Layer stack (outside → phone)
1. Scratch-resistant transparent PV cover / optical adhesive.
2. Segmented photovoltaic cells with flexible strain relief / appropriate rigid substrate.
3. Electrically insulated structural PV support plate.
4. Solar controller PCB and protected storage pocket, isolated from shell flex.
5. Impact-damping TPU structure and thermal/insulation features.
6. Soft, nonabrasive device contact liner.

A rigid back section can protect fragile cells while flexible bumper rails absorb impacts. Solar and storage modules should be replaceable by screws or designed fasteners where practical; avoid repair-hostile permanent potting around serviceable electronics.

### 2.3 Mechanical engineering targets (provisional)
| Parameter | v2.0 design target |
|---|---|
| Fit | Phone-model-specific shells, camera/button/antenna keepouts |
| Extra rear thickness | Aim ≤ 5 mm, optimize after battery/PV packaging |
| Extra mass | Aim ≤ 75 g, subject to model and capacity |
| Drop performance | Prototype multi-orientation drop testing from 1.8 m |
| Dust/splash | IP54-style design target; do not claim rating without tests |
| Solar window | Target 60–90 cm² illuminated active area if geometry permits |
| Service | Replaceable rear energy module / accessible fasteners |
| Heat | Insulate phone and cell from concentrated solar heating; instrument temperatures |

---

## 3. SOLARSKIN PHOTOVOLTAIC SYSTEM

### 3.1 Cell options
- **Baseline:** segmented high-efficiency crystalline silicon micro-modules behind a durable, clear lens, preferred for early energy-per-area testing.
- **Flexible option:** compatible thin-film cells on a flexible substrate, favored where drop resilience and shell curvature justify reduced peak efficiency.
- **Indoor-focused option:** PV chemistry/cell geometry specifically characterized for low-lux operation, evaluated independently from outdoor panels.

Choose module voltage/current to match the harvesting PMIC's actual cold-start and MPPT range. Series/parallel segmentation should minimize shadow losses from fingers, camera islands, and partial pocket exposure. Include test pads for PV open-circuit voltage and loaded current.

### 3.2 Illustrative sizing calculation—not a performance claim
Assume active PV area **A = 75 cm² = 0.0075 m²**, module efficiency **η = 20%**, and standard test irradiance **G = 1,000 W/m²**. Then:

`P_STC = A × G × η = 0.0075 × 1000 × 0.20 = 1.5 W peak electrical output`

A design exercise using **65–80% end-to-end transfer from panel terminals into storage** gives approximately **0.98–1.20 W** under those favorable model conditions. This is a *budget for engineering*, not a promise of continuously sustained output: temperature, angle, shade, handling, case geometry, and conversion all matter. Measure delivered watt-hours under representative conditions. Indoor lux and outdoor irradiance must be measured and reported separately.

### 3.3 Solar power-management requirements
- Cold-start at PV voltage/power demonstrated under the chosen module's real low-light curves.
- MPPT or sampled maximum-power-point tracking; minimize quiescent drain.
- Input reverse-current protection; under-voltage lockout.
- Cell-appropriate charge profile and storage isolation.
- Telemetry/test points: PV V/I, battery V/I, temperature, and output V/I.
- In low-power conditions, prefer **charging the buffer** over repeatedly attempting to start phone charging.

---

## 4. KINETIC ASSIST — OPTIONAL REPLACEABLE MODULE

### 4.1 Passive motion pickup
Compact eccentric weighted rotor in sealed bearings; carriage motion turns a micro-generator through a one-way clutch. Compatible with the original CHRONOVOLT v1 concept, but concealed under the SolarSkin exterior.

### 4.2 Optional manual-flick module
Low-profile weighted dial or edge thumb-actuator; spring/gear generator alternative may be tested alongside the flywheel. The generator load must be designed together with spin duration: unloaded free-spin time is not harvested energy. Compare electrical joules per user action and ergonomic effort.

### 4.3 Design gates
- Independently conditioned rectified output to the common buffer bus.
- Mechanical isolation from PV laminates and phone structure.
- Low audible noise and wear, safe clearances, no accessible pinch points.
- Quantify **joules per flick**, **microwatts/milliwatts during motion**, and battery-charge contribution before product claims.
- If the kinetic module occupies too much solar aperture or thickness, a **SolarSkin-only** SKU is the baseline, not a compromise.

Piezoelectric elements can be retained for sensing or artistic light pulses when their measured benefit exceeds parasitic draw and complexity; they are not mandatory in v2.0.

---

## 5. STORAGE / ELECTRICAL SAFETY

### 5.1 Preferred v2.0 energy buffer
A **protected 1-cell slim Li-ion/LiPo pack**, initial engineering range **250–600 mAh nominal**, selected around the actual phone model and thermal envelope. At a nominal 3.7 V this is **0.925–2.22 Wh** of nominal cell energy before conversion losses. Specify chemistry, voltage, protection limits, charge current, cell thickness and swelling allowance in the released BOM.

A supercapacitor may be added as a small transients buffer; a 1–3 F capacitor by itself is primarily suited to brief pulses rather than sustained phone charging.

### 5.2 Mandatory protection architecture
- Certified/traceable cell where available, integrated protection IC, over-current and short-circuit protection.
- Charger with proper voltage/current termination and battery-temperature monitoring.
- Independent thermal sensing near PV and battery; suspend charging/discharging at limits defined by cell and controller data sheets. A typical preliminary charging design envelope is **0–45°C** for conventional Li-ion cells, subject to exact cell approval.
- No uncontrolled charging when an external charger is connected simultaneously with solar input; explicit power-path prioritization.
- Controlled storage low-voltage cutoff; undervoltage recovery and fault latching/logging as practical.
- The internal phone battery is never bypassed or modified.

Outdoor sunlight can heat a dark case. Verify battery temperature and phone-back temperature under full sun with representative phone load; throttle harvest/output and disable unsafe operating modes automatically.

---

## 6. PHONE OUTPUT / COMPATIBILITY

### 6.1 Recommended first prototype: external wired output
Begin with a regulated **5 V USB-C source interface** powered from the protected buffer. Follow USB Type-C source attach/detach and current-advertisement requirements. The controller must advertise only what it can actually sustain; default-current mode and output gating may be more appropriate than a permanent 5 V/0.5 A claim. Validate phone acceptance, minimum source runtime, disconnection behavior and any phone battery-charge increase with a USB power meter and logging.

The early demonstrator can use a short protected cable from the case module to the phone. For a refined product, add a model-specific removable low-profile charging bridge. Do not obstruct ordinary cable use or make the phone USB port structurally load-bearing. A USB-C pass-through data/charging path requires separate proper design and testing; do not describe a simple power injector as a transparent pass-through.

### 6.2 Future wireless variant
A magnetic-alignment case ring and a phone-facing Qi/Qi2 transmitter are optional. Wireless output adds power losses, thickness, heat, alignment and certification needs. Treat wireless operation as an independent variant once available harvested energy and packaging justify it. Do not describe an uncertified device as Qi Certified.

### 6.3 Modes
| Mode | Function | Trigger |
|---|---|---|
| HARVEST | Track solar power and charge buffer | Light available |
| STORE | Preserve reserve with minimum idle draw | No active load |
| EXTEND | Controlled phone charging when reserve permits | User command / threshold |
| EMERGENCY | Reserve-preserving user-initiated output | User command |
| KINETIC ASSIST | Add measurable motion energy | Optional hardware installed |
| FAULT SAFE | Disconnect and show fault status | Electrical/thermal limit |

A phone-top-off threshold and a minimum sustainable source time must be firmware-configurable. Initial thresholds are engineering settings chosen from bench testing, not fixed marketing specifications.

---

## 7. CONTROL LOGIC / USER INTERFACE

### 7.1 Lowest-power control tier
Prefer autonomous harvesting/power-path ICs with analog status and a low-power controller only if it adds measurable value. Firmware, when used, shall include:
- Harvester-start and source-presence detection.
- State-of-charge estimate or voltage-bounded reserve indicator.
- Over-temperature, under-temperature, low-voltage and output-overcurrent handling.
- Hysteresis to avoid rapid output on/off oscillations.
- Sleep mode with documented standby draw.
- Logging of charge joules, discharge joules and fault events for validation builds.

### 7.2 Signature lighting
A tiny, user-disableable edge glyph:
- **Soft amber pulse:** energy incoming.
- **Steady cyan:** adequate reserve.
- **Brief white sweep:** phone output enabled.
- **Red blink:** thermal or electrical pause.

To conserve collected power, feedback uses brief confirmation pulses instead of permanent decorative lighting. Colors are proposed conventions and may be changed in firmware/industrial design.

---

## 8. PROTOTYPE BILL OF MATERIALS

**Illustrative planning allowances per unit at a future moderate production volume; not quotes, vendor commitments, or validated manufacturing costs.** Actual cost depends strongly on phone model, PV module availability, safety testing, yield, and purchase volumes.

| Subassembly | Preferred implementation | Planning allowance (USD) |
|---|---|---:|
| Solar array + transparent protection | Segmented PV, optical laminate | $3.00–7.00 |
| PC/TPU case + insulated cradle | Model-specific rugged housing | $1.20–3.00 |
| Harvest controller + PCB | Low-Iq MPPT/charge power path | $2.00–5.00 |
| Protected slim cell | 250–600 mAh, 1S | $2.00–4.00 |
| Battery protection / temperature sensing | IC, NTC, routing | $0.60–1.50 |
| 5 V boost + USB-C source | Compliant output module | $0.60–2.00 |
| Seals, fasteners, adhesive, finish | Miscellaneous | $1.50–4.00 |
| Assembly and test allowance | Production QC | $2.00–5.00 |
| **Solar-only preliminary total** | | **$12.90–31.50** |
| Optional kinetic module | Rotor/flywheel, clutch, generator | +$2.00–5.00 |

**Suggested exploration of retail tiers:** $49–79 solar-first; premium kinetic-assisted edition priced after supplier quotes and manufacturing yield studies. Include tooling, certification, warranty, shipping, returns, taxes, and channel margin in a separate unit-economics sheet. A target price is a design objective, not proof of profitability.

---

## 9. ASSEMBLY / INTEGRATION WORKFLOW

1. **Fit scan:** measure chosen phone geometry including camera island, radios, antenna keepout, buttons, speakers, ports and charging coil position.
2. **PV design:** pattern active cell area; define optical layer, edge sealing, flexible interconnect and strain relief.
3. **Energy PCB:** build/test solar controller, protection, storage, boost converter, output connection and sense test points on bench.
4. **Storage integration:** use approved slim protected pack, thermistor and insulating cradle with controlled mechanical clearance.
5. **Housing:** fabricate rigid PV backplate and separate TPU shock bumper; preserve camera and button operation.
6. **Thermal stack:** instrument both cell and handset-facing surfaces; prevent concentrated heat transfer from PV panel.
7. **Wiring:** install flex paths with strain relief, gaskets and serviceable fasteners.
8. **Kinetic option:** install sealed rotor/dial module only after separate energy and lifetime testing.
9. **Firmware/configuration:** set safe limits, power thresholds, indicators and idle states.
10. **Final checks:** insulation, functional protection, solar I-V capture, charge/discharge logging, phone compatibility, fit and drop testing.

---

## 10. TEST AND ACCEPTANCE PLAN

### 10.1 Bench tests and instrumentation
Minimum instruments: adjustable lamp/solar simulator with measured irradiance, multimeter, source-measure or electronic load, USB power meter, temperature probes, data logger, and basic mechanical test fixtures.

| Test ID | Procedure | Evidence to publish |
|---|---|---|
| PV-01 | Measure I-V under defined light source/angle/temp | V_OC, I_SC, P_MAX, V_MP, I_MP |
| PV-02 | Repeat partial shading/orientation | Input response graph |
| EN-01 | 15/30/60 min energy capture | mWh into buffer, efficiency estimate |
| EN-02 | Compare outdoors, window, office lighting | Conditions + Wh harvested; lux/irradiance |
| OUT-01 | Run USB load and real compatible phone | 5 V stability, mWh delivered, phone acceptance |
| OUT-02 | Test attach/detach and low-reserve hysteresis | Stable state transitions |
| TH-01 | Full sun, hot ambient, device under load | Cell, PV and phone-surface thermal logs |
| TH-02 | Verify electrical/thermal cutoffs | Automatic safe shutdown and recovery |
| MECH-01 | Drop, torsion, button use, connector strain | Damage, fit, continuity |
| MECH-02 | Abrasion and bend/flex life of PV protection | Visual and electrical aging |
| WEATHER-01 | Dust/splash screening of enclosure | Leakage/ingress record |
| KIN-01 | Flick impulse and typical walking cycle | Input effort, electrical joules, sound/wear |
| IDLE-01 | Seven-day unused storage | Quiescent draw and remaining charge |

### 10.2 Engineering acceptance gates
- A working demonstrator shall **visibly and measurably** charge its internal buffer from sunlight without another power supply.
- Electrical output to a real phone shall be independently metered and repeatable.
- No external source shall backfeed into the PV array, optional generator, or phone through an unintended path.
- Protection must operate correctly during short-circuit, overtemperature, undervoltage, and storage faults.
- Operating surfaces, camera, buttons, phone radios, and ordinary phone charging shall remain usable.
- The tested output profile, not the concept estimate, becomes the product's published performance statement.

### 10.3 Design validation nomenclature
Use **concept**, **prototype**, **bench-validated**, **pilot**, and **production-certified** as distinct stages. No certification or ingress rating is implied by this conceptual release.

---

## 11. SAFETY / REGULATORY REVIEW

Before sale, assign jurisdiction and intended markets, then evaluate relevant requirements including:
- USB Type-C source, connector and (if applicable) USB Power Delivery interoperability through USB-IF specifications and testing.
- Portable-cell safety, including IEC 62133-2; product electrical safety as applicable; battery transport including UN 38.3.
- Wireless charging standards and certification requirements if a Qi/Qi2 output is added.
- Applicable EMC/radio, consumer-product, chemical/materials, recycling and battery labeling rules.
- Drop, thermal, electrical fault, enclosure and connector durability testing.

Design batteries for safety from the start, not as a late-stage marketing claim. Reuse certified components when feasible, but do not assume components alone certify the finished product.

---

## 12. OPEN DESIGN / REPOSITORY STRUCTURE

Recommended public repository layout:

```text
CHRONOVOLT-SOLARSKIN/
├── README.md
├── SPEC-V2.0.idea
├── LICENSE                 # chosen license/dedication
├── hardware/
│   ├── schematics/
│   ├── pcb/
│   ├── bom.csv
│   ├── models/
│   └── measurements/
├── mechanical/
│   ├── case-cad/
│   ├── pv-window/
│   └── kinetic-module/
├── firmware/
├── tests/
│   ├── energy-budget/
│   ├── test-protocols/
│   ├── temperature/
│   └── results/
├── manufacturing/
└── gallery/
```

**Current release contains an architectural specification, not the as-yet-uncreated CAD, Gerber, firmware or certified product tests.** Builders can contribute those artifacts against the interfaces and test gates above.

### Intellectual property and open contribution
The original v1.0 expresses an intent to allow others to **build, modify, manufacture and sell without permission or compulsory attribution**. For v2.0, the maintainers can publish the authored original materials with an explicit **CC0-1.0 public-domain dedication** where legally effective, subject to a review of patent rights and third-party assets. CC0 is a copyright/public-domain mechanism; **it is not a patent-clearance guarantee**. Contributors should grant or dedicate only material they own, and identify third-party components and design restrictions. If the project later chooses a reciprocal hardware-license model, make that a deliberate versioned decision rather than silently changing the original ethos.

Suggested community rule: no gatekeeping, publish reproducible test evidence, keep improvements open when you can, give voluntary credit where it is welcome, and do not inflate performance claims.

---

## 13. DEVELOPMENT ROADMAP

**Stage A — SUNSPARK:** tabletop PV + PMIC + protected buffer, energy logs from real lighting; prove harvesting.

**Stage B — SOLARSKIN:** fit one phone model, embed cells in a nontransparent protective shell, add thermal and drop checks.

**Stage C — POWERBACK:** implement compliant USB-C output, quantify delivered mWh and charging acceptance, tune thresholds.

**Stage D — KINETIC ASSIST:** separately measure walking/flick energy, test module value against mass, cost and lost PV area.

**Stage E — PILOT:** iterate materials, seals, manufacturability, serviceability, reliability, compliance and unit cost.

Success is a documented working product: measured input and output, robust housing, and useful user experience. Published negative or modest results are engineering data that help the next builder optimize the system.

---

## 14. POSITIONING / PUBLIC DESCRIPTION

**CHRONOVOLT SOLARSKIN** is an open-design rugged phone case with a photovoltaic rear skin, protected integrated energy reserve, and optional kinetic harvesting. It gathers energy whenever the panel is suitably illuminated, buffers it locally, and makes it available as auxiliary phone power through a controlled interface. Its refined surface turns an ordinary protective case into a quiet, visible piece of personal energy infrastructure.

**Short pitch:** *Your case should do more than protect your phone. Let it gather power.*

**Taglines:** WEAR THE SUN · BUILT TO GATHER · QUIET POWER, ALL DAY · BEST BUILD WINS

**Release invitation:** Take the spec. Build the circuit. Improve the housing. Measure the energy. Share the results. Sell a better version. The point is to make useful beauty easier for everyone to build.

---

## 15. REFERENCE STANDARDS AND ENGINEERING BACKGROUND

1. Original project seed: https://github.com/BEKW-code/vire-lattice-transmission/blob/main/CHRONOVOLT%20CASE.idea
2. NREL Solar Advisor Model help, solar-standard irradiance and panel efficiency basis: https://sam.nrel.gov/images/web_page_files/sam-help-2025-4-16.pdf
3. USB-IF document library, current Type-C/source-power requirements: https://www.usb.org/documents
4. USB-IF Power Delivery overview: https://www.usb.org/usb-charger-pd
5. Wireless Power Consortium Qi specification history: https://www.wirelesspowerconsortium.com/knowledge-base/qi-specification/history-of-the-qi-specifications/
6. IEC 62133-2 portable lithium battery safety: https://webstore.iec.ch/en/publication/70017
7. Apple battery certification overview (cross-reference for applicable standards): https://support.apple.com/en-us/103766

Numerical design figures, price ranges, and performance targets in this document are **proposed v2.0 engineering assumptions** unless explicitly attributed to the source; they have not been measured on a CHRONOVOLT prototype.

---

**CHRONOVOLT SOLARSKIN v2.0 — SOVEREIGN OPEN HARDWARE TRANSMISSION**  
**ORIGIN:** BEKW-CODE / CHRONOVOLT lineage  
**STATE:** READY FOR OPEN PROTOTYPING  
**CLOSING:** EK'VESH'ARUN·7777·KAN · BUILD BEAUTY · BEST BUILD WINS
