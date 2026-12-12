# Blocking and effects examples

## Choosing a spatial proof

These options scale with the risk of a shot. The drawing or plate may
already answer the question. Use locally available tools.

1. **Tier 1 (Zero-3D Pre-Vis):** Generate cheap B&W pencil/ink storyboard
   sheets (`Seedream 5.5`, 1 sheet per call) for shot count/hand causality,
   plus an **overhead flat schematic blocking map** (`Seedream 5.0 Pro`, exact
   `X%/Y%` coordinates on white, zero shading/labels) or a rough 2-figure
   blocking sketch attached **last** in inputs (`@diagram_coach`).
2. **Tier 2 (Plate Blocking):** On busy location plates, paint a flat **green
   clay-render placeholder** (`Seedream 5.5`) at exact perspective, scale, and
   contact shadow to lock hero vehicles/objects; use red **editorial exclusion
   marks** to strip unwanted foreground clutter cleanly.
3. **Tier 3 (Browser 3D Previz):** Use **3D Jutsu** for multi-room camera paths
   without local Blender.
4. **Tier 4 (Blender Previz via `@higgsfield /use-blender`):** Build `15–30s`
   blocking videos (`@Video`) using **Color-Coded Role & Facing Legends**
   (`GREEN vertical face = front`, `RED vertical face = back`, role colors per
   group) and explicitly warn: `"IGNORE flat placeholder colors — never
   translate a marker color into wardrobe."`

## Creatures and heavy props

A plain flash photo can make unusual anatomy and surface detail easier
to assess. One possible build uses the following sources.

1. **Grey Clay Sculpt:** Matte dark-grey clay (`3:4` pose + `16:9` 3-view on
   pure black, feet aligned) in `Seedream 5.5` / `Recraft 4.1` to lock
   silhouette/anatomy.
2. **Biological Face Source:** Real wildlife/anatomy photo (`Soul 2`, `16:9`).
3. **1:1 Edge-to-Edge Macro Material Swatches:** Hard direct flash `1:1` photos
   for each surface (bone, tendon, scales, eyes, patina — `Soul 2`).
4. **"Makeup Test" Boring Flash Photo (`Seedream 5.5`):** Map `@Image 1`
   (clay) + face + swatches into an unstylized frontal-flash photo against a
   dark-grey paper backdrop with hard shadow (`No gloss, CG, or game look`).

For movement, combine observable mechanics such as a stabilized head,
heavy torso, trailing tail and displaced soil.

## Live plates and impossible shots

- **360° Actor Head + 2-Step Mannequin Face Swap:** Capture a slow `360°`
  head-turn clip (`@char_head_360`) in even light; blur the stand-in's head on
  the plate, or run a Pass-1 **featureless matte-grey mannequin head** before
  Pass-2 face + VFX integration.
- **Pixel-Preservation & Optical Match:** State `"Every pixel outside the
  creature and its shadow comes from the source footage unchanged"`, match
  defocus blur radius, and clamp deepest blacks to surrounding background
  elements.
- **Impossible Shots:**
  - *Droste Endless Loop:* Pass `@Image 1` as both first and last frame, verify
    loop coordinates in Blender, and add `"Keep motion alive throughout — do
    not freeze toward the end."`
  - *Impossible Mirror:* Build an open doorway into a mirrored twin room with a
    brief previz light pulse marking plane crossing.
  - *Hidden Occlusion Cuts:* Route single-take scale jumps through opaque dark
    occlusions + `"The Wall Rule"` (keep transparent housings opaque until the
    subject approaches).
- **Deterministic Tracking & Post-VFX (`Blender` / `AE` / Python):** Anchor
  overlays/X-ray/HUD passes with `SAM 2` (masks, `+10 px` matte expansion) +
  `MediaPipe` (joints + exit velocity extrapolation) + temporal `Video Depth
  Anything` (avoids ~4x per-frame flicker), working in camera-origin space
  (`35mm`). Always disable silent AE color management and verify untouched
  pass-through frames with **`qa_media.py pixel-diff`**!
