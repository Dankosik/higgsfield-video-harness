# Layer and overlay examples

## Timing and sources

A shared accent color keeps 2D and 3D elements aligned. Rounding each
absolute beat to the nearest frame avoids cumulative drift. Repeating
whole beats can extend a music bed after a longer edit.

For graphics over a filmed presenter, the video can define identity,
wardrobe, room and camera. An audio reference can define timbre, and
an HTML sheet can supply fonts, colors and spacing. Isolating these
roles avoids importing the reference layout or the wrong performance.

## Post-production options

- **3D & Render-Pass FX:** For Blender Cycles launch films, render **depth**,
  **part-ID**, and **temperature** passes alongside beauty frames so late HUD,
  tracking-marker, or thermal notes run purely in compositing without 3D
  re-animation. Put title words as real 3D scene geometry (or anamorphic Z-cut
  slices) so they inherit real light and DOF.
- **Vector Redraw & ASCII Caching:** Never puppet-warp flat raster illustrations
  — redraw moving elements as native vector Shape Layers (`12 fps Posterize
  Time`), testing 1 character's contacts (hand/mouth/feet) before scaling. For
  ASCII effects, cache dual transparent PNG sequences (`main` + `bg`) in fixed
  grid cells with static-region flicker suppression.
- **Tracked Micro-Branding & Lens-Portal Transitions:** When a hero AI take has
  great motion but misses tiny engraved logos (e.g., eyewear temple mark), fix
  it via **tracked post compositing** rather than burning video re-rolls.
- **Fast Multi-Format & Localization:** Keep organized editable project bins
  (`SOURCE / AUDIO / HIGGSFIELD_ASSETS / CAPTIONS / CUTAWAYS / MASTER`),
  duplicate nested precomps to recompose `16:9 -> 9:16` (`~15 min`), and
  approve translated copy tables before regenerating localized voice/clips.

## Transparent overlays

Base the composition on `draft_cut.mp4` or `video_only.mp4`. For vertical
captions try 2–6 words per cue for 1–2.5 seconds, timed to measured audio.
Leave faces and product details visible. The [Shorts guide](../../youtube-clipping/SKILL.md)
gives the narrower safe zone for Shorts.

Remotion or an RGBA renderer can produce 1080p ProRes 4444 with
`--codec=prores --prores-profile=4444 --pixel-format=yuva444p10le`.
Transparent PNG frames are another intermediate when ProRes is unavailable.

```sh
make assemble CAMPAIGN=my-spot LUT=grade.cube GRAIN=4 OVERLAY=campaigns/my-spot/media/work/overlay.mov
```

An installed After Effects can also supply editable layers.
