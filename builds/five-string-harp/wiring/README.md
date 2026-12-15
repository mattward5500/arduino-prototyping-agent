# Five-string harp: wiring diagram v3 (prototype 1, Mac-tethered enclosure)

**Verification: Not run.** Built from manufacturer sources. Nothing has been compiled, simulated or tested on the bench.

## Files
- `harp-uno-r4-wiring.png`: the diagram. A top-down physical view at 8 px/mm, 2000 x 1700 px.
- `harp-uno-r4-wiring.overlay.png`: the wire and label overlay on its own, with a transparent background.
- `harp-uno-r4-wiring.source.svg`: an editable layer file. It links the component PNGs in `../../../assets/components/`, and the overlay is a separate group on top.
- `harp-uno-r4-wiring.connections.tsv`: the table below.
- `tools/build_assets.py` and `tools/compose.py` regenerate the assets and the diagram. Every wire endpoint is read from a component JSON pin map, and every wire is written as one row of the table.

## Prototype 1 planning scope
- **Outside the enclosure:** the UNO R4 WiFi and the breadboard, on the 52Pi tray. The board is powered and read over USB-C from the Mac. There's no battery, speaker or amp yet.
- **Inside the 3D-printed enclosure:** only the five #2168 pairs and their leads. The drawing shows a placeholder enclosure, not the final CAD. See the separate enclosure handoff before choosing a cable exit.
- **Cable run:** 25 leads leave the enclosure, in two bundles.
  - **Slot 1:** the 10 emitter leads (5 red, 5 black).
  - **Slot 2:** the 15 receiver leads (5 white, 5 red, 5 black).
- **Extensions:** each lead's header-pin end goes into the female end of a female-to-male jumper, and the jumper's male end goes into the breadboard hole in the table. These joints are the dark marks just outside the wall.
- **Lead length:** each #2168 lead is only 250 mm. An emitter's leads have to cross the beam gap of about 25 cm inside the enclosure before they reach Slot 1. Measure every run before you print, and chain jumpers if needed. Make the slots big enough to pass a Dupont housing, or the jumpers can't be swapped later.
- **Rails:** all power sharing happens on the breadboard outside, so nothing in the enclosure is spliced or soldered. A later version could put a small 5 V/GND bus inside the enclosure. That would cut the cable from 25 conductors to 7 (5V, GND and the 5 signals), but it isn't part of prototype 1.

## Hardware
- **Board:** Arduino UNO R4 WiFi (ABX00087). Owned. USB-C powered, component side up.
- **Breadboard:** the full-size 830-point breadboard from the 52Pi kit, outside the enclosure. Owned. Its position on the tray is assumed.
- **Extensions:** 25 female-to-male jumpers. Your inventory lists a "Dupont wire pack", but its jumper type isn't confirmed. 52Pi's packing list is only an image, and I couldn't open it. Check that the pack includes female-to-male jumpers, or buy some.
- **Sensors:** 5 Adafruit #2168 IR break-beam pairs (5 mm, header ends). Not included in the starter kit inventory.
- **Stages:** all five pairs are drawn, and each is tagged with its stage. Stage 1 is string A only, Stage 2 adds B, and Stage 3 adds C to E.

## Component images (assets/components/)
| Image + pin map | Source | Licence | Saved |
|---|---|---|---|
| `uno-r4-wifi-abx00087-top.png/.json` | Manufacturer: arduino/docs-content @ 05030db, `content/hardware/uno/boards/uno-r4-wifi/image.svg`, rendered so the 6.59-unit header pitch = 2.54 mm | CC BY-SA 4.0 | Yes |
| `breadboard-830-vertical-top.png/.json` | Drawn. The project files have no top-down image of the 52Pi breadboard, and 52Pi's kit page gives no layout or reuse terms. | Original | Yes |
| `adafruit-2168-ir-receiver-top.png/.json` | Drawn. Adafruit's photos are angled, and their reuse terms weren't confirmed. Lead colours are verified; body size is illustrative. | Original | Yes |
| `adafruit-2168-ir-emitter-top.png/.json` | Drawn, as above. In the diagram it's mirrored so it faces the receiver. | Original | Yes |

Board pin centres come from the pad coordinates in Arduino's SVG. I checked them visually with a marker overlay, and their order against the datasheet pin tables.

