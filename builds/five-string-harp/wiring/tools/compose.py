#!/usr/bin/env python3
"""Compose the harp wiring PNG: reusable component PNGs (base layer) + vector wire/label overlay.
Usage: compose.py <assets/components dir> <output dir>
Every wire endpoint comes from a component JSON pin map, and every wire is also a row of the connection table."""
import base64, json, os, subprocess, sys

ASSETS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
def load(name):
    return json.load(open(os.path.join(ASSETS, name + ".json")))
UNO, BB = load("uno-r4-wifi-abx00087-top"), load("breadboard-830-vertical-top")
RX, TX = load("adafruit-2168-ir-receiver-top"), load("adafruit-2168-ir-emitter-top")
W, H = 2000, 1700
P = 2.54 * 8

# ---------------- placement ----------------
UW, UH = UNO["size_px"]
BOX, BOY = 60.0, 260.0                       # board rotated 90 deg clockwise: USB-C at top, JDIGITAL on the right
def uno(label_or_key):
    pins = UNO["pins"]
    if label_or_key in pins:
        x, y = pins[label_or_key]["xy"]
    else:
        hits = [v for v in pins.values() if v["label"] == label_or_key]
        assert len(hits) == 1, label_or_key
        x, y = hits[0]["xy"]
    return (BOX + UH - y, BOY + x)
BBW, BBH = BB["size_px"]
BBX = 560.0
BBY = uno("D4")[1] - BB["pins"]["25a"][1]    # strip 25 lines up with D4
def bb(key):
    x, y = BB["pins"][key]
    return (BBX + x, BBY + y)
RXW, RXH = RX["size_px"]
TXW, TXH = TX["size_px"]
RX0, TX0 = 1150.0, 1650.0
WALL = 1112.0   # enclosure left wall (cable slots)
JOINTS = []      # (x, y) where a sensor lead meets its female-to-male extension, just outside the wall

# strings: name, pin, note, white strip, stage
STRINGS = [("A", "D2", "C4 / MIDI 60", 37, 1), ("B", "D3", "D4 / MIDI 62", 31, 2), ("C", "D4", "E4 / MIDI 64", 25, 3),
           ("D", "D5", "G4 / MIDI 67", 19, 3), ("E", "D6", "A4 / MIDI 69", 13, 3)]
EMIT_RAIL_ROWS = [2, 3, 4, 5, 6, 8, 9, 10, 11, 12]    # A black, A red, B black, ... E red (rail holes in groups of 5)
FEED_ROWS = (40, 41)
JCOL = {"D2": ("#f28c28", "orange"), "D3": ("#e6c200", "yellow"), "D4": ("#2e9e4f", "green"),
        "D5": ("#2f6fd6", "blue"), "D6": ("#8e44ad", "purple")}
RED, BLACK, WHITE = "#d62828", "#1f1f1f", "#f4f4f4"
STAGE_COL = {1: "#1b7f3b", 2: "#b8860b", 3: "#666666"}

base, over, conns = [], [], []
def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def text(x, y, s, size=13, anchor="start", weight="normal", fill="#1a1a1a", halo=False):
    h = ' stroke="#fbfaf7" stroke-width="4" paint-order="stroke"' if halo else ""
    over.append('<text x="%.1f" y="%.1f" font-size="%s" text-anchor="%s" font-weight="%s" fill="%s"%s>%s</text>' % (x, y, size, anchor, weight, fill, h, esc(s)))
def label_on_dark(x, y, s, anchor, bold):
    over.append('<text x="%.1f" y="%.1f" font-size="11" text-anchor="%s" font-weight="%s" fill="#fff" stroke="#062e33" stroke-width="3" paint-order="stroke">%s</text>' % (x, y, anchor, "bold" if bold else "normal", esc(s)))
