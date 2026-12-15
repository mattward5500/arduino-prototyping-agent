# From idea to bench

1. **Identify:** record exact hardware markings and board/core version. Write expected inputs, outputs, and failure behavior. Collect one authoritative reference per component.
2. **Wire unpowered:** check rails, polarity, common ground, signal voltage, physical pin positions, and the USB cable type. Check loads and power budget separately from logic.
3. **Run one observation:** one sensor with serial output on change, or a harmless output like an LED. Record idle and active values. If something fails, isolate power, wiring, then code before adding features.
4. **Integrate:** add one subsystem at a time. Use elapsed-time comparisons with unsigned arithmetic for millis() rollover where needed; avoid delay() in a loop that must remain responsive. Separate input events from output behavior.
5. **Compile for the board:** use `arduino-cli board list`, `arduino-cli board listall` and `arduino-cli core list` to resolve the target. With an installed core, use `arduino-cli compile --fqbn <resolved-board> <sketch-folder>`, or `arduino-cli compile --profile <profile> <sketch-folder>` if a profile exists. Replace placeholders; do not paste them literally. Record the CLI/core/library versions and compile result. Upload only after approval.
6. **Prove it at the bench:** record actual observation separately from expectation. Try a clean boot, normal operation, quick repeat, sensor disconnection, and realistic conditions as appropriate. Test actuators with harmless stand-ins before real loads.
