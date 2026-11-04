# Changelog

## 0.6 — shell wall on by default
- **`shell wall` now starts ticked.** `shellOpen` initialises to `false`, so the
  first `buildRotorEnvelope()` closes the drum: the back iron is drawn as the
  full Ø265–273 steel cylinder instead of the two 6.5 mm end skirts.
- The 30° viewing aperture (`HOLE_A` 15°, `HOLE_W` 30°) and the 64° section
  wedge are unchanged, so 266° of wall is drawn and the stator still shows
  through. Unticking the box falls back to the old skirt view.
- `#notes` shell-wall bullet rewritten — it used to say the skirts were the
  default — and the Ø265–273 row in the radial-order list now reads
  "closed drum · 30° aperture".
- Updated: the `shellOpen` declaration comment and the `buildShellWall()`
  header comment, both of which described the skirt view as the default.
- **Model untouched.** Geometry constants, `LEAK_VERT`, `buildLeak()`, the PWM
  numbers and the real rotation rate are byte-identical to 0.5.

## 0.5 — mobile / portrait rebuild
- **Hamburger.** New `#burger` button, fixed top-right, 48 px, animates to an X.
  `#scrim` behind it closes the drawer on tap; so do the `close` button and
  `Escape`. Closed on first load at every width.
- **One drawer.** `#ui`, `#legend` and `#notes` now all live inside `#left`,
  which slides in from the left (`translateX(-102%)` -> `none`, 240 ms) at
  `min(92vw, 366px)` wide with its own scroll and `overscroll-behavior: contain`.
- **`#notes` moved inside the drawer.** It was a fixed bottom-right panel; it is
  now static, so it can no longer cover the scene on a small screen.
- **Removed** the `@media (max-width: 760px)` rule that simply hid `#legend`
  and `#notes`; both are now reachable in the drawer at every width.
- **Status chip** `#chip`: live rpm + A at the bottom centre, visible only while
  the drawer is shut.
- **`frameSubject()`**: fits the subject to `min(vFov, hFov)` and dollies along
  the current view direction. Re-fits only when the aspect moves by more than
  0.04, plus on `orientationchange` after a 220 ms settle.
- **Touch**: `controls.touches` set explicitly (ONE = rotate, TWO = dolly/pan),
  `touch-action: none` on the canvas, `-webkit-overflow-scrolling: touch` and
  `overscroll-behavior: contain` on the drawer.
- **Safe areas** via `env(safe-area-inset-*)`; drawer height `100dvh` with a
  `100vh` fallback.
- **Larger touch targets** under `(hover: none)` / `max-width: 760px`:
  17 px checkboxes, 32 px slider track, 20 px thumbs, padded toggle rows.
- **Pixel ratio** capped at 1.6 on coarse pointers, 2 elsewhere.
- **Model untouched.** `LEAK_VERT`, `buildLeak()` and the geometry are
  byte-identical to 0.4. Only `update()` gained one line, to feed `#chipA`.

## 0.4 — real rotation rate
- **Bug:** the rotor was animated at a hard-coded 0.55 rad/s (≈ 5.25 rpm)
  regardless of the speed slider. The HUD number and the picture were unrelated.
- **Fix:** `rotor.rotation.z += dt * (rpmNow * Math.PI * 2 / 60)`; `rpmNow` is
  set from the slider in `pwmUpdate`.
- Speed slider: 0–1300 rpm, step 1, default **12 rpm** (was 0–1000 step 10,
  default 600 — 12 was not even reachable).
- Derived readouts follow: 12 rpm -> 3.2 Hz electrical, 6250 switching periods
  per electrical cycle; 1300 rpm -> 347 Hz, 58.
- Note added about frame aliasing above ~180 rpm (1300 rpm = ~130 deg/frame).
- Leakage display unchanged.

## 0.3 — layout fix: toggles were covered
- The legend panel was `position: fixed` to the bottom-left of the same corner
  as the UI panel, so on a short window it sat directly on top of the toggle
  row, and no amount of scrolling moved it.
- `#ui` and `#legend` are now stacked inside one scrolling `#left` column, so
  the legend follows the panel in normal flow and cannot overlap it.
- CSS rewritten; the JS module is byte-identical to 0.2. Defaults unchanged.

## 0.2 — 30 deg aperture in the closed shell wall
- Ticking `shell wall` no longer gives a seamless 360 deg drum; the wall is now
  built from angular arcs with a 30 deg aperture centred at 30 deg in the plane,
  clear of the 64 deg section wedge so the two openings do not merge.
- Closed wall = 266 deg of the turn (360 - 64 - 30).
- Aperture has no frame or jamb: the wall is a zero-thickness surface in the
  render, so the edge is a raw edge.

## 0.1 — initial schematic
- Outer-rotor SPM layout at real millimetres, 32 poles, 36 slots.
- Section view, shell skirts, rim-only shroud, rotor end plates.
- Main flux loops, leakage envelope with a custom shader falloff.
- Saturation / leakage / copper-loss readouts, 20 kHz PWM switching numbers.