def wire(pts, color, wid=5.0, wid_id=None):
    d = "M" + " L".join("%.1f,%.1f" % p for p in pts)
    g = '<g id="%s">' % wid_id if wid_id else "<g>"
    g += '<path d="%s" fill="none" stroke="#000" stroke-opacity="0.6" stroke-width="%.1f" stroke-linejoin="round" stroke-linecap="round"/>' % (d, wid + 2.4)
    g += '<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linejoin="round" stroke-linecap="round"/>' % (d, color, wid)
    for p in (pts[0], pts[-1]):
        g += '<circle cx="%.1f" cy="%.1f" r="5" fill="%s" stroke="#000" stroke-width="1.8"/>' % (p[0], p[1], color)
    over.append(g + "</g>")
def image(name, x, y, w, h, transform=""):
    base.append(dict(name=name, x=x, y=y, w=w, h=h, t=transform))

# ---------------- base layer: component images ----------------
image("uno-r4-wifi-abx00087-top", 0, 0, UW, UH, "translate(%.1f,%.1f) rotate(90)" % (BOX + UH, BOY))
image("breadboard-830-vertical-top", BBX, BBY, BBW, BBH)
def rx_y(w):
    return bb("e%d" % 0 if False else "%de" % (w + 1))[1] - RX["pins"]["red"]["xy"][1]
for name, pin, note, w, stage in STRINGS:
    y = rx_y(w)
    image("adafruit-2168-ir-receiver-top", RX0, y, RXW, RXH)
    image("adafruit-2168-ir-emitter-top", 0, 0, TXW, TXH, "translate(%.1f,%.1f) scale(-1,1)" % (TX0 + TXW, y))

# ---------------- overlay ----------------
text(30, 40, "Five-string invisible harp: raw beam wiring, Arduino UNO R4 WiFi (ABX00087) on a full-size breadboard, USB-C from the Mac (prototype 1)", 24, weight="bold")
text(30, 66, "Top-down physical view at 8 px/mm. Component images: board from Arduino (CC BY-SA 4.0); breadboard and #2168 sensors drawn once and reused. "
     "Sensors, cables and the 25 cm beam are not to scale.", 13, fill="#444")
text(30, 86, "PLANNED PARTS: the five Adafruit #2168 pairs are not in your parts inventory yet.", 13.5, weight="bold", fill="#a01010")

# board header labels
for key, v in UNO["pins"].items():
    x, y = uno(key)
    used = v["label"] in ("5V", "D2", "D3", "D4", "D5", "D6") or key == "JANALOG.6"
    if key.startswith("JDIGITAL"):
        label_on_dark(x - 13, y + 4, v["label"], "end", used)
    else:
        label_on_dark(x + 13, y + 4, v["label"], "start", used)
ux = BOX + UH / 2
text(ux, BOY + UW + 30, "Arduino UNO R4 WiFi (ABX00087)", 15, "middle", "bold")
text(ux, BOY + UW + 48, "component side up; USB-C at top, to the Mac", 12, "middle", fill="#555")
usb = (BOX + UH - UNO["size_px"][1] * 0.30, BOY)
usbx = BOX + UH - 130.0      # USB-C centre: native (45, 130) px in the board image, rotated
over.append('<path d="M%.1f,%.1f L%.1f,150" stroke="#000" stroke-width="12" stroke-linecap="round"/><path d="M%.1f,%.1f L%.1f,150" stroke="#9a9a9a" stroke-width="8" stroke-linecap="round"/>' % (usbx, BOY - 4, usbx, usbx, BOY - 4, usbx))
over.append('<rect x="%.1f" y="104" width="170" height="46" rx="8" fill="#e9e9ec" stroke="#555" stroke-width="2"/>' % (usbx - 85))
text(usbx, 124, "Mac (outside)", 13, "middle", "bold")
text(usbx, 141, "USB-C: 5 V power + serial", 11, "middle", fill="#444")
text(BBX + BBW / 2, BBY + BBH + 22, "Full-size breadboard (830 points), long side vertical", 14, "middle", "bold")

