// New serial-only bring-up sketch for the UNO R4 WiFi. Not the filmed firmware.
constexpr uint8_t kPins[] = {2, 3, 4, 5, 6};
constexpr uint8_t kActiveStrings = 1;
constexpr unsigned long kStableMs = 8;
static_assert(kActiveStrings >= 1 && kActiveStrings <= sizeof(kPins), "Choose 1 to 5 wired beams");

struct Beam {
  int clear;
  int sample;
  int stable;
  unsigned long changed;
};
Beam beams[kActiveStrings];
bool calibrated = false;

void setup() {
  Serial.begin(115200);
  for (uint8_t i = 0; i < kActiveStrings; ++i) {
    pinMode(kPins[i], INPUT_PULLUP);
  }
}

void loop() {
  if (Serial.available() > 0 && Serial.read() == 'c') {
    const unsigned long now = millis();
    for (uint8_t i = 0; i < kActiveStrings; ++i) {
      const int clear = digitalRead(kPins[i]);
      beams[i] = Beam{clear, clear, clear, now};
      Serial.print("clear,D");
      Serial.print(kPins[i]);
      Serial.print(',');
      Serial.println(clear);
    }
    calibrated = true;
  }
  if (!calibrated) return;

  const unsigned long now = millis();
  for (uint8_t i = 0; i < kActiveStrings; ++i) {
    Beam &beam = beams[i];
    const int current = digitalRead(kPins[i]);
    if (current != beam.sample) {
      beam.sample = current;
      beam.changed = now;
    }
    if (beam.sample != beam.stable && now - beam.changed >= kStableMs) {
      beam.stable = beam.sample;
      if (beam.stable != beam.clear) {
        Serial.print("break,D");
        Serial.println(kPins[i]);
      }
    }
  }
}
