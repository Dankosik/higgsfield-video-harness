#!/usr/bin/env python3
"""Validate AGENTS.md, Codex config sync, native roles, and skill contracts."""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import argparse
import importlib.util
import json
import re
import tomllib
import urllib.parse
from pathlib import Path
from typing import Any

REQUIRED_ROLE_KEYS = ("name", "description", "developer_instructions")
ROLE_HANDOFFS = {"worker-agent": "producer-result", "reviewer-agent": "review-result"}
AGENTS_MD_MAX_LINES = 100
DECISION_SKILL_MAX_LINES = 300
SKILL_DESCRIPTION_MAX_CHARS = 320


def _extract_relative_link_paths(md_path: Path, text: str, repo_root: Path) -> list[tuple[int, str, Path]]:
    """Extract resolved local link targets from Markdown (ignoring fenced & inline code)."""
    results: list[tuple[int, str, Path]] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    for lineno, line in enumerate(text.splitlines(), start=1):
        fm = _CHECK_DOCS.FENCE_RE.match(line)
        if not in_fence and fm:
            in_fence = True
            fence_char = fm.group(1)[0]
            fence_len = len(fm.group(1))
            continue
        if in_fence:
            stripped = line.lstrip()
            if (
                stripped.startswith(fence_char * fence_len)
                and stripped.strip(fence_char).strip() == ""
            ):
                in_fence = False
            continue

        scrubbed = _CHECK_DOCS._replace_inline_code(line)
        for match in _CHECK_DOCS.LINK_RE.finditer(scrubbed):
            target = _CHECK_DOCS._parse_link_target(match.group(1))
            if not target:
                continue
            low = target.lower()
            if any(low.startswith(scheme) for scheme in _CHECK_DOCS.SKIP_SCHEMES):
                continue
            path_part = target.split("#", 1)[0].split("?", 1)[0]
            path_unquoted = urllib.parse.unquote(path_part)
            if not path_unquoted:
                dest = md_path.resolve()
            elif path_unquoted.startswith("/"):
                dest = (repo_root / path_unquoted.lstrip("/")).resolve()
            else:
                dest = (md_path.parent / path_unquoted).resolve()
            results.append((lineno, target, dest))

    return results


