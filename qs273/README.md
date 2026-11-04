# QS273 SPM hub — mobile / portrait edition

The same QS273 50H outer-rotor schematic as v0.4, rebuilt so it works on a
phone held upright. **One hamburger button, one slide-in drawer, nothing else
on screen.** Still not FEA, still not a thermal model, still a cartoon of the
magnetic layout.

Open `index.html` in a browser, or serve it:

    python3 serve.py            # http://localhost:8080

three.js and OrbitControls come from jsDelivr (`three@0.160.0`), so the first
load needs a network connection.

## What changed in 0.6

- **`shell wall` is ticked by default.** `shellOpen` now initialises to
  `false`, so the first `buildRotorEnvelope()` draws the back iron as the full
  Ø265–273 steel cylinder rather than the two 6.5 mm end skirts. The 30° viewing
  aperture is unchanged and still sits at 30° in the plane — clear of the 64°
  section wedge — so 266° of wall is drawn and the stator shows through the gap.
- **Unticking it is unchanged** and drops you back to the skirt view, which is
  what loaded before 0.6.
- The `#notes` shell-wall bullet and the Ø265–273 row in the radial-order list
  were rewritten to match, so the on-page text does not contradict the default.

## What changed for small screens

- **Hamburger.** Fixed top-right, 48 x 48 CSS px, animated to an X while open.
  It is the only persistent chrome. The drawer is closed on first load, on
  desktop as well as on phones.
- **One drawer, not three panels.** The control panel, the legend and the notes
  all live inside `#left`, which now slides in from the left edge
  (`transform: translateX(-102%)` -> `none`, 240 ms). Width is
  `min(92vw, 366px)`, so a strip of the scene stays visible while it is open.
- **Scrim.** A tap anywhere outside the drawer closes it. So does the `close`
  button and the `Escape` key.
- **Notes moved inside.** The `#notes` panel used to float over the bottom-right
  corner; it is now static, scrolling with the rest of the drawer.
- **Status chip.** With the drawer shut the readouts would be invisible, so a
  small pill at the bottom centre shows live `rpm` and `A`. It fades out while
  the drawer is open.
- **Portrait framing.** `frameSubject()` fits the subject to whichever frustum
  angle is *tighter* — vertical on a wide screen, horizontal on a tall one — and
  dollies the camera along the current view direction to suit. On a 390 x 844
  phone that is roughly 1960 mm back from the target, versus 950 mm on a desktop.
  Resizing only re-dollies when the aspect changes by more than 0.04, so a
  mobile URL bar sliding away does not disturb the camera, and a rotation the
  user made is never reset.
- **Touch input.** One finger orbits, two fingers pinch-zoom and pan
  (`controls.touches`), `touch-action: none` on the canvas so the page cannot
  scroll under a drag.
- **Safe areas.** `env(safe-area-inset-*)` on the burger, the drawer padding and
  the chip, so nothing hides behind a notch or a gesture bar.
- **`100dvh`** for the drawer height, with a `100vh` fallback, so it does not
  shrink behind mobile browser chrome.
- **Bigger targets.** Checkboxes 17 px, sliders 32 px tall with 20 px thumbs,
  toggle rows padded for fingers — applied only under `(hover: none)` or
  `max-width: 760px`, so the desktop layout keeps its density.
- **Pixel ratio** is capped at 1.6 on coarse pointers (2 elsewhere) to keep
  frame rates sane on phones.

## What did not change

The geometry, the materials, the leakage shader, the saturation curves, the
PWM numbers and the real rotation rate are all identical to v0.4. This is a
layout, input and default-tick change, not a model change.

- **Rotation is the real rate**: ω = rpm × 2π/60 rad/s, slider 0–1300 rpm,
  step 1, default 12 rpm (5 s per turn).
- **Leakage envelope** at real scale: radius 145 mm × (1 + 1.25·I/600),
  half-length 46 mm × (1 + 1.35·I/600). Falloff and density illustrative.
- **Copper colour** ramps on tanh(I/170) — a saturation cue, **not** a
  temperature.
- **Switching**: 20 kHz PWM, 16 pole pairs, 72 V / 100 µH defaults.

## Caveats worth knowing before you trust a number

- **The spec is overstressed.** 485 N·m across a Ø253 × 50 mm gap is ~97 kPa of
  air-gap shear stress. Production hub motors run 30–50 kPa: 2–3× over as
  specified. More stack or a bigger rotor, not a bigger inverter.
- **Strobing above ~180 rpm.** At 1300 rpm the rotor turns ~130° per 60 Hz
  frame, so it aliases and can look like it runs backwards. That is the
  renderer, not the rate. Untick `rotor spin` for a still.
- **20 kHz is PWM switching, not electrical frequency.** 3.2 Hz fundamental at
  12 rpm; 347 Hz at 1300 rpm.
- **Bus voltage and phase inductance are guesses** (72 V / 100 µH). Real values
  change the ripple numbers only.
- **With the drum closed you are looking through a 30° slot.** That is what the
  aperture is for, but it does mean the first view is a lot of steel — untick
  `shell wall` or tick `shell x-ray` if you want the coils in the clear.

## Toggles (11)

| toggle | default | meaning |
|---|---|---|
| section view | on | 64° wedge cut out of the rotor |
| shell wall | **on** (0.6) | close the drum; keeps the 30° aperture |
| shroud rim | on | the cast lip around the coil bore |
| shroud face plates | off | the big flat Ø68–217.4 discs |
| rotor end plates | on | ghost discs at z = ±38 |
| shell x-ray | off | translucency on the shell |
| rotor spin | on | real-rate rotation |
| rim + spokes | on | the 19" wheel outboard |
| field lines | on | main gap-crossing flux |
| leakage | on | leakage envelope |
| shell | on | rotor shell group |

## Knobs in the source

| constant | value | effect |
|---|---|---|
| `SUBJECT_R` | 322 mm | radius used to fit the view to the window |
| `shellOpen` | `false` | `false` = closed drum, `true` = end skirts |
| `HOLE_W` / `HOLE_A` | 30° / 15° | aperture width / start in the closed wall |
| `SHELL_BAND` | 6.5 mm | skirt height (only when wall is open) |
| `SEC_W` / `SEC_A` | 64° / 22° | section wedge width / start |
| `N_POLES` / `N_SLOTS` | 32 / 36 | pole pairs = 16, teeth = 36 |
| `F_SW` | 20 kHz | PWM frequency |
| `R_RIM` | 241.5 mm | rim bead seat radius |

## Files

    index.html    the whole thing — markup, CSS, one ES module
    serve.py      static server, stdlib only
    README.md     this
    CHANGELOG.md  what changed between versions

Version 0.6 — see CHANGELOG.md.
