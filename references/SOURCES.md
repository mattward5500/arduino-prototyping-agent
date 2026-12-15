# Source index

Use the board maker for electrical limits and the Arduino core or library maintainer for software. Resolve conflicting advice by exact board, exact module, and the installed version. Prefer a specific release or commit over a moving branch when recording dependencies.

## Universal
- [Arduino language reference](https://docs.arduino.cc/language-reference/): GPIO, time, Serial and communication APIs.
- [Built-in examples](https://docs.arduino.cc/built-in-examples/): Input Pullup Serial, State Change Detection, and Blink Without Delay.
- [Arduino CLI compile](https://arduino.github.io/arduino-cli/latest/commands/arduino-cli_compile/) and [sketch metadata](https://arduino.github.io/arduino-cli/latest/sketch-specification/): compile commands and reproducible dependency profiles.
- [Wokwi supported hardware](https://docs.wokwi.com/getting-started/supported-hardware): verify exact board and peripheral support before simulating. Its AVR Uno is not an Uno R4. Simulation cannot verify real optical or power behavior.

## Boards and kit
- [Uno R4 WiFi manual](https://docs.arduino.cc/tutorials/uno-r4-wifi/cheat-sheet), [Arduino Renesas core](https://github.com/arduino/ArduinoCore-renesas), and [52Pi KZ-0054 kit](https://docs.52pi.com/md/kz-0054/whatinkit/).
- [Raspberry Pi Pico series](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html) and [Arduino-Pico installation](https://arduino-pico.readthedocs.io/en/latest/install.html), [USB](https://arduino-pico.readthedocs.io/en/latest/usb.html), and [I²S](https://arduino-pico.readthedocs.io/en/latest/i2s.html).
- [Espressif Arduino ESP32 documentation](https://docs.espressif.com/projects/arduino-esp32/en/latest/): choose the precise ESP32 board before assigning pins.

## Parts and workflows
- [Adafruit #2168 specs](https://www.adafruit.com/product/2168) and [wiring example](https://learn.adafruit.com/ir-breakbeam-sensors/arduino): compatible supply, open-collector output, test sketch and ambient-light limits.
- [Adafruit TinyUSB MIDI example](https://github.com/adafruit/Adafruit_TinyUSB_Arduino/blob/master/examples/MIDI/midi_test/midi_test.ino): confirm USB MIDI by itself before integrating the break beams.
- [Apple IAC setup](https://support.apple.com/en-us/guide/audio-midi-setup/ams1013/mac): virtual MIDI routing when using a Mac serial-to-MIDI bridge.
- [Adafruit MAX98357A guide](https://learn.adafruit.com/adafruit-max98357-i2s-class-d-mono-amp): optional digital amp for a later Pico audio build. Do not assume the kit's analog amp uses this interface.
- [RTClib maintainer repository](https://github.com/adafruit/RTClib) and [DS3231 manufacturer datasheet page](https://www.analog.com/en/products/ds3231.html): RTC behavior and library usage. The breakout module may have different supply and pull-up circuitry from the bare chip.
- [Claude Code project memory](https://code.claude.com/docs/en/memory) and [Claude Project setup](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects).

## Primary board documents and reference revisions
- [Arduino documentation source](https://github.com/arduino/docs-content/tree/main/content) and [published Uno R4 WiFi hardware page](https://docs.arduino.cc/hardware/uno-r4-wifi/), including official pinout and datasheet.
- [Arduino Renesas board definitions](https://github.com/arduino/ArduinoCore-renesas/blob/main/boards.txt): WiFi target is `arduino:renesas_uno:unor4wifi`; confirm your installed version with `arduino-cli board listall`.
- [Pico 2 official pinout and datasheet](https://pip.raspberrypi.com/categories/1005-raspberry-pi-pico-2) and [Pico 2 H SC1632 resources, including STEP](https://pip.raspberrypi.com/categories/1264-raspberry-pi-pico-2-h).
- [Adafruit #2168 linked datasheet](https://cdn-shop.adafruit.com/product-files/2168/C2917.pdf). Its dimensions and cable length differ from the product listing; measure the actual component before final CAD.
- [AGENTS.md convention](https://agents.md/) and [Claude Code project memory](https://code.claude.com/docs/en/memory).
