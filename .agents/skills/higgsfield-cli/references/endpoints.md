# Higgsfield endpoint index

Discovery hints from the November 2026 catalog. Check the live schema
and quote for the specific job.

## By stage

- **`R2`–`R3` Lookbooks, Asset Bibles & Stills:** `product-photoshoot`
  (`--model gpt_image_2`, modes: `product_shot`, `lifestyle_scene`,
  `closeup_product_with_person`, `hero_banner`, `ad_creative_pack` — issue
  separate `--count 1` calls per `--variant A|B|C` with distinct `--out` paths);
  `soul_location` / `soul_cast` (`0.12 cr.`) for fast exploration;
  `seedream_5_5`, `nano_banana_2_1`, `kling_image_4_0`, `gpt_image_2_6`,
  `seedream_v5_pro`, `flux_3_image` for `2k`–`8k` locks; brand/vector/type
  (`recraft_v4_1`, `ideogram_4_6`, `ideogram_vector`); spatial/cast utilities
  (`3d_jutsu_angles`, `nano_banana_2_shots`, `nano_banana_2_relight`,
  `nano_banana_2_skin_enhancer`, `nano_banana_2_ai_stylist`, `flux_kontext`,
  `outpaint`, `flux_2_pro_outpaint`, `image_background_remover`, wf
  `image_decompose`) and `higgsfield soul-id create` (`--soul-2` /
  `--soul-cinematic` → `text2image_soul_v2` / `soul_cinematic`).
- **`R4`–`R5` Motion, Camera, Acting, 3D & Rescue:** `seedance_2_5` (`omni_reference`,
  `--draft true` → `--draft_job_id`, `video_extension`, `6s` 2-shot pairs);
  `kling4_0` / `kling_4_0_flash` (`reference-to-video`, `video-edit`,
  `kling_element_ids`, `--dynamic_range hdr`); `kling_o3_image_reference` /
  `kling_o3_flf`; `wan3_0` / `wan3_0_prime` / `veo3_1` / `flux_3_video` /
  `minimax_h3` / `magi_2`; camera & promo workflows (`cinematic_studio_video_4_0`,
  `cinematic_studio_video_3_5`, `cinematic_studio_3_0`, `cinematic_studio_video_v2`,
  `draw_to_video`, `reframe`, `marketing_studio_video`, `marketing_studio_v2_video`);
  performance/dialogue (`kling3_0_motion_control`, `hf_mult_motion_control_flash`,
  `intone`); prop rescue (`hf_mult_replace_object_flash`, `flux_3_video_edit`);
  3D & compositing/finishing (`hunyuan3d_v3_1_text_to_3d`,
  `tripo_h3_1_multiview_to_3d`, `meshy_v7_image_to_3d`, `video_background_remover`,
  `depth_anything_video`, `topaz_hyperion_2_5`, `video_deflicker`).
- **`R3`–`R5` Audio & Advisory Analysis:** VO (`text2speech_v2` + `voices list`,
  `seed_audio`), multi-speaker (`elevenlabs_v4`), voice swap/dubbing
  (`voice_change`, `dubbing`), music (`elevenlabs_music_v2_5`, `sonilo_music`),
  SFX (`mirelo_text_to_audio`), optional advisory pacing read
  (`brain_activity --medias <id>`).

## Web controls and gaps in CLI support

- **Web-only studios:** `Supercomputer / AI Motion Design` (formerly `Vibe
    Motion`, `/vibe-motion` → `/supercomputer`, plus `/ai-motion-designer` for
    AE + MCP; no `Unlimited`, no pre-gen alpha/ProRes toggle), `3D Jutsu`
    (desktop 3D set + QR smartphone camera tracking), `Popcorn`
    (`/storyboard-generator` Manual / Auto), `Canvas` (+ Figma plugin, no
    `Unlimited`), `Mr. Higgs / Assist`, and `Cinema Studio 4.0` (`/generate`:
    4 formats `Modern`/`DV Camcorder`/`8mm Film`/`35mm Film` + `Auto`, 5 lenses,
    3 apertures, 33 flat `#` camera presets; `Start/End Frame` only when
    switching to `Kling 3.0`; `Extend Video` on `/ai/video`; distinct from
    `Cinema Studio Image`/1.0–2.0 brand-camera racks).
- **Web-only controls & unquotable CLI models:** `AI Cast`, `Face Swap`,
    `Lipsync Studio` (`Emotion Wheel` is not visible in CS 4.0), creating Cinema
    Studio Elements or `kling_element_ids`, interactive light placement, and
    quoting/running `topaz_video`, `topaz_image`, `sam_3_3d` (`alpha v2` CLI
    cost unsupported) or `sam_3_video` (CLI cost HTTP 500).
- **Opaque Cinema Studio preset UUIDs** (`camera_model_id`, `camera_lens_id`,
  `camera_aperture_id`, `light_id`, etc.) are absent from `preset list`: leave
  unset (`Auto`) and describe optics/light in prose, or configure once in Web
  and extract via `higgsfield generate get <id> --json` into
  [`cinema-presets.example.json`](../../../../docs/cinema-presets.example.json) shape.
