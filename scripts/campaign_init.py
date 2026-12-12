#!/usr/bin/env python3
"""Scaffold a new campaign directory with Direction Brief V1 (brief.md) and taste-log.md."""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import argparse
import datetime
import importlib.util
import json
import re
from pathlib import Path


def _load_memory_compile():
    mod_path = Path(__file__).resolve().with_name("memory_compile.py")
    spec = importlib.util.spec_from_file_location("memory_compile", mod_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load sibling module: {mod_path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_MEMORY_COMPILE = _load_memory_compile()

SLUG_RE = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9_-]*$")
VALID_TRACKS = (
    "scratch_cinema",
    "v2v_one_take",
    "previz_3d_vfx",
    "performance_ads",
    "hybrid_motion_launch",
    "youtube_and_clipping",
)
VALID_SUB_FLOWS = (
    "remotion_overlays",
    "vfx_hero_shot",
    "v2v_rescue_or_recam",
    "shorts_cutdown",
)

SUBDIRS = (
    "prompts",
    "qc",
    "media/references",
    "media/lookbook",
    "media/lookbook/characters",
    "media/lookbook/locations",
    "media/lookbook/props",
    "media/lookbook/outfits",
    "media/stills",
    "media/shots",
    "media/audio",
    "media/exports",
)


def _render_brief_template(
    slug: str,
    brand: str | None,
    has_brand_taste: bool,
    track: str = "scratch_cinema",
    sub_flows: list[str] | None = None,
) -> str:
    title = slug.replace("-", " ").replace("_", " ").strip().title()
    if brand:
        brand_lines = f"- **Brand reference:** `brands/{brand}/brand.md`\n"
        if has_brand_taste:
            brand_lines += f"- **Brand taste seed:** `brands/{brand}/taste.md`\n"
    else:
        brand_lines = (
            "- **Brand reference:** <optional path to brands/<name>/brand.md or describe brand truth here>\n"
        )
    sf_line = f"sub_flows: {', '.join(sub_flows)}\n" if sub_flows else "sub_flows: none\n"
    return (
        f"# Brief: {title}\n"
        "\n"
        "status: draft\n"
        f"production_track: {track}\n"
        f"{sf_line}"
        "\n"
        "## Purpose & viewer effect\n"
        "\n"
        "- **Viewer takeaway:** <What should the viewer feel, remember, and do after watching?>\n"
        "- **State shift (Before -> After):** <What feeling or mental state does the viewer enter with, and what shifts by the end?>\n"
        "- **Primary misread risk:** <What must a cold viewer never mistake this video or brand for?>\n"
        "- **Target audience & channel:** <Who is watching and on which platform?>\n"
        "\n"
        "## Subject & visual truth\n"
        "\n"
        f"{brand_lines}"
        "- **Hero subject & invariants:** <Product, character, logo/label, material, or color truths that must never drift.>\n"
        "- **Reference media:** Place source photos under `media/references/` and list exact filenames here.\n"
        "\n"
        "## Format, audio & delivery\n"
        "\n"
        "- **Aspect ratio & duration:** <e.g. 16:9 or 9:16, 15s (3 shots x 5s)>\n"
        "- **Audio & voiceover:** <Spoken language, pronunciation notes, voice tone, diegetic sound, music mood.>\n"
        "- **Deliverables:** `media/exports/master.mp4` + `media/exports/stems/`\n"
        "\n"
        "## Constraints & boundaries\n"
        "\n"
        "- **Must not:** <Visual taboos, forbidden tropes, competitor references, text/logo distortions.>\n"
        "- **Scope & non-goals:** <What is explicitly out of scope for this campaign?>\n"
        "- **Budget & round policy:**\n"
        "  - Campaign cap: 400 credits\n"
        "  - Lookbook variants: 3\n"
        "  - Max auto-retries/asset: 2\n"
        "  - Auto-open dailies: true\n"
        "\n"
        "## Success signal\n"
        "\n"
        "- <Concrete observable criteria proving the finished spot achieves the intended viewer effect.>\n"
    )


def _render_taste_log_template(slug: str, brand: str | None, has_brand_taste: bool) -> str:
    title = slug.replace("-", " ").replace("_", " ").strip().title()
    seed_line = (
        f"Brand taste seed: `brands/{brand}/taste.md`\n"
        if brand and has_brand_taste
        else "Brand taste seed: none\n"
    )
    return (
        f"# Taste Log: {title}\n"
        "\n"
        f"{seed_line}"
        "\n"
        "The Producer records each Director decision and its reason in a `### TL-<NN>` entry.\n"
        "Use `Approved / LOCKED`, `More of`, `Change / Steer` or `Never` bullets.\n"
        "Mark overrides with `Supersedes: TL-<prev>`. The worker refreshes `taste-active.md` with\n"
        "`make memory-compile CAMPAIGN=<slug>`.\n"
    )


def scaffold_campaign(
    *,
    slug: str,
    brand: str | None = None,
    track: str = "scratch_cinema",
    sub_flows: list[str] | None = None,
    date_str: str | None = None,
    root: Path | None = None,
) -> Path:
    if not SLUG_RE.match(slug):
        raise ValueError(
            f"invalid slug '{slug}' (use alphanumeric characters, hyphens, and underscores only)"
        )
    if track not in VALID_TRACKS:
        raise ValueError(f"invalid --track '{track}' (expected one of {list(VALID_TRACKS)})")
    cleaned_sf: list[str] = []
    for sf in sub_flows or []:
        s = sf.strip()
        if not s:
            continue
        if s not in VALID_SUB_FLOWS:
            raise ValueError(f"invalid --sub-flows entry '{s}' (expected one of {list(VALID_SUB_FLOWS)})")
        if s not in cleaned_sf:
            cleaned_sf.append(s)

    if date_str is None:
        resolved_date = datetime.date.today().isoformat()
    else:
        try:
            resolved_date = datetime.date.fromisoformat(date_str).isoformat()
        except ValueError as exc:
            raise ValueError(
                f"invalid --date '{date_str}' (expected YYYY-MM-DD)"
            ) from exc

    repo_root = (
        Path(root).resolve()
        if root is not None
        else Path(__file__).resolve().parent.parent
    )
    campaign_dir = repo_root / "campaigns" / f"{resolved_date}-{slug}"

    if campaign_dir.exists():
        raise FileExistsError(f"campaign directory already exists: {campaign_dir}")

    has_brand_taste = bool(
        brand and (repo_root / "brands" / brand / "taste.md").is_file()
    )

    campaign_dir.mkdir(parents=True, exist_ok=False)
    for rel in SUBDIRS:
        (campaign_dir / rel).mkdir(parents=True, exist_ok=True)

    brief_path = campaign_dir / "brief.md"
    brief_path.write_text(
        _render_brief_template(slug, brand, has_brand_taste, track=track, sub_flows=cleaned_sf),
        encoding="utf-8",
    )

    taste_log_path = campaign_dir / "taste-log.md"
    taste_log_path.write_text(
        _render_taste_log_template(slug, brand, has_brand_taste), encoding="utf-8"
    )
    _MEMORY_COMPILE.compile_campaign_memory(campaign_dir)
    return campaign_dir


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Scaffold a new campaign directory under campaigns/<YYYY-MM-DD>-<slug>/."
    )
    parser.add_argument(
        "--slug",
        required=True,
        help="Short URL-safe campaign identifier (e.g. summer-launch).",
    )
    parser.add_argument(
        "--brand",
        default=None,
        help="Optional brand folder name under brands/<name>/.",
    )
    parser.add_argument(
        "--track",
        default="scratch_cinema",
        choices=VALID_TRACKS,
        help="Sticky production_track from docs/flows.md (default: scratch_cinema).",
    )
    parser.add_argument(
        "--sub-flows",
        default="",
        help="Optional comma-separated composable sub_flows (e.g. remotion_overlays,shorts_cutdown).",
    )
    parser.add_argument(
        "--date",
        default=None,
        help="Campaign date prefix in YYYY-MM-DD format (default: today).",
    )
    parser.add_argument(
        "--root",
        default=None,
        help="Repository root directory (default: parent of scripts/).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit created campaign paths as JSON.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        created = scaffold_campaign(
            slug=args.slug,
            brand=args.brand,
            track=args.track,
            sub_flows=[s for s in args.sub_flows.split(",") if s.strip()] if args.sub_flows else None,
            date_str=args.date,
            root=Path(args.root) if args.root else None,
        )
    except ValueError as exc:
        if args.as_json:
            print(json.dumps({"ok": False, "error": str(exc)}, indent=2))
        else:
            print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    except FileExistsError as exc:
        if args.as_json:
            print(json.dumps({"ok": False, "error": str(exc)}, indent=2))
        else:
            print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.as_json:
        print(
            json.dumps(
                {
                    "ok": True,
                    "campaign_dir": str(created),
                    "brief_path": str(created / "brief.md"),
                    "taste_log_path": str(created / "taste-log.md"),
                    "taste_active_path": str(created / "taste-active.md"),
                },
                indent=2,
            )
        )
    else:
        print(f"Created campaign scaffold: {created}")
        print(f"  Brief template:  {created / 'brief.md'}")
        print(f"  Taste log:       {created / 'taste-log.md'}")
        print(f"  Active taste:    {created / 'taste-active.md'}")
        print(f"  References dir:  {created / 'media' / 'references'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
