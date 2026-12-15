# Context for the 3D modeling agent: Harp/Lyre v1 sensor enclosure

## What this is
This is a C-shaped "invisible harp" frame with five vertical IR beams, which act as the strings. A hand breaking a beam plays a note.

- **Electronics location:** version 1 keeps all the electronics outside the print. The controller is an Arduino UNO R4 WiFi on a breadboard. It sits on the desk and runs over USB-C from a Mac.
- **What the print holds:** only the five IR break-beam pairs and their wires, plus a single wire-bundle exit.
- **Layout (from Matt's sketch):** the emitters sit along the top arm pointing down, and the receivers sit along the bottom arm pointing up. Wires run inside the arms and down the spine to one bundle exit at the lower spine. The open side faces away from the spine.

Legend for confidence: **[V]** comes from a vendor source. **[C]** conflicts between vendor sources, so design for the worse value. **[E]** is an engineering estimate that needs a bench test. **[U]** is unknown, so measure the real part before you finalise.

## Parts inside the enclosure
| Qty | Part | Notes |
|---|---|---|
| 5 | Adafruit #2168 IR break-beam emitter (5 mm LED, 2 leads: red, black) | [V] |
| 5 | Adafruit #2168 IR break-beam receiver (5 mm LED, 3 leads: red, black, white) | [V] |
| 25 | Sensor leads (10 from emitters, 15 from receivers) | Each lead ends in a male header pin [V] |
| up to 25 | Extension wires or female-to-male Dupont jumpers to reach the bundle exit | See "Lead length" below [E] |

Nothing else goes inside: no board, battery, speaker, PCB or screws for electronics.

## Sensor body: one half of a pair (emitter and receiver look alike)
- **Body size:** 20 x 10 x 8 mm per Adafruit [V]. The manufacturer datasheet (part QT50CM) says 20 x 10 x **9** mm [C]. Design the pocket for **20.0 x 10.0 x 9.0 mm plus 0.3 mm clearance per side**, and keep it easy to adjust.
- **Weight:** 3 g per half [V].
- **Mounting holes:** Adafruit's photos show mounting holes, but no size or spacing is published [U]. Don't rely on screw holes yet. Use a snug pocket with a retention feature, such as a snap lip, a printed clip, or a slot for a dab of hot glue.
- **LED and beam axis:** the LED is 5 mm [V]. Which face the LED sits on, and where the cable leaves the body, are not published [U]. Measure one part, then orient the pocket so the LED axis points straight across the gap: emitter down, receiver up.

## Optics and spacing
- **Beam and acceptance angle:** 10 degrees [V]. The datasheet gives a receiver angle of less than 10 degrees.
- **Rated range:** about 50 cm [V]. Keep the **beam gap (emitter face to receiver face) at 30 cm or less**, with **about 25 cm as the target** [E]. The prototype brief tests at about 25 cm.
- **Alignment:** each receiver must sit within about ±5 degrees of its emitter's axis [E, from the 10 degree spec]. Put each emitter directly above its receiver, at the same pitch and the same offset from the spine on both arms. Both arms must be parallel and must not sag. Make the arms stiff, and add a rib if a long arm flexes.
- **String pitch (centre to centre):** at 25 cm, a 10 degree cone spreads to about 44 mm across. Use a pitch of **at least 40 mm, with 45 to 50 mm recommended** [E]. That cuts crosstalk between neighbouring beams and leaves a finger-width gap. Make pitch a parameter.
- **Apertures and shading:** put each LED behind a **5.5 to 6 mm round aperture recessed 8 to 15 mm** into the arm wall [E]. The recess narrows the beam and shades the receivers. Sunlight contains IR and can mask a break [V], so this matters near windows. Don't put a window, lens or paint over the aperture.
- **Inner faces:** a matte, dark interior finish near the apertures is a good idea [E]. Avoid glossy surfaces that can reflect IR into a neighbouring receiver.
- **String order:** position 1, nearest the spine, is string A (C4, Arduino D2), up to position 5, the open end, which is string E (A4, D6). This is an assumption and can be swapped in firmware.

## Lead length and routing (important)
- **Factory lead length:** Adafruit gives 250 mm [V], but the datasheet gives 150 mm [C]. **Design for 150 mm**, then check the real parts.
- **Rough path:** sensor to spine along an arm, plus down the spine to the exit. With a 45 mm pitch, the farthest sensor is about 180 to 230 mm from the spine. A 25 to 30 cm tall spine puts the top-arm sensors **400 to 550 mm from the exit**. The factory leads won't reach, so most leads need extending inside the print [E].
- **Extensions:** use female-to-male Dupont jumpers (no solder) or soldered and heat-shrunk splices. Each Dupont joint is a rigid plug about 2.6 x 2.6 x 14 mm [E, typical 2.54 mm-pitch housing; measure yours]. Joints must not sit in a tight bend.
- **Channels:** give each arm and the spine an internal channel with a **removable cover or split shell**, so wires can be laid in and joints reached. Don't use a closed tube the wires have to be threaded through.
  - **Wire size:** the gauge isn't published [U]. Assume about 1.3 mm outer diameter per wire [E].
  - **Spine channel, wires only:** sized for 25 wires, at least about 10 x 8 mm.
  - **Joints:** where Dupont joints sit, allow at least about 16 x 12 mm, or add a **junction bay** near the bundle exit with a lid.
- **Bend radius:** keep at least about 5 mm on the inside of the spine-to-arm corners. Round the edges that wires pass over.
- **Possible v2 change:** if power is bussed inside the frame later, the bundle drops from 25 wires to 7 (5 V, GND and 5 signals). Leave the channels big enough that this is optional.

## Bundle exit and strain relief
- **Position:** one exit at the lower spine, on the side or back facing the desk and controller, as in the sketch.
- **Size:** at least a **12 mm opening** for 25 wires. Add a strain relief, such as a printed two-screw saddle clamp, a cable-tie anchor or a grommet seat, so a tug on the bundle never pulls on the sensor leads or joints.
- **Outside the print:** the bundle runs to the breadboard on the desk. That length is set by the user's layout [U]. Each wire ends in a male pin that plugs into the breadboard.

## Controller (external in v1, for reference only)
- **Board:** Arduino UNO R4 WiFi (ABX00087), 68.85 x 53.34 mm [V, Arduino docs-content tech-specs.yml]. Don't model a bay for it in v1.
- **Mounting:** it sits on its kit tray with the breadboard, beside the Mac. It connects over USB-C, which provides both power and data.

## Electrical and environment notes for the model
- **Voltage:** everything inside runs at 5 V or less, and the emitters draw about 20 mA each [V]. Heat is negligible.
- **Environment:** indoor use only. The sensors aren't waterproof, and they're rated for -25 to 60 °C [V].
- **Hand clearance:** the open side of the C must leave room for a hand to pass through each beam from the front, as in the sketch.

## Parameters to expose in the CAD
Pitch, beam gap, number of strings (5), pocket length, width and height with clearance, aperture diameter and recess depth, arm wall thickness, channel width and height, junction bay size, bundle exit diameter, and corner radius.

## Open items to resolve with real parts
1. Measure the body size, LED position, mounting-hole size and spacing, cable exit point and wire diameter.
2. Measure the actual lead length, 150 or 250 mm.
3. Choose the joint method, Dupont or solder splice, which sets the channel and junction bay size.
4. Bench-check crosstalk at the chosen pitch and gap, with both neighbours lit, before the final print.

## Sources
- [Adafruit product 2168](https://www.adafruit.com/product/2168): dimensions, weight, angle, range, supply, current, cable length, lead colours.
- Datasheet linked from that page, [C2917.pdf (QT50CM)](https://cdn-shop.adafruit.com/product-files/2168/C2917.pdf): 20 x 10 x 9 mm, 15 cm cable, receiver angle under 10 degrees, indoor use, -25 to 60 °C.
- [Adafruit IR Breakbeam guide](https://learn.adafruit.com/ir-breakbeam-sensors): wire colours, sunlight warning.
- arduino/docs-content `content/hardware/uno/boards/uno-r4-wifi/tech-specs.yml`: board size.
- Matt's sketch "Harp / Lyre Prototype: Sensor Layout Concept": frame layout.
