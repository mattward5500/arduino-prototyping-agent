# Five-string optical harp · UNO R4 WiFi

Each infrared break beam is an invisible string. The USB-tethered prototype keeps the board and breadboard outside the printed frame, with only sensors and wires in the print.

## Hardware
- Arduino UNO R4 WiFi (ABX00087), USB-C **data** cable, and solderless breadboard.
- Up to five Adafruit #2168 IR break-beam pairs, and suitable jumper extensions. Start with one pair. Measure housing and factory leads before sizing the enclosure.
- On this Uno build, power red leads from the verified board supply rail, black leads to common ground, and each white receiver lead to its own input using the pull-up. Do not apply this 5 V wiring to 3.3 V GPIO boards. Check split breadboard rails and the current budget before adding pairs.

| String | UNO GPIO | Planned note |
|---|---|---|
| A | D2 | C4 |
| B | D3 | D4 |
| C | D4 | E4 |
| D | D5 | G4 |
| E | D6 | A4 |

See the [wiring diagram and table](wiring/README.md), [diagram PNG](wiring/harp-uno-r4-wiring.png), and [enclosure design handoff](enclosure/MODELING-AGENT-CONTEXT.md). The wiring drawing and enclosure handoff describe different cable exit layouts (two slots vs. one lower-spine exit); measure and select one before printing.

## Verify inputs first
1. Wire only D2 and align the beam with power off before plugging in. Open the [starter diagnostic](HarpBeamCheck/HarpBeamCheck.ino) in the Arduino IDE with **Arduino UNO R4 WiFi** selected. This is a new starter sketch, not the original demo firmware or Mac audio program.
2. With the core installed, compile without touching hardware: `arduino-cli compile --fqbn arduino:renesas_uno:unor4wifi builds/five-string-harp/HarpBeamCheck` (from the repo root). For the bench test, upload from the IDE when ready and open Serial Monitor at 115200.
3. With all active beams clear, send `c` in Serial Monitor to record the clear signal level. Swipe once; expect one `break,D2` line and no repeats while held. Move away and repeat. Do not calibrate over a misaligned or blocked beam.
4. Add D3, update `kActiveStrings` to 2 and verify blocking each beam doesn't trip the neighbor. Then add the others, set it to 5, retest each beam and then two together. Test with the actual desk lighting and the final beam distance.
5. Once inputs are reliable, add a host audio/MIDI bridge or a separately designed audio stage. The diagnostic does not play audio or claim compatibility with the original Mac playback script.

**Hardware verification for this package: Not run.** The wiring files are reference plans. The original Mac-local demo firmware and audio are not bundled.
