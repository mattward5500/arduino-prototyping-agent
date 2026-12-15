# Board cards

## Pico 2 with headers (SC1632)
- RP2350, Micro-USB data cable, 3.3 V logic in this lab; keep GPIO signal and pull-ups at 3.3 V. 3V3(OUT) is physical pin 36. GP numbers are not physical header positions.
- Arduino C++: use the Arduino-Pico core described in SOURCES.md; select Raspberry Pi Pico 2, not Pico, Pico 2 W, or a generic RP board. Resolve the fully qualified board name locally.
- Mac audio path: run the maintainer's TinyUSB MIDI example with the supported USB stack; verify note events before sensor integration. Standalone path can use I²S and a compatible amp. Do not assume the USB MIDI and audio configurations have been tested together.

## Arduino Uno R4 WiFi
- 5 V GPIO, USB-C, Renesas Arduino core, A0 DAC, ESP32-S3 connectivity; do not confuse it with the Uno R3 or R4 Minima.
- Stock Mac prototype path: USB serial plus a Mac MIDI bridge if using GarageBand; do not assume native USB MIDI is available in the stock configuration.
- 52Pi KZ-0054 has separate amplifier and speaker for DAC experiments. Confirm the actual amp pin labels, rating and power before connecting it; do not attach a speaker directly to A0.

## ESP32 (future Wi-Fi builds)
- Identify exact module/dev board, chip family and manufacturer pinout. Do not assume all ESP32 boards have the same GPIO or boot constraints.
- Check strapping, reserved, and input-only pins for the chosen variant; avoid pins with unsafe reset behavior for relay control. Verify I²C pull-up voltage and whether exact relay inputs work with the chosen logic level.
- Confirm safe-off behavior during reset, with Wi-Fi absent, and on RTC errors. Do not rely on firmware alone for a safe relay state before boot.
