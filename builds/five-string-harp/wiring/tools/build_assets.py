#!/usr/bin/env python3
"""Build reusable, unwired top-down component images (PNG) and same-name JSON pin maps.
Usage: build_assets.py <uno image.svg from arduino/docs-content> <assets/components dir> <docs-content commit>
All images are 8 px/mm. Pin centres are in image pixels, origin top-left, in the image's native orientation."""
import json, os, re, subprocess, sys

SRC_SVG, OUT, COMMIT = sys.argv[1], sys.argv[2], sys.argv[3]
PXMM = 8.0
P = 2.54 * PXMM
os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/asset_build"
os.makedirs(TMP, exist_ok=True)

def render(svg_text, name, w, h):
    path = os.path.join(TMP, name + ".svg")
    open(path, "w").write(svg_text)
    out = os.path.join(OUT, name + ".png")
    subprocess.run(["google-chrome", "--headless", "--disable-gpu", "--hide-scrollbars",
                    "--window-size=%d,%d" % (w, h), "--default-background-color=00000000",
                    "--screenshot=" + out, "file://" + path], stderr=subprocess.DEVNULL, check=True)
    return out

def save_json(name, data):
    with open(os.path.join(OUT, name + ".json"), "w") as f:
        json.dump(data, f, indent=1)

# ------------------------------------------------------------------ Arduino UNO R4 WiFi
svg = open(SRC_SVG).read()
vb_w, vb_h = 188.51, 144.14
UNIT_PER_MM = 6.59 / 2.54          # header cell pitch in the SVG is 6.59 units = 2.54 mm
k = PXMM / UNIT_PER_MM
W, H = round(vb_w * k), round(vb_h * k)
svg = svg.replace('viewBox="0 0 188.51 144.14">', 'viewBox="0 0 188.51 144.14" width="%d" height="%d" preserveAspectRatio="none">' % (W, H), 1)
render(svg, "uno-r4-wifi-abx00087-top", W, H)
kx, ky = W / vb_w, H / vb_h
# digital header cells (top edge) parsed from the SVG: 10-pin then 8-pin
top_starts = [53.76, 60.34, 66.93, 73.52, 80.11, 86.64, 93.23, 99.82, 106.41, 113.0,
              123.61, 130.2, 136.79, 143.38, 149.91, 156.5, 163.08, 169.68]
for x in top_starts:
    assert ("M%g 5.85" % x) in svg or (x == 143.38 and "M149.97 12.44V5.85h-6.59" in svg), x
top_names = ["SCL", "SDA", "AREF", "GND", "D13", "D12", "D11", "D10", "D9", "D8",
             "D7", "D6", "D5", "D4", "D3", "D2", "D1", "D0"]
# power/analog header pads (bottom edge): 3.3-unit squares "M<x> 132.67h-3.3v3.3h3.3z"
bot = sorted(set(float(x) for x in re.findall(r"M([\d.]+) 132\.67h-3\.(?:3|29)v3\.3h3\.(?:3|29)z", svg)))
assert len(bot) == 14, bot
bot_names = ["BOOT", "IOREF", "RESET", "3V3", "5V", "GND", "GND", "VIN", "A0", "A1", "A2", "A3", "A4", "A5"]
pins = {}
for i, (n, x) in enumerate(zip(top_names, top_starts)):
    pins["JDIGITAL.%d" % (i + 1)] = {"label": n, "xy": [round((x + 3.295) * kx, 1), round((5.85 + 3.295) * ky, 1)]}
for i, (n, x) in enumerate(zip(bot_names, bot)):
    pins["JANALOG.%d" % (i + 1)] = {"label": n, "xy": [round((x - 1.65) * kx, 1), round((132.67 + 1.65) * ky, 1)]}
