# Physical wiring diagram workflow

1. Confirm actual board revision, module and labeled leads, supply, build stage, and breadboard or perfboard layout. If unknowns could change endpoints, label the concept or diagram only verified subsystems. Verify electrical endpoints, pin order, voltage and rail continuity independently of artwork.
2. Make a pin-to-pin table with endpoint names, wire color, voltage, purpose and stage. Check the table against the sketch. Distinguish connected breadboard strips from isolated perfboard pads and show required underside connections.
3. Inspect the inventory for a reusable component-side PNG/JPEG/WebP of the exact part and revision. Verify orientation and physical endpoints against the real part or pinout. Prefer a user photo or a properly licensed manufacturer image; link to works with unclear rights. Reject mirrored labels, hidden pins and perspective-distorted photos. Draw unknown artwork as an explicitly labeled approximation, not a pinout authority.
4. Keep reusable artwork unwired in `assets/components/`, with a same-name JSON pin map. Record model, revision, source/license, orientation, image dimensions and pixel pin centers measured from top-left. Reuse unchanged assets. Compose the wiring/label overlay separately and connect all lines to named endpoints.
5. Export PNG and the matching table; include sources, open items and what was visually or electrically verified. Save reusable assets when the user wants that and the workspace permits it. If not, return the image/map and explain how to add them. Do not call a rendered preview a bench test.

See [the optical harp wiring plan](../builds/five-string-harp/wiring/README.md) for an example.
