#!/usr/bin/env python3
"""Validate Kombinu design tokens: JSON structure, hex syntax, CSS parity, and WCAG AA contrast."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEX_RE = re.compile(r"^#[0-9a-fA-F]{6}$")
ALIAS_RE = re.compile(r"^\{([a-z0-9-]+)\}$")


def _rel_luminance(hex_color: str) -> float:
    rgb = [int(hex_color[i : i + 2], 16) / 255.0 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_ratio(fg: str, bg: str) -> float:
    l1 = _rel_luminance(fg)
    l2 = _rel_luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def main() -> int:
    tokens_json = json.loads((ROOT / "tokens.json").read_text(encoding="utf-8"))
    tokens_css = (ROOT / "tokens.css").read_text(encoding="utf-8")

    errors: list[str] = []

    color_map: dict[str, str] = {}
    for entry in tokens_json["color"]["tokens"]:
        name = entry["name"]
        val = entry["value"]
        color_map[name] = val
        if not (HEX_RE.match(val) or ALIAS_RE.match(val)):
            errors.append(f"Invalid color value for {name}: {val}")
        if f"--{name}:" not in tokens_css:
            errors.append(f"Missing CSS custom property --{name} in tokens.css")

    # Resolve aliases
    resolved: dict[str, str] = {}
    for name, val in color_map.items():
        m = ALIAS_RE.match(val)
        if m:
            target = m.group(1)
            if target not in color_map:
                errors.append(f"Broken alias {name} -> {target}")
            else:
                resolved[name] = color_map[target]
        else:
            resolved[name] = val

    # Check spacing, radius, shadow, motion parity in tokens.css
    for group in ("spacing", "radius", "shadow", "motion"):
        for entry in tokens_json[group]["tokens"]:
            name = entry["name"]
            if f"--{name}:" not in tokens_css:
                errors.append(f"Missing CSS custom property --{name} ({group}) in tokens.css")

    # Verify WCAG AA contrast on critical text/ground pairs (>= 4.5:1)
    aa_pairs = [
        ("on-surface", "surface", 4.5),
        ("on-surface-variant", "surface", 4.5),
        ("primary", "surface-canvas", 4.5),
        ("on-primary", "primary", 4.5),
        ("on-primary", "primary-container", 4.5),
        ("on-secondary-container", "secondary-container", 4.5),
        ("brand-sunbeam-ink", "surface-canvas", 4.5),
        ("brand-sky-ink", "surface-canvas", 4.5),
        ("feedback-success-ink", "surface-canvas", 4.5),
        ("feedback-error-ink", "surface-canvas", 4.5),
        ("feedback-streak-ink", "surface-canvas", 4.5),
        ("feedback-gem-ink", "surface-canvas", 4.5),
        ("feedback-success", "surface-forest", 4.5),
        ("on-primary", "surface-ink", 4.5),
    ]
    for fg_name, bg_name, minimum in aa_pairs:
        ratio = contrast_ratio(resolved[fg_name], resolved[bg_name])
        if ratio < minimum:
            errors.append(
                f"Contrast check failed: {fg_name} ({resolved[fg_name]}) on "
                f"{bg_name} ({resolved[bg_name]}) = {ratio:.2f}:1 < {minimum}:1"
            )

    if errors:
        for err in errors:
            print(f"[ERROR] {err}", file=sys.stderr)
        return 1

    print(
        f"[OK] Validated {len(color_map)} color tokens, CSS parity, and "
        f"{len(aa_pairs)} WCAG AA contrast pairs."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