# power feed
p5, pg = uno("5V"), uno("JANALOG.6")
L5, LG = BBY + BBH + 56, BBY + BBH + 42
r5, rg = bb("R+@%d" % FEED_ROWS[0]), bb("R-@%d" % FEED_ROWS[1])
wire([p5, (30, p5[1]), (30, L5), (1084, L5), (1084, r5[1]), r5], RED, wid_id="w-feed-5v")
wire([pg, (45, pg[1]), (45, LG), (1070, LG), (1070, rg[1]), rg], BLACK, wid_id="w-feed-gnd")
text(60, L5 + 22, "Feed: 5V (red) and GND (black) from the power header, under the board, up to the right-hand rails", 12.5, fill="#333")
conns.append(("UNO 5V (JANALOG pin 5)", "Right + rail, beside strip %d" % FEED_ROWS[0], "red jumper", "5 V (about 4.7 V on USB)", "Sensor supply", 1))
conns.append(("UNO GND (JANALOG pin 6)", "Right - rail, beside strip %d" % FEED_ROWS[1], "black jumper", "0 V", "Common ground", 1))

# signal jumpers
TURN = {"D6": 505.0, "D5": 530.0, "D4": None, "D3": 530.0, "D2": 505.0}
for name, pin, note, w, stage in STRINGS:
    src, dst = uno(pin), bb("%da" % w)
    pts = [src, dst] if TURN[pin] is None else [src, (TURN[pin], src[1]), (TURN[pin], dst[1]), dst]
    wire(pts, JCOL[pin][0], wid_id="w-%s" % pin)
    conns.append(("UNO %s (JDIGITAL)" % pin, "Hole %da" % w, "%s jumper" % JCOL[pin][1], "5 V logic, INPUT_PULLUP", "String %s signal (%s)" % (name, note), stage))

# enclosure (prototype 1 holds only the five pairs and their leads)
top = 96.0
bot = bb("%de" % 39)[1] + 84
slotA = (top + 4, 104 + 9 * 10 + 8)                              # emitter leads leave here
slotB = (bb("%de" % 13)[1] - 12, bb("%de" % 41)[1] - 6)          # receiver leads leave here
over.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="14" fill="none" stroke="#6d6352" stroke-width="5"/>' % (WALL, top, 1992 - WALL, bot - top))
for a, b_ in (slotA, slotB):
    over.append('<rect x="%.1f" y="%.1f" width="10" height="%.1f" fill="#fbfaf7"/>' % (WALL - 5, a, b_ - a))
    over.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#6d6352" stroke-width="2" stroke-dasharray="3 3"/>' % (WALL, a, WALL, b_))
text(WALL + 14, slotA[1] + 16, "Slot 1: 10 emitter leads", 12, weight="bold", fill="#6d6352", halo=True)
text(WALL + 14, slotB[1] + 16, "Slot 2: 15 receiver leads", 12, weight="bold", fill="#6d6352", halo=True)
text((RX0 + TX0 + TXW) / 2, bot - 12, "3D-printed enclosure, prototype 1: only the five #2168 pairs and their leads inside. Beam gap about 25 cm. Shape not designed; not to scale.", 12.5, "middle", "bold", "#6d6352", halo=True)

for name, pin, note, w, stage in STRINGS:
    y0 = rx_y(w)
    lens_rx = (RX0 + 52 + 176 - 40, y0 + 44)
    lens_tx = (TX0 + TXW - (52 + 176 - 40), y0 + 44)
    over.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#e0533d" stroke-width="3" stroke-dasharray="4 7" opacity="0.85"/>' % (lens_rx[0] + 22, lens_rx[1], lens_tx[0] - 22, lens_tx[1]))
    cx = (RX0 + RXW + TX0) / 2
    text(cx, lens_rx[1] - 12, "String %s  |  %s  |  %s" % (name, pin, note), 14, "middle", "bold", halo=True)
    over.append('<rect x="%.1f" y="%.1f" width="76" height="20" rx="10" fill="%s"/>' % (cx - 38, lens_rx[1] + 6, STAGE_COL[stage]))
    text(cx, lens_rx[1] + 21, "STAGE %d" % stage, 12, "middle", "bold", "#fff")
    text(RX0 + 52 + 70, y0 + 49, "RX " + name, 12, "middle", "bold", "#fff")
    text(TX0 + TXW - 52 - 60, y0 + 49, "TX " + name, 12, "middle", "bold", "#fff")
    # receiver leads
    for lead, row, color in (("white", w, WHITE), ("red", w + 1, RED), ("black", w + 2, BLACK)):
        ex = (RX0 + RX["pins"][lead]["xy"][0], y0 + RX["pins"][lead]["xy"][1])
        dst = bb("%de" % row) if lead == "white" else bb(("R+@%d" if lead == "red" else "R-@%d") % row)
        wire([ex, (ex[0] - 18, ex[1]), (ex[0] - 18, dst[1]), dst], color, 4.2, "w-rx%s-%s" % (name, lead))
        JOINTS.append((WALL - 16, dst[1]))
        conns.append(("#2168 receiver %s, %s lead" % (name, lead),
                      ("Hole %de" % row) if lead == "white" else ("Right %s rail, beside strip %d" % ("+" if lead == "red" else "-", row)),
                      "sensor lead + F-M extension", {"white": "open-collector out", "red": "5 V", "black": "0 V"}[lead],
                      {"white": "Signal to %s through strip %d" % (pin, w), "red": "Receiver supply", "black": "Receiver ground"}[lead], stage))

