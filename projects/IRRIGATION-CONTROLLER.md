# Indoor irrigation controller

The concept evolved from a three-zone Nano Every prototype to a proposed expanded ESP32 Wi-Fi version. It is not a validated installation. Confirm the intended board, RTC module, relay interface, load and power supply before choosing pins. Use LEDs or dummy loads for early tests.

Requirements to confirm: schedule source, missed-watering behavior, one-zone-at-a-time interlock, max duration per zone, manual override rules, and safe behavior when the clock fails or Wi-Fi is unavailable.

| Scenario | Proposed acceptance criterion |
|---|---|
| Power-up/reset | All outputs stay off; validate reset-time hardware levels, not only setup() behavior. |
| Clock missing/invalid | Automatic watering stays off and diagnostics identify the fault. |
| Two schedules collide | Never energize two outputs; apply the documented arbitration policy. |
| Command or timer hangs | Verify the configured max-run cutoff still works under the specified fault; document faults firmware cannot handle alone. |
| Power returns mid-window | Apply an explicit missed-watering policy; do not replay events by surprise. |
| Wi-Fi unavailable | Document whether and how the local schedule continues. |

Keep water and electronics physically isolated. Confirm the electrical and mechanical design with the actual parts before using water. Do not prototype mains wiring on a breadboard.