def _load_check_docs():
    mod_path = Path(__file__).resolve().with_name("check-docs.py")
    spec = importlib.util.spec_from_file_location("check_docs", mod_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load sibling module: {mod_path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_CHECK_DOCS = _load_check_docs()


def _strip_inline_comment(raw: str) -> str:
    """Remove unquoted trailing `# comment` from a YAML scalar."""
    in_single = False
    in_double = False
    escaped = False
    for idx, ch in enumerate(raw):
        if escaped:
            escaped = False
            continue
        if ch == "\\" and in_double:
            escaped = True
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double and (idx == 0 or raw[idx - 1].isspace()):
            return raw[:idx].rstrip()
    return raw.rstrip()


def _parse_yaml_scalar(raw: str) -> Any:
    val = _strip_inline_comment(raw.strip())
    if not val:
        return ""
    if (val.startswith('"') and val.endswith('"') and len(val) >= 2) or (
        val.startswith("'") and val.endswith("'") and len(val) >= 2
    ):
        quote = val[0]
        inner = val[1:-1]
        if quote == '"':
            return (
                inner.replace('\\"', '"')
                .replace("\\n", "\n")
                .replace("\\t", "\t")
                .replace("\\\\", "\\")
            )
        return inner.replace("''", "'")
    low = val.lower()
    if low == "true":
        return True
    if low == "false":
        return False
    if low in ("null", "~"):
        return None
    if re.match(r"^-?\d+$", val):
        return int(val)
    if re.match(r"^-?\d+\.\d+$", val):
        return float(val)
    return val


def parse_simple_yaml(text: str) -> dict[str, Any]:
    """Parse a clean subset of YAML (nested dicts, lists, block scalars) using stdlib only."""
    lines = text.splitlines()
    root: dict[str, Any] = {}
    # Stack of (indent, container_dict)
    stack: list[tuple[int, dict[str, Any]]] = [(-1, root)]

    idx = 0
    n = len(lines)
    while idx < n:
        line = lines[idx]
        if not line.strip() or line.lstrip().startswith("#"):
            idx += 1
            continue

        indent = len(line) - len(line.lstrip(" "))
        stripped = line.strip()

        # Skip YAML list entries belonging to the parent key (handled below if preceded by key:)
        if stripped.startswith("- "):
            idx += 1
            continue

        if ":" not in stripped:
            raise ValueError(f"invalid YAML line {idx + 1}: {stripped!r}")

        key_part, _, rest_part = stripped.partition(":")
        key = key_part.strip().strip("\"'")
        if not key:
            raise ValueError(f"empty YAML key on line {idx + 1}")
        rest = rest_part.strip()

        while len(stack) > 1 and indent <= stack[-1][0]:
            stack.pop()
        target = stack[-1][1]

        # Block scalar (|, >)
        if rest in ("|", "|-", "|+", ">", ">-", ">+"):
            fold = rest.startswith(">")
            block_lines: list[str] = []
            idx += 1
            block_indent: int | None = None
            while idx < n:
                bline = lines[idx]
                if not bline.strip():
                    block_lines.append("")
                    idx += 1
                    continue
                bindent = len(bline) - len(bline.lstrip(" "))
                if bindent <= indent:
                    break
                if block_indent is None:
                    block_indent = bindent
                block_lines.append(bline[min(block_indent, bindent) :])
                idx += 1
            if fold:
                target[key] = " ".join(s.strip() for s in block_lines if s.strip()).strip()
            else:
                target[key] = "\n".join(block_lines).strip()
            continue

        # Empty value -> either nested mapping or YAML list on indented lines
        if rest == "" or rest.startswith("#"):
            # Look ahead to next non-blank, non-comment line
            look = idx + 1
            while look < n and (not lines[look].strip() or lines[look].lstrip().startswith("#")):
                look += 1
            if look < n:
                next_indent = len(lines[look]) - len(lines[look].lstrip(" "))
                next_stripped = lines[look].strip()
                if next_indent > indent and next_stripped.startswith("- "):
                    items: list[Any] = []
                    idx = look
                    while idx < n:
                        lline = lines[idx]
                        if not lline.strip() or lline.lstrip().startswith("#"):
                            idx += 1
                            continue
                        lindent = len(lline) - len(lline.lstrip(" "))
                        lstripped = lline.strip()
                        if lindent < next_indent or not lstripped.startswith("- "):
                            break
                        items.append(_parse_yaml_scalar(lstripped[2:]))
                        idx += 1
                    target[key] = items
                    continue
                if next_indent > indent:
                    child: dict[str, Any] = {}
                    target[key] = child
                    stack.append((indent, child))
                    idx += 1
                    continue
            target[key] = ""
            idx += 1
            continue

        # Multi-line unquoted continuation (e.g., description folded across indented lines)
        val_lines = [rest]
        next_idx = idx + 1
        while next_idx < n:
            nline = lines[next_idx]
            if not nline.strip() or nline.lstrip().startswith("#"):
                break
            nindent = len(nline) - len(nline.lstrip(" "))
            nstripped = nline.strip()
            if nindent > indent and ":" not in nstripped and not nstripped.startswith("- "):
                val_lines.append(nstripped)
                next_idx += 1
            else:
                break
        if len(val_lines) > 1:
            target[key] = _parse_yaml_scalar(" ".join(val_lines))
            idx = next_idx
        else:
            target[key] = _parse_yaml_scalar(rest)
            idx += 1

    return root


def _extract_frontmatter(text: str) -> tuple[dict[str, Any] | None, str | None]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "missing opening '---' YAML frontmatter delimiter"
    end_idx: int | None = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, "missing closing '---' YAML frontmatter delimiter"
    fm_text = "\n".join(lines[1:end_idx])
    try:
        parsed = parse_simple_yaml(fm_text)
    except ValueError as exc:
        return None, f"malformed YAML frontmatter: {exc}"
    return parsed, None


def _find_nested_key(data: dict[str, Any], target_key: str) -> tuple[bool, Any]:
    if target_key in data:
        return True, data[target_key]
    for v in data.values():
        if isinstance(v, dict):
            found, val = _find_nested_key(v, target_key)
            if found:
                return True, val
    return False, None


def _load_toml(path: Path, label: str, errors: list[str]) -> dict[str, Any] | None:
    if not path.is_file():
        errors.append(f"missing required file: {label}")
        return None
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        errors.append(f"{label}: failed to parse TOML: {exc}")
        return None
    if not isinstance(data, dict):
        errors.append(f"{label}: TOML root must be a table")
        return None
    return data


def validate_instructions(repo_root: Path) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    checked = {
        "roles": 0,
        "skills": 0,
        "workflow_skills": 0,
        "decision_skills": 0,
    }

    # 1. Core files
    agents_md = repo_root / "AGENTS.md"
    if not agents_md.is_file() or not agents_md.read_text(encoding="utf-8").strip():
        errors.append("missing or empty required file: AGENTS.md")
    else:
        agents_text = agents_md.read_text(encoding="utf-8")
        agents_lines = len(agents_text.splitlines())
        if agents_lines > AGENTS_MD_MAX_LINES:
            errors.append(
                f"AGENTS.md has {agents_lines} lines (must be <= {AGENTS_MD_MAX_LINES} lines)"
            )
        skills_root_resolved = (repo_root / ".agents" / "skills").resolve()
        for lineno, target, dest in _extract_relative_link_paths(agents_md, agents_text, repo_root):
            try:
                rel_parts = dest.relative_to(skills_root_resolved).parts
            except ValueError:
                continue
            if len(rel_parts) >= 3 and rel_parts[1] == "references":
                errors.append(
                    f"AGENTS.md:{lineno}: deep link '{target}' bypasses owning "
                    f"'.agents/skills/{rel_parts[0]}/SKILL.md'; route through SKILL.md instead"
                )

    proj_toml = _load_toml(
        repo_root / ".agents" / "codex-project.toml",
        ".agents/codex-project.toml",
        errors,
    )
    codex_toml = _load_toml(
        repo_root / ".codex" / "config.toml",
        ".codex/config.toml",
        errors,
    )

    # 2. Config sync checks
    if proj_toml is not None and codex_toml is not None:
        for key in ("features", "agents", "developer_instructions"):
            if codex_toml.get(key) != proj_toml.get(key):
                errors.append(f"config mismatch: {key} in .codex/config.toml and .agents/codex-project.toml")

        features = codex_toml.get("features")
        agents = codex_toml.get("agents")
        if not isinstance(features, dict) or features.get("multi_agent_v2") is not True:
            errors.append(".codex/config.toml: enable features.multi_agent_v2")
        if not isinstance(agents, dict) or agents.get("enabled") is not True:
            errors.append(".codex/config.toml: set agents.enabled = true")
        else:
            slots = agents.get("max_concurrent_threads_per_session")
            if type(slots) is not int or slots < 2:
                errors.append(".codex/config.toml: reserve capacity for a worker and independent review")

        developer = codex_toml.get("developer_instructions")
        if not isinstance(developer, str) or not developer.strip():
            errors.append(".codex/config.toml: missing developer_instructions")
        mcp_hf = ((codex_toml.get("mcp_servers") or {}).get("higgsfield")) or {}
        mcp_url = mcp_hf.get("url") if isinstance(mcp_hf, dict) else None
        if not isinstance(mcp_url, str) or not mcp_url.strip():
            errors.append(".codex/config.toml: missing non-empty '[mcp_servers.higgsfield].url'")

    # 3. Native Codex roles double as briefs for clients without a role selector.
    roles_dir = repo_root / ".codex" / "agents"
    handoff_doc = repo_root / "docs" / "delegation.md"
    anchors = _CHECK_DOCS.extract_anchors(handoff_doc) if handoff_doc.is_file() else set()
    for name in ROLE_HANDOFFS:
        if not (roles_dir / f"{name}.toml").is_file():
            errors.append(f"missing required role: .codex/agents/{name}.toml")
    for path in sorted(roles_dir.glob("*.toml")):
        checked["roles"] += 1
        rel = str(path.relative_to(repo_root))
        role = _load_toml(path, rel, errors)
        if role is None:
            continue
        for key in REQUIRED_ROLE_KEYS:
            if not isinstance(role.get(key), str) or not role[key].strip():
                errors.append(f"{rel}: missing or empty required string key '{key}'")
        if role.get("name") != path.stem:
            errors.append(f"{rel}: role name must match filename stem '{path.stem}'")
        anchor = ROLE_HANDOFFS.get(path.stem)
        if anchor:
            target = f"docs/delegation.md#{anchor}"
            if anchor not in anchors or target not in str(role.get("developer_instructions")):
                errors.append(f"{rel}: missing handoff reference or anchor '{target}'")

    # 4. Validate .agents/skills/<dir>/SKILL.md
    skills_dir = repo_root / ".agents" / "skills"
    if skills_dir.is_dir():
        skill_dirs = sorted(
            p for p in skills_dir.iterdir() if p.is_dir() and not p.name.startswith(".")
        )
        for sdir in skill_dirs:
            checked["skills"] += 1
            skill_md = sdir / "SKILL.md"
            rel_dir = str(sdir.relative_to(repo_root))
            if not skill_md.is_file():
                errors.append(f"{rel_dir}: missing required SKILL.md")
                continue

            text = skill_md.read_text(encoding="utf-8")
            rel_skill = str(skill_md.relative_to(repo_root))
            fm, fm_err = _extract_frontmatter(text)
            if fm_err is not None or fm is None:
                errors.append(f"{rel_skill}: {fm_err}")
                continue

            sname = fm.get("name")
            if not isinstance(sname, str) or sname.strip() != sdir.name:
                errors.append(
                    f"{rel_skill}: frontmatter 'name' ({sname!r}) must match directory name '{sdir.name}'"
                )

            sdesc = fm.get("description")
            if not isinstance(sdesc, str) or not sdesc.strip():
                errors.append(f"{rel_skill}: frontmatter 'description' must be non-empty")
            elif len(sdesc.strip()) > SKILL_DESCRIPTION_MAX_CHARS:
                errors.append(
                    f"{rel_skill}: frontmatter 'description' has {len(sdesc.strip())} chars "
                    f"(must be <= {SKILL_DESCRIPTION_MAX_CHARS} chars to keep always-loaded context lean)"
                )

            # Resolve kind (top-level or nested under metadata)
            raw_kind = fm.get("kind")
            if not raw_kind and isinstance(fm.get("metadata"), dict):
                raw_kind = fm["metadata"].get("kind")
            kind = str(raw_kind).strip().lower() if raw_kind else "decision"

            # Resolve disable-model-invocation flag
            raw_dmi = fm.get("disable-model-invocation")
            if raw_dmi is None and isinstance(fm.get("metadata"), dict):
                raw_dmi = fm["metadata"].get("disable-model-invocation")
            disable_model_invocation = raw_dmi is True

            openai_yaml = sdir / "agents" / "openai.yaml"
            oy_data: dict[str, Any] | None = None
            oy_exists = openai_yaml.is_file()
            if oy_exists:
                try:
                    oy_data = parse_simple_yaml(openai_yaml.read_text(encoding="utf-8"))
                except ValueError as exc:
                    errors.append(
                        f"{rel_dir}/agents/openai.yaml: failed to parse YAML: {exc}"
                    )

            allow_implicit_false = False
            if oy_data is not None:
                found_flag, flag_val = _find_nested_key(
                    oy_data, "allow_implicit_invocation"
                )
                allow_implicit_false = found_flag and flag_val is False

            if kind == "workflow":
                checked["workflow_skills"] += 1
                if not oy_exists:
                    errors.append(
                        f"{rel_skill}: workflow skill must have '{rel_dir}/agents/openai.yaml'"
                    )
                elif oy_data is not None and not allow_implicit_false:
                    _, flag_val = _find_nested_key(oy_data, "allow_implicit_invocation")
                    errors.append(
                        f"{rel_dir}/agents/openai.yaml: workflow skill must set "
                        f"'allow_implicit_invocation: false' (found {flag_val!r})"
                    )
            else:
                checked["decision_skills"] += 1
                line_count = len(text.splitlines())
                if line_count >= DECISION_SKILL_MAX_LINES:
                    errors.append(
                        f"{rel_skill}: decision skill has {line_count} lines "
                        f"(must be under {DECISION_SKILL_MAX_LINES} lines)"
                    )

            # Invocation-mode symmetry between SKILL.md and agents/openai.yaml
            if disable_model_invocation:
                if not oy_exists and kind != "workflow":
                    errors.append(
                        f"{rel_skill}: 'disable-model-invocation: true' requires "
                        f"'{rel_dir}/agents/openai.yaml' with 'allow_implicit_invocation: false'"
                    )
                elif oy_data is not None and not allow_implicit_false and kind != "workflow":
                    _, flag_val = _find_nested_key(oy_data, "allow_implicit_invocation")
                    errors.append(
                        f"{rel_dir}/agents/openai.yaml: 'disable-model-invocation: true' in SKILL.md "
                        f"requires 'allow_implicit_invocation: false' (found {flag_val!r})"
                    )
            elif allow_implicit_false:
                errors.append(
                    f"{rel_skill}: '{rel_dir}/agents/openai.yaml' sets "
                    "'allow_implicit_invocation: false' but SKILL.md omits "
                    "'disable-model-invocation: true'"
                )

            if oy_data is not None and not allow_implicit_false:
                for req_meta in ("display_name", "short_description"):
                    found_m, m_val = _find_nested_key(oy_data, req_meta)
                    if not found_m or not isinstance(m_val, str) or not m_val.strip():
                        errors.append(
                            f"{rel_dir}/agents/openai.yaml: model-invoked skill requires non-empty '{req_meta}'"
                        )

            # Every references/*.md file under a skill must be linked from its owning SKILL.md
            refs_dir = sdir / "references"
            if refs_dir.is_dir():
                linked_targets = {
                    dest
                    for _, _, dest in _extract_relative_link_paths(skill_md, text, repo_root)
                }
                for ref_md in sorted(refs_dir.glob("*.md")):
                    if ref_md.resolve() not in linked_targets:
                        rel_ref = str(ref_md.relative_to(repo_root))
                        errors.append(
                            f"{rel_ref}: orphan reference doc is not linked from '{rel_skill}'"
                        )

    return {
        "ok": len(errors) == 0,
        "repo_root": str(repo_root),
        "checked": checked,
        "warnings": warnings,
        "errors": errors,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate AGENTS.md, .codex/config.toml sync, .codex/agents, and .agents/skills."
    )
    parser.add_argument(
        "repo_root",
        nargs="?",
        default=".",
        help="Path to repository root (default: current directory).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit validation report as JSON.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    root = Path(args.repo_root).resolve()
    if not root.is_dir():
        msg = f"repository root directory not found: {root}"
        if args.as_json:
            print(json.dumps({"ok": False, "error": msg}, indent=2))
        else:
            print(f"ERROR: {msg}", file=sys.stderr)
        return 2

    report = validate_instructions(root)
    if args.as_json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        state = "OK" if report["ok"] else "FAIL"
        chk = report["checked"]
        print(
            f"[{state}] instructions check ({root}): "
            f"roles={chk['roles']}, skills={chk['skills']} "
            f"(workflow={chk['workflow_skills']}, decision={chk['decision_skills']})"
        )
        for w in report["warnings"]:
            print(f"  WARN: {w}")
        for e in report["errors"]:
            print(f"  ERROR: {e}")

    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