save_json("uno-r4-wifi-abx00087-top", {
    "part": "Arduino UNO R4 WiFi", "sku": "ABX00087",
    "image": "uno-r4-wifi-abx00087-top.png", "size_px": [W, H], "scale_px_per_mm": PXMM,
    "orientation": "Component side up. USB-C and DC jack on the left edge, JDIGITAL header along the top edge, JANALOG (power + analog) header along the bottom edge.",
    "source": {"kind": "manufacturer image", "file": "content/hardware/uno/boards/uno-r4-wifi/image.svg",
               "repo": "https://github.com/arduino/docs-content", "commit": COMMIT,
               "rendered": "headless Chrome, scaled so the 6.59-unit header pitch = 2.54 mm = %.2f px" % P},
    "license": "CC BY-SA 4.0 (Arduino docs-content LICENSE.md). Attribute Arduino; share derivatives under the same licence.",
    "pin_order_source": "content/hardware/uno/boards/uno-r4-wifi/datasheet/en-datasheet.md, sections 12.1 Analog and 12.2 Digital",
    "pins": pins,
    "unwired": True,
})

# ------------------------------------------------------------------ 830-point breadboard (drawn)
COL = {"L-": 22.0, "L+": 22.0 + P}
COL.update({c: 22.0 + P + 2.5 * P + i * P for i, c in enumerate("abcde")})
COL.update({c: COL["e"] + 3 * P + i * P for i, c in enumerate("fghij")})
COL["R+"] = COL["j"] + 2.5 * P
COL["R-"] = COL["R+"] + P
BW = round(COL["R-"] + 22)
ROW1 = 40.0
BH = round(ROW1 + 62 * P + 40)
def rail_row(r):
    return 2 <= r <= 60 and r % 6 != 1      # 10 groups of 5 = 50 holes per rail
s = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif">' % (BW, BH, BW, BH)]
s.append('<rect x="1" y="1" width="%d" height="%d" rx="10" fill="#f4f2ec" stroke="#bdb8aa" stroke-width="2"/>' % (BW - 2, BH - 2))
s.append('<rect x="%.1f" y="8" width="%.1f" height="%d" rx="3" fill="#e2ded3"/>' % (COL["e"] + 0.9 * P, 1.2 * P, BH - 16))
for key, col, off in (("L-", "#2f6fd6", -11), ("L+", "#d62828", 11), ("R+", "#d62828", -11), ("R-", "#2f6fd6", 11)):
    s.append('<line x1="%.1f" y1="14" x2="%.1f" y2="%d" stroke="%s" stroke-width="2.5"/>' % (COL[key] + off, COL[key] + off, BH - 14, col))
    s.append('<text x="%.1f" y="22" font-size="15" font-weight="bold" text-anchor="middle" fill="%s">%s</text>' % (COL[key], col, key[1]))
    s.append('<text x="%.1f" y="%d" font-size="15" font-weight="bold" text-anchor="middle" fill="%s">%s</text>' % (COL[key], BH - 10, col, key[1]))
for c in "abcdefghij":
    s.append('<text x="%.1f" y="24" font-size="11" text-anchor="middle" fill="#888">%s</text>' % (COL[c], c))
    s.append('<text x="%.1f" y="%d" font-size="11" text-anchor="middle" fill="#888">%s</text>' % (COL[c], BH - 12, c))
holes = {}
for r in range(1, 64):
    y = ROW1 + (r - 1) * P
    if r == 1 or r % 5 == 0:
        s.append('<text x="%.1f" y="%.1f" font-size="10" text-anchor="end" fill="#888">%d</text>' % (COL["a"] - 13, y + 3.5, r))
        s.append('<text x="%.1f" y="%.1f" font-size="10" text-anchor="start" fill="#888">%d</text>' % (COL["j"] + 13, y + 3.5, r))
    for c in "abcdefghij":
        holes["%d%s" % (r, c)] = [round(COL[c], 2), round(y, 2)]
        s.append('<rect x="%.1f" y="%.1f" width="7" height="7" rx="1" fill="#3d3d3d"/>' % (COL[c] - 3.5, y - 3.5))
    if rail_row(r):
        for c in ("L-", "L+", "R+", "R-"):
            holes["%s@%d" % (c, r)] = [round(COL[c], 2), round(y, 2)]
            s.append('<rect x="%.1f" y="%.1f" width="7" height="7" rx="1" fill="#3d3d3d"/>' % (COL[c] - 3.5, y - 3.5))