# emitter leads: outermost route (string A, black) goes to the top rail hole
order = []
for name, pin, note, w, stage in STRINGS:
    order += [(name, "black", w, stage), (name, "red", w, stage)]
for k, (name, lead, w, stage) in enumerate(order):
    y0 = rx_y(w)
    lx, ly = TX["pins"][lead]["xy"]
    ex = (TX0 + TXW - lx, y0 + ly)
    row = EMIT_RAIL_ROWS[k]
    dst = bb(("R-@%d" if lead == "black" else "R+@%d") % row)
    riser, lane, desc = 1975 - k * 9, 104 + k * 10, 1000 + k * 7
    wire([ex, (riser, ex[1]), (riser, lane), (desc, lane), (desc, dst[1]), dst], RED if lead == "red" else BLACK, 3.8, "w-tx%s-%s" % (name, lead))
    JOINTS.append((WALL - 16, lane))
    conns.append(("#2168 emitter %s, %s lead" % (name, lead), "Right %s rail, beside strip %d" % ("+" if lead == "red" else "-", row),
                  "sensor lead + F-M extension", "5 V" if lead == "red" else "0 V", "Emitter supply" if lead == "red" else "Emitter ground", stage))

# Dupont joints: sensor lead's male header pin pushed into the female end of a female-to-male jumper
for x, y in JOINTS:
    over.append('<rect x="%.1f" y="%.1f" width="16" height="8" rx="2" fill="#3a3a3a" stroke="#000" stroke-width="1.2"/>' % (x - 8, y - 4))
text(WALL - 26, slotA[0] - 0, "joints", 11, "end", fill="#555", halo=True)
# legend
lx, ly = 1135, bot + 44
over.append('<rect x="%.1f" y="%.1f" width="840" height="%.1f" rx="10" fill="#ffffff" fill-opacity="0.92" stroke="#cfc9ba"/>' % (lx - 18, ly - 28, BBY + BBH - (ly - 28)))
text(lx, ly, "Prototype 1 scope", 15, weight="bold")
text(lx, ly + 22, "Board and breadboard stay outside on the 52Pi tray, powered and read over USB-C from the Mac. The enclosure", 12.5)
text(lx, ly + 40, "holds only the five pairs and their leads. 25 leads leave it; each header-pin end gets a female-to-male jumper", 12.5)
text(lx, ly + 58, "(dark joint marks) to its breadboard hole. Measure the run first: each #2168 lead is only 250 mm.", 12.5)
ly += 86
text(lx, ly, "Build order: prove the smallest behaviour first", 15, weight="bold")
yy = ly + 26
for st, s in ((1, "Feed, D2 jumper, receiver A and emitter A. Read D2 idle vs blocked in Serial Monitor."),
              (2, "Add string B on D3. Block A only, B only, then both: only that channel changes."),
              (3, "Add C, D, E on D4 to D6 after 20 swipes, a held hand, a fast repeat and 1 min idle.")):
    over.append('<rect x="%.1f" y="%.1f" width="76" height="20" rx="10" fill="%s"/>' % (lx, yy - 15, STAGE_COL[st]))
    text(lx + 38, yy, "STAGE %d" % st, 12, "middle", "bold", "#fff")
    text(lx + 88, yy, s, 13)
    yy += 26