## Changes in v3
This version applies the prototype 1 scope. The harp frame became an enclosure that holds only the sensors. I added the two cable slots, the female-to-male extension joints and the USB-C cable to the Mac. Every endpoint is unchanged from v2.

## Changes from v1
The board, pins, D2 to D6 mapping, stage plan and power path are unchanged. **The breadboard hole and rail numbers moved.** v1 drew a hole beside every strip on the rails, but real 830-point boards group rail holes in fives with gaps between groups. That left some v1 rail rows on gaps. The strings are now 6 strips apart (13, 19, 25, 31, 37) so that every rail lead lands on a real hole. Any free hole on the correct rail works electrically.

## Connection table
Every sensor lead runs from the enclosure through a female-to-male extension to the hole listed.

| # | From | To | Wire | Voltage | Purpose | Stage |
|---|---|---|---|---|---|---|
| 1 | UNO 5V (JANALOG pin 5) | Right + rail, beside strip 40 | red jumper | 5 V (about 4.7 V on USB) | Sensor supply | 1 |
| 2 | UNO GND (JANALOG pin 6) | Right - rail, beside strip 41 | black jumper | 0 V | Common ground | 1 |
| 3 | UNO D2 (JDIGITAL) | Hole 37a | orange jumper | 5 V logic, INPUT_PULLUP | String A signal (C4 / MIDI 60) | 1 |
| 4 | #2168 receiver A, white lead | Hole 37e | sensor lead + F-M extension | open-collector out | Signal to D2 through strip 37 | 1 |
| 5 | #2168 receiver A, red lead | Right + rail, beside strip 38 | sensor lead + F-M extension | 5 V | Receiver supply | 1 |
| 6 | #2168 receiver A, black lead | Right - rail, beside strip 39 | sensor lead + F-M extension | 0 V | Receiver ground | 1 |
| 7 | #2168 emitter A, black lead | Right - rail, beside strip 2 | sensor lead + F-M extension | 0 V | Emitter ground | 1 |
| 8 | #2168 emitter A, red lead | Right + rail, beside strip 3 | sensor lead + F-M extension | 5 V | Emitter supply | 1 |
| 9 | UNO D3 (JDIGITAL) | Hole 31a | yellow jumper | 5 V logic, INPUT_PULLUP | String B signal (D4 / MIDI 62) | 2 |
| 10 | #2168 receiver B, white lead | Hole 31e | sensor lead + F-M extension | open-collector out | Signal to D3 through strip 31 | 2 |
| 11 | #2168 receiver B, red lead | Right + rail, beside strip 32 | sensor lead + F-M extension | 5 V | Receiver supply | 2 |
| 12 | #2168 receiver B, black lead | Right - rail, beside strip 33 | sensor lead + F-M extension | 0 V | Receiver ground | 2 |
| 13 | #2168 emitter B, black lead | Right - rail, beside strip 4 | sensor lead + F-M extension | 0 V | Emitter ground | 2 |
| 14 | #2168 emitter B, red lead | Right + rail, beside strip 5 | sensor lead + F-M extension | 5 V | Emitter supply | 2 |
| 15 | UNO D4 (JDIGITAL) | Hole 25a | green jumper | 5 V logic, INPUT_PULLUP | String C signal (E4 / MIDI 64) | 3 |
| 16 | UNO D5 (JDIGITAL) | Hole 19a | blue jumper | 5 V logic, INPUT_PULLUP | String D signal (G4 / MIDI 67) | 3 |
| 17 | UNO D6 (JDIGITAL) | Hole 13a | purple jumper | 5 V logic, INPUT_PULLUP | String E signal (A4 / MIDI 69) | 3 |
| 18 | #2168 receiver C, white lead | Hole 25e | sensor lead + F-M extension | open-collector out | Signal to D4 through strip 25 | 3 |
| 19 | #2168 receiver C, red lead | Right + rail, beside strip 26 | sensor lead + F-M extension | 5 V | Receiver supply | 3 |
| 20 | #2168 receiver C, black lead | Right - rail, beside strip 27 | sensor lead + F-M extension | 0 V | Receiver ground | 3 |
| 21 | #2168 receiver D, white lead | Hole 19e | sensor lead + F-M extension | open-collector out | Signal to D5 through strip 19 | 3 |
| 22 | #2168 receiver D, red lead | Right + rail, beside strip 20 | sensor lead + F-M extension | 5 V | Receiver supply | 3 |
| 23 | #2168 receiver D, black lead | Right - rail, beside strip 21 | sensor lead + F-M extension | 0 V | Receiver ground | 3 |
| 24 | #2168 receiver E, white lead | Hole 13e | sensor lead + F-M extension | open-collector out | Signal to D6 through strip 13 | 3 |
| 25 | #2168 receiver E, red lead | Right + rail, beside strip 14 | sensor lead + F-M extension | 5 V | Receiver supply | 3 |
| 26 | #2168 receiver E, black lead | Right - rail, beside strip 15 | sensor lead + F-M extension | 0 V | Receiver ground | 3 |
| 27 | #2168 emitter C, black lead | Right - rail, beside strip 6 | sensor lead + F-M extension | 0 V | Emitter ground | 3 |
| 28 | #2168 emitter C, red lead | Right + rail, beside strip 8 | sensor lead + F-M extension | 5 V | Emitter supply | 3 |
| 29 | #2168 emitter D, black lead | Right - rail, beside strip 9 | sensor lead + F-M extension | 0 V | Emitter ground | 3 |
| 30 | #2168 emitter D, red lead | Right + rail, beside strip 10 | sensor lead + F-M extension | 5 V | Emitter supply | 3 |
| 31 | #2168 emitter E, black lead | Right - rail, beside strip 11 | sensor lead + F-M extension | 0 V | Emitter ground | 3 |
| 32 | #2168 emitter E, red lead | Right + rail, beside strip 12 | sensor lead + F-M extension | 5 V | Emitter supply | 3 |