s.append("</svg>")
render("\n".join(s), "breadboard-830-vertical-top", BW, BH)
save_json("breadboard-830-vertical-top", {
    "part": "Full-size solderless breadboard, 830 tie points (generic drawing standing in for the 52Pi kit breadboard)",
    "image": "breadboard-830-vertical-top.png", "size_px": [BW, BH], "scale_px_per_mm": PXMM,
    "orientation": "Long axis vertical. Strip 1 at the top. Columns left to right: L- L+ | a b c d e | channel | f g h i j | R+ R-.",
    "source": {"kind": "drawn by Claude", "why": "No top-down image of the 52Pi KZ-0054 breadboard in the project files, and 52Pi's kit page gives no layout or reuse terms."},
    "license": "Original drawing for this project; no third-party content.",
    "connectivity": "Holes a-e of one numbered strip are connected; f-j likewise. Each rail column is one net here. Real boards may split rails midway; check yours.",
    "rail_model": "Rails drawn as 10 groups of 5 holes (beside strips 2-6, 8-12, ... 56-60). Rail key 'R+@14' = right + rail hole beside strip 14. Rail alignment differs between brands.",
    "pins": holes,
    "unwired": True,
})

# ------------------------------------------------------------------ Adafruit #2168 receiver and emitter (drawn)
def sensor(name, leads, lens_fill, title):
    bw, bh = 22 * PXMM, 10 * PXMM           # approximate body, not a verified dimension
    stub = 6 * PXMM
    w, h = round(bw + stub + 8), round(bh + 8)
    x0, y0 = stub + 4, 4
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (w, h, w, h)]
    pins = {}
    n = len(leads)
    for i, (lname, col) in enumerate(leads):
        y = y0 + bh / 2 + (i - (n - 1) / 2) * 2.0 * PXMM
        s.append('<line x1="4" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%.1f" stroke-linecap="round"/>' % (y, x0 + 4, y, 1.6 * PXMM + 2))
        s.append('<line x1="4" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>' % (y, x0 + 4, y, col, 1.6 * PXMM))
        pins[lname] = {"xy": [4.0, round(y, 1)], "note": "cable exit stub; the 250 mm lead continues from here and ends in a header pin"}
    s.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="10" fill="#1e1e1e" stroke="#000" stroke-width="2"/>' % (x0, y0, bw, bh))
    s.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="6" fill="#2c2c2c"/>' % (x0 + 8, y0 + 8, bw - 60, bh - 16))
    s.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="#777" stroke-width="2"/>' % (x0 + bw - 5 * PXMM, y0 + bh / 2, 2.5 * PXMM, lens_fill))
    s.append("</svg>")
    render("\n".join(s), name, w, h)
    save_json(name, {
        "part": title, "image": name + ".png", "size_px": [w, h], "scale_px_per_mm": PXMM,
        "orientation": "Top view. 5 mm IR lens faces +x (right); cable leaves the body toward -x (left).",
        "source": {"kind": "drawn by Claude", "why": "No top-down image in the project files; Adafruit's product photos are angled and their reuse terms were not confirmed."},
        "license": "Original drawing for this project; no third-party content.",
        "verified": "Lead colours and count from Adafruit product 2168 page and the IR Breakbeam Sensors guide. Body size and lead order at the body are illustrative, not measured.",
        "pins": pins, "unwired": True,
    })

sensor("adafruit-2168-ir-receiver-top", [("white", "#f2f2f2"), ("red", "#d62828"), ("black", "#222")], "#3a3a3a",
       "Adafruit #2168 IR break-beam receiver (5 mm), 3 leads")
sensor("adafruit-2168-ir-emitter-top", [("red", "#d62828"), ("black", "#222")], "#5a2a2a",
       "Adafruit #2168 IR break-beam emitter (5 mm), 2 leads")
print("assets written to", OUT)