yy += 8
text(lx, yy, "Checks", 15, weight="bold"); yy += 22
for s in ("#2168 runs on 3.3-5.5 V. USB gives the R4's 5 V rail about 4.7 V. Five emitters draw about 100 mA.",
          "Receiver output is open collector: pinMode(pin, INPUT_PULLUP). No external resistors.",
          "Adafruit's example reads LOW when the beam is broken; record idle and blocked levels first.",
          "Inputs only, far below the 8 mA per-pin limit. D0/D1, I2C and CAN functions are unused.",
          "Rails drawn as groups of 5 holes. If your rails break midway, bridge them (rows 2 to 41 used).",
          "Wire with USB unplugged; check the + and - rails are not shorted before plugging in."):
    text(lx, yy, "- " + s, 12.5); yy += 20
yy += 8
x = lx
for lab, col in (("5V", RED), ("GND", BLACK), ("signal", WHITE), ("D2", JCOL["D2"][0]), ("D3", JCOL["D3"][0]),
                 ("D4", JCOL["D4"][0]), ("D5", JCOL["D5"][0]), ("D6", JCOL["D6"][0])):
    over.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-opacity="0.6" stroke-width="7.4" stroke-linecap="round"/>' % (x, yy - 5, x + 26, yy - 5))
    over.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % (x, yy - 5, x + 26, yy - 5, col))
    text(x + 33, yy, lab, 12.5)
    x += 33 + 8.5 * len(lab) + 22
yy += 24
text(lx, yy, "Dots = header-pin ends in a hole or on a board pin. Tray placement of board and breadboard is assumed.", 12, fill="#555"); yy += 18
text(lx, yy, "Status: Not run. Drawn from vendor sources; nothing compiled, simulated or bench-tested.", 12.5, weight="bold", fill="#a01010")

text(30, H - 16, "Board image: Arduino docs-content, content/hardware/uno/boards/uno-r4-wifi/image.svg (CC BY-SA 4.0). This diagram is shared under CC BY-SA 4.0.", 11.5, fill="#666")

# ---------------- write outputs ----------------
def svg_doc(with_base, embed):
    out = ['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="%d" height="%d" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif">' % (W, H, W, H)]
    if with_base:
        out.append('<g id="base-components"><rect width="100%" height="100%" fill="#fbfaf7"/>')
        for b in base:
            if embed:
                href = "data:image/png;base64," + base64.b64encode(open(os.path.join(ASSETS, b["name"] + ".png"), "rb").read()).decode()
            else:
                href = os.path.relpath(os.path.join(ASSETS, b["name"] + ".png"), OUT)
            t = ' transform="%s"' % b["t"] if b["t"] else ""
            out.append('<image href="%s" x="%.1f" y="%.1f" width="%d" height="%d"%s/>' % (href, b["x"], b["y"], b["w"], b["h"], t))
        out.append("</g>")
    out.append('<g id="overlay-wires-labels">')
    out += over
    out.append("</g></svg>")
    return "\n".join(out)

def render(svgtext, png):
    tmp = "/tmp/compose_render.svg"
    open(tmp, "w").write(svgtext)
    subprocess.run(["google-chrome", "--headless", "--disable-gpu", "--hide-scrollbars",
                    "--window-size=%d,%d" % (W, H), "--default-background-color=00000000",
                    "--screenshot=" + png, "file://" + tmp], stderr=subprocess.DEVNULL, check=True)

stem = os.path.join(OUT, "harp-uno-r4-wiring")
open(stem + ".source.svg", "w").write(svg_doc(True, False))
render(svg_doc(True, True), stem + ".png")
render(svg_doc(False, False), stem + ".overlay.png")
conns.sort(key=lambda c: c[5])
with open(stem + ".connections.tsv", "w") as f:
    f.write("from\tto\twire\tvoltage\tpurpose\tstage\n")
    for c in conns:
        f.write("\t".join(map(str, c)) + "\n")
print(len(conns), "connections")