On the breadboard, holes a to e of one numbered strip are joined. That's how each D-pin jumper (hole a) reaches its receiver's white lead (hole e).

## Checks
- **Supply:** the #2168 is rated 3.3 to 5.5 V. On USB, the R4's 5 V rail is about 4.7 V because of the Schottky diode drop.
- **Current:** each emitter draws about 20 mA at 5 V, so about 100 mA for all five. Adafruit doesn't publish the receiver draw.
- **Pull-ups:** the receiver output is open collector, so use `INPUT_PULLUP`. It pulls up to the R4's 5 V logic, and no external resistors are needed.
- **Polarity:** Record the idle and blocked levels on your actual receiver before selecting a trigger edge.
- **Pin conflicts:** D2 to D6 are plain inputs. The CAN function on D4/D5 is unused. D0/D1, I2C and the LED matrix pins aren't touched.
- **Pin current:** only pull-up current flows into the GPIOs, well under the 8 mA per-pin limit.
- **Split rails:** rail holes beside strips 2 to 41 are used. If your rails break midway, bridge them.

## Sources
- arduino/docs-content @ `05030db859aca6a949e0e0535fa0dec8678cdaea`:
  - `content/hardware/uno/boards/uno-r4-wifi/datasheet/en-datasheet.md`: sections 12.1 and 12.2 (header pin order), Pin Current (8 mA), Power Options (about 4.7 V over USB), and the LED matrix pins.
  - `content/hardware/uno/boards/uno-r4-wifi/tech-specs.yml`: 5 V operating voltage, 8 mA per I/O pin.
  - `content/hardware/uno/boards/uno-r4-wifi/image.svg`: the board image.
  - `LICENSE.md`: CC BY-SA 4.0.
- [docs.arduino.cc UNO R4 WiFi](https://docs.arduino.cc/hardware/uno-r4-wifi/): the same datasheet. Use the linked manufacturer pinout and datasheet.
- [Adafruit #2168 product page](https://www.adafruit.com/product/2168) and [IR Breakbeam guide, Arduino page](https://learn.adafruit.com/ir-breakbeam-sensors/arduino): supply range, current, open-collector output, lead colours, 250 mm leads.
- [Current Uno R4 WiFi build guide](../README.md): pin mapping, notes and staged tests.

## Unresolved
1. The enclosure geometry: the slot positions and lead lengths, and whether 250 mm leads plus one jumper reach the tray.
2. Whether the kit's Dupont pack includes female-to-male jumpers.
3. Confirm the actual #2168 lead colours and that the header ends fit the breadboard.
4. Check whether your breadboard's rails are split and how its rail holes line up. Then use any hole on the correct rail.
5. The board and breadboard positions on the 52Pi tray are assumed.
6. The breadboard and sensor images are drawings, not photos. Replace them if you find a manufacturer top view with usable reuse terms.
