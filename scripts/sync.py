#!/usr/bin/env python3
"""
sync.py - Compiles snippets/*.cpp plus target-specific templates and debuggers:
  - cppSnippets.code-snippets (IDE): templates/template-system.cpp + debuggers/debug6.h
  - vjudge_codebook.md (VJudge):     templates/template-codebook.cpp + debuggers/debug-codebook.h
  - ~/latex/codebook/main.pdf:       2-pass pdflatex compile
"""

import os
import re
import sys
import json
import shutil
import argparse
import subprocess
from pathlib import Path

# Paths
REPO_ROOT = Path(__file__).resolve().parent.parent
SNIPPETS_DIR = REPO_ROOT / "snippets"
GUIDES_DIR = REPO_ROOT / "guides"
OUTPUT_FILE = REPO_ROOT / "cppSnippets.code-snippets"
OUTPUT_CODEBOOK = REPO_ROOT / "vjudge_codebook.md"
CODEBOOK_DIR = Path.home() / "latex" / "codebook"

IDE_EXTRA_FILES = [
    REPO_ROOT / "templates" / "template-system.cpp",
    REPO_ROOT / "debuggers" / "debug6.h",
]

VJUDGE_EXTRA_FILES = [
    REPO_ROOT / "templates" / "template-codebook.cpp",
    REPO_ROOT / "debuggers" / "debug-codebook.h",
]

EDITOR_SNIPPET_DIRS = [
    Path.home() / ".config" / "Code" / "User" / "snippets",
    Path.home() / ".config" / "Antigravity IDE" / "User" / "snippets",
    Path.home() / ".config" / "Antigravity" / "User" / "snippets",
]


def generate_anchor(title: str) -> str:
    """Normalizes title into a clean markdown slug."""
    slug = title.strip().lower()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = re.sub(r"[\s]+", "-", slug)
    return slug


def snippet_from_file(file_path: Path):
    """Builds snippet entry dict from a .cpp or .h file."""
    try:
        rel_path = file_path.relative_to(SNIPPETS_DIR)
        category = rel_path.parts[0] if len(rel_path.parts) > 1 else "general"
    except ValueError:
        category = file_path.parent.name
    prefix = file_path.stem

    with open(file_path, "r", encoding="utf-8", errors="replace") as f:
        body = [line.rstrip("\r\n") for line in f]

    return {
        "prefix": prefix,
        "scope": "cpp",
        "description": f"[{category}] {prefix}",
        "body": body,
    }


def tex_to_markdown(text: str) -> list[str]:
    """Converts simple LaTeX guide files into clean Markdown while preserving $...$ math."""
    out = []
    depth = 0
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith(r"\setlength"):
            if not line and out and out[-1] != "":
                out.append("")
            continue
        if line.startswith(r"\noindent"):
            line = line[len(r"\noindent"):].lstrip()
            if not line:
                continue
        if line in (r"\begin{itemize}", r"\begin{enumerate}"):
            depth += 1
            continue
        if line in (r"\end{itemize}", r"\end{enumerate}"):
            depth = max(0, depth - 1)
            continue

        # Convert subsection headers
        m = re.match(r"\\subsection\*\{(.+)\}", line)
        if m:
            title = m.group(1).replace(r"\&", "&")
            out.append(f"###### {title}")
            continue

        # Handle \item (depth 1 -> "- ", depth 2 -> "  - ")
        prefix = ""
        if line.startswith(r"\item"):
            indent = "  " * max(0, depth - 1)
            prefix = f"{indent}- "
            line = line[5:].lstrip()
        elif depth > 0:
            prefix = "  " * depth

        # Expand \textbf before splitting on $...$ so bold headings with math stay intact
        line = re.sub(r"\\textbf\{\\texttt\{((?:[^}\\]|\\.)*)\}\}", r"**`\1`**", line)
        line = re.sub(r"\\textbf\{((?:[^}\\]|\\.)*)\}", r"**\1**", line)

        # Split by $...$ so we don't alter math expressions
        parts = re.split(r"(\$[^$]+\$)", line)
        converted = []
        for idx, part in enumerate(parts):
            if idx % 2 == 1:
                if part in ("$<$", "$>$"):
                    converted.append(part[1])
                else:
                    converted.append(part)
                continue
            p = part
            # Handle inline macros
            p = re.sub(r"\\textit\{((?:[^}\\]|\\.)*)\}", r"*\1*", p)
            p = re.sub(r"\\texttt\{((?:[^}\\]|\\.)*)\}", r"`\1`", p)
            p = p.replace(r"\_", "_").replace(r"\&", "&").replace(r"\%", "%")
            p = p.replace(r"\{", "{").replace(r"\}", "}")
            p = p.replace(r"\textbackslash ", "\\").replace(r"\textbackslash", "\\")
            p = p.replace(r"\textasciicircum{}", "^").replace(r"\textasciicircum", "^")
            p = p.replace(r"\textasciitilde{}", "~").replace(r"\textasciitilde", "~")
            p = p.replace(r"\textbar{}", "|").replace(r"\textbar", "|")
            p = p.replace("---", "—").replace("--", "–")
            if p.endswith(r"\\"):
                p = p[:-2].rstrip() + "  "
            converted.append(p)

        out.append(prefix + "".join(converted))

    while out and out[-1] == "":
        out.pop()
    return out


def collect_guides() -> list[tuple[str, list[str]]]:
    """Reads guides/ and returns (name, markdown_lines) pairs for VJudge codebook."""
    if not GUIDES_DIR.exists():
        return []
    guides = []
    for fpath in sorted(GUIDES_DIR.iterdir()):
        if not fpath.is_file():
            continue
        with open(fpath, "r", encoding="utf-8", errors="replace") as f:
            raw = f.read()
        if fpath.suffix == ".tex":
            body = tex_to_markdown(raw)
        elif fpath.suffix == ".json":
            body = ["```json", *[l.rstrip("\r\n") for l in raw.splitlines()], "```"]
        else:
            body = ["```cpp", *[l.rstrip("\r\n") for l in raw.splitlines()], "```"]
        guides.append((fpath.stem, body))
    return guides


def parse_latex_codebook_layout() -> list[tuple[str, list[tuple[str, list[str]]]]] | None:
    """Reads ~/latex/codebook/main.tex and returns chapters/sections in exact PDF order."""
    main_tex = CODEBOOK_DIR / "main.tex"
    if not main_tex.exists():
        return None

    lang_map = {"c++": "cpp", "cpp": "cpp", "bash": "bash", "json": "json"}
    groups: list[tuple[str, list[tuple[str, list[str]]]]] = []
    cur_items: list[tuple[str, list[str]]] | None = None
    pending_title: str | None = None
    included_stems: set[str] = set()

    def add_item(default_title: str, body: list[str]):
        nonlocal pending_title, cur_items
        if cur_items is None:
            cur_items = []
            groups.append(("General", cur_items))
        title = pending_title or default_title
        pending_title = None
        cur_items.append((title, body))

    def read_code_block(fpath: Path, lang: str) -> list[str]:
        with open(fpath, "r", encoding="utf-8", errors="replace") as f:
            code = [l.rstrip("\r\n") for l in f]
        return [f"```{lang}", *code, "```"]

    with open(main_tex, "r", encoding="utf-8", errors="replace") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("%"):
                continue

            m = re.match(r"\\group\{(.+)\}", line)
            if m:
                group_name = m.group(1).replace(r"\&", "&").strip()
                cur_items = []
                groups.append((group_name, cur_items))
                pending_title = None
                continue

            m = re.match(r"\\section\*\{(.+)\}", line)
            if m:
                pending_title = m.group(1).replace(r"\&", "&").strip()
                continue

            m = re.match(r"\\snip(?:\[([^\]]+)\])?\{([^}]+)\}", line)
            if m:
                lang = lang_map.get((m.group(1) or "cpp").strip().lower(), "cpp")
                fpath = SNIPPETS_DIR / m.group(2).strip()
                if fpath.exists():
                    included_stems.add(fpath.stem)
                    add_item(fpath.stem, read_code_block(fpath, lang))
                continue

            m = re.match(r"\\guidetex\{([^}]+)\}", line)
            if m:
                fpath = GUIDES_DIR / m.group(1).strip()
                if fpath.exists():
                    with open(fpath, "r", encoding="utf-8", errors="replace") as gf:
                        add_item(fpath.stem, tex_to_markdown(gf.read()))
                continue

            m = re.match(r"\\guidecode(?:\[([^\]]+)\])?\{([^}]+)\}", line)
            if m:
                lang = lang_map.get((m.group(1) or "cpp").strip().lower(), "cpp")
                fpath = GUIDES_DIR / m.group(2).strip()
                if fpath.exists():
                    add_item(fpath.stem, read_code_block(fpath, lang))
                continue

            m = re.match(r"\\lstinputlisting(?:\[language=([^\]]+)\])?\{\\basepath/([^}]+)\}", line)
            if m:
                lang = lang_map.get((m.group(1) or "cpp").strip().lower(), "cpp")
                fpath = REPO_ROOT / m.group(2).strip()
                if fpath.exists():
                    add_item(fpath.stem, read_code_block(fpath, lang))
                continue

    # Append any snippet in snippets/ not listed in main.tex so nothing is silently dropped
    missing = []
    if SNIPPETS_DIR.exists():
        for root, _, files in os.walk(SNIPPETS_DIR):
            for fname in sorted(files):
                if fname.endswith((".cpp", ".h")):
                    fpath = Path(root) / fname
                    if fpath.stem not in included_stems:
                        missing.append((fpath.stem, read_code_block(fpath, "cpp")))
    if missing:
        groups.append(("Other Snippets", sorted(missing, key=lambda x: x[0])))

    return groups


def build_vjudge_codebook(snippets_dict: dict, guides: list[tuple[str, list[str]]] | None = None) -> str:
    """Assembles Table of Contents and formatted sections into a single Markdown file."""
    lines = [
        "### 📖 Competitive Programming Codebook",
        "",
        "#### 📑 Table of Contents",
        "",
    ]

    layout = parse_latex_codebook_layout()
    if layout is not None:
        for group_name, items in layout:
            if not items:
                continue
            lines.append(f"- **{group_name}**")
            for title, _ in items:
                lines.append(f"  - [{title}](#{generate_anchor(title)})")
            lines.append("")

        for group_name, items in layout:
            if not items:
                continue
            lines.append("---")
            lines.append(f"#### {group_name}")
            lines.append("")
            for title, body in items:
                lines.append(f"##### {title}")
                lines.extend(body)
                lines.append("")

        return "\n".join(lines).strip() + "\n"

    # Fallback alphabetical layout when main.tex is unavailable
    categories = {}
    for key, snip in snippets_dict.items():
        desc = snip.get("description", "")
        if desc.startswith("[") and "]" in desc:
            cat = desc[1:desc.index("]")]
        else:
            cat = "general"
        categories.setdefault(cat, []).append((key, snip))

    priority = ["templates", "debuggers"]
    sorted_cats = sorted(
        categories.keys(),
        key=lambda c: (priority.index(c) if c in priority else 999, c),
    )

    # Generate TOC
    for cat in sorted_cats:
        lines.append(f"- **{cat}**")
        items = sorted(categories[cat], key=lambda x: x[0])
        for key, snip in items:
            anchor = generate_anchor(key)
            lines.append(f"  - [{key}](#{anchor})")
        lines.append("")

    if guides:
        lines.append("- **guides**")
        for name, _ in guides:
            lines.append(f"  - [{name}](#{generate_anchor(name)})")
        lines.append("")

    # Generate content sections
    for cat in sorted_cats:
        lines.append("---")
        lines.append(f"#### {cat}")
        lines.append("")
        items = sorted(categories[cat], key=lambda x: x[0])
        for key, snip in items:
            lines.append(f"##### {key}")
            lines.append("```cpp")
            lines.extend(snip.get("body", []))
            lines.append("```")
            lines.append("")

    if guides:
        lines.append("---")
        lines.append("#### guides")
        lines.append("")
        for name, body in guides:
            lines.append(f"##### {name}")
            lines.extend(body)
            lines.append("")

    return "\n".join(lines).strip() + "\n"


def save_snippets(ide_snippets, write_ide: bool = True, write_vjudge: bool = True):
    """Saves IDE snippets to OUTPUT_FILE and/or VJudge codebook to OUTPUT_CODEBOOK."""
    if write_ide:
        sorted_ide = {k: ide_snippets[k] for k in sorted(ide_snippets.keys())}
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            json.dump(sorted_ide, f, indent=4, ensure_ascii=False)
        print(f"Updated snippets file: {OUTPUT_FILE.relative_to(REPO_ROOT)}")

    if write_vjudge:
        ide_extra_keys = {p.stem for p in IDE_EXTRA_FILES}
        vjudge_snippets = {k: v for k, v in ide_snippets.items() if k not in ide_extra_keys}
        for extra_file in VJUDGE_EXTRA_FILES:
            if extra_file.exists():
                vjudge_snippets[extra_file.stem] = snippet_from_file(extra_file)
        codebook_md = build_vjudge_codebook(vjudge_snippets, collect_guides())
        with open(OUTPUT_CODEBOOK, "w", encoding="utf-8") as f:
            f.write(codebook_md)
        print(f"Updated VJudge codebook: {OUTPUT_CODEBOOK.relative_to(REPO_ROOT)}")


def build_latex_codebook() -> bool:
    """Compiles ~/latex/codebook/main.tex twice so LastPage resolves."""
    main_tex = CODEBOOK_DIR / "main.tex"
    if not main_tex.exists():
        print(f"Skipping LaTeX codebook: {main_tex} not found.")
        return False
    if not shutil.which("pdflatex"):
        print("Skipping LaTeX codebook: pdflatex not installed.")
        return False

    for _ in range(2):
        res = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "main.tex"],
            cwd=CODEBOOK_DIR,
            capture_output=True,
            text=True,
        )
        if res.returncode != 0:
            print(f"Error compiling LaTeX codebook ({main_tex}); check {CODEBOOK_DIR / 'main.log'}")
            return False

    print(f"Updated LaTeX codebook: {CODEBOOK_DIR / 'main.pdf'}")
    return True


def full_build(build_pdf: bool = True):
    """Scans all snippet and extra files and builds editor snippets, VJudge codebook, and LaTeX PDF."""
    snippets = {}
    if not SNIPPETS_DIR.exists():
        print(f"Error: {SNIPPETS_DIR} does not exist.")
        sys.exit(1)

    for root, _, files in os.walk(SNIPPETS_DIR):
        for fname in sorted(files):
            if fname.endswith((".cpp", ".h")):
                fpath = Path(root) / fname
                key = fpath.stem
                snippets[key] = snippet_from_file(fpath)

    # Include IDE extra snippet files (e.g. templates/template-system.cpp, debuggers/debug6.h)
    for extra_file in IDE_EXTRA_FILES:
        if extra_file.exists():
            snippets[extra_file.stem] = snippet_from_file(extra_file)

    save_snippets(snippets)
    print(f"Successfully compiled {len(snippets)} snippets.")
    if build_pdf:
        build_latex_codebook()
    return snippets


def incremental_update(build_pdf: bool = True):
    """Updates only changed/added/deleted snippets based on git diff/status."""
    if not OUTPUT_FILE.exists() or not OUTPUT_CODEBOOK.exists():
        return full_build(build_pdf=build_pdf)

    ide_extra_rel = {p.relative_to(REPO_ROOT) for p in IDE_EXTRA_FILES}
    vjudge_extra_rel = {p.relative_to(REPO_ROOT) for p in VJUDGE_EXTRA_FILES}
    diff_targets = ["snippets/", "guides/", "templates/", "debuggers/", "stress-testing/"]

    # Get git diff --cached (staged) files, or fall back to unstaged if empty
    res = subprocess.run(
        ["git", "diff", "--cached", "--name-status"] + diff_targets,
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    diff_output = res.stdout.strip()

    if not diff_output:
        # Check unstaged status
        res = subprocess.run(
            ["git", "status", "--porcelain"] + diff_targets,
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
        )
        diff_output = res.stdout.strip()

    if not diff_output:
        # Nothing changed
        return

    # Load existing snippets
    try:
        with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
            snippets = json.load(f)
    except Exception:
        return full_build(build_pdf=build_pdf)

    def is_core_snippet(rel_path: Path) -> bool:
        return (
            rel_path.suffix in [".cpp", ".h"]
            and bool(rel_path.parts)
            and rel_path.parts[0] == "snippets"
        )

    def is_ide_snippet(rel_path: Path) -> bool:
        return is_core_snippet(rel_path) or (
            rel_path.suffix in [".cpp", ".h"] and rel_path in ide_extra_rel
        )

    def is_vjudge_extra(rel_path: Path) -> bool:
        return (
            (bool(rel_path.parts) and rel_path.parts[0] in ("guides", "stress-testing"))
            or rel_path in vjudge_extra_rel
        )

    ide_changed = False
    vjudge_changed = False
    pdf_changed = False
    for line in diff_output.splitlines():
        parts = line.strip().split()
        if len(parts) < 2:
            continue
        status = parts[0]
        pdf_changed = True
        # In case of rename: R100 old new
        if status.startswith("R") and len(parts) >= 3:
            old_path = Path(parts[1])
            new_path = Path(parts[2])
            if is_ide_snippet(old_path):
                snippets.pop(old_path.stem, None)
                ide_changed = True
            if is_ide_snippet(new_path) and (REPO_ROOT / new_path).exists():
                snippets[new_path.stem] = snippet_from_file(REPO_ROOT / new_path)
                ide_changed = True
            if is_core_snippet(old_path) or is_core_snippet(new_path):
                vjudge_changed = True
            if is_vjudge_extra(old_path) or is_vjudge_extra(new_path):
                vjudge_changed = True
            continue

        file_rel = Path(parts[1])
        if is_vjudge_extra(file_rel):
            vjudge_changed = True
            print(f"Updated VJudge extra: {file_rel.stem}")
            continue
        if not is_ide_snippet(file_rel):
            continue

        key = file_rel.stem
        full_path = REPO_ROOT / file_rel

        if status == "D":
            if key in snippets:
                del snippets[key]
                ide_changed = True
                if is_core_snippet(file_rel):
                    vjudge_changed = True
                print(f"Removed snippet: {key}")
        elif full_path.exists():
            snippets[key] = snippet_from_file(full_path)
            ide_changed = True
            if is_core_snippet(file_rel):
                vjudge_changed = True
            print(f"Updated snippet: {key}")

    if ide_changed or vjudge_changed:
        save_snippets(snippets, write_ide=ide_changed, write_vjudge=vjudge_changed)
    if pdf_changed and build_pdf:
        build_latex_codebook()


def setup_symlinks():
    """Creates symlinks from editor user snippet directories to OUTPUT_FILE."""
    if not OUTPUT_FILE.exists():
        full_build()

    target = OUTPUT_FILE.resolve()

    for snip_dir in EDITOR_SNIPPET_DIRS:
        if not snip_dir.parent.parent.exists():
            # Editor not installed, skip
            continue

        snip_dir.mkdir(parents=True, exist_ok=True)
        link_path = snip_dir / "cppSnippets.code-snippets"

        # Check existing
        if link_path.is_symlink():
            current_target = link_path.resolve()
            if current_target == target:
                print(f"Already linked: {link_path} -> {target}")
                continue
            else:
                link_path.unlink()
        elif link_path.exists():
            backup = snip_dir / "cppSnippets.code-snippets.bak"
            print(f"Backing up existing file: {link_path} -> {backup}")
            shutil.move(link_path, backup)

        link_path.symlink_to(target)
        print(f"Created symlink: {link_path} -> {target}")


def main():
    parser = argparse.ArgumentParser(
        description="Sync snippets to VS Code / Antigravity IDE, VJudge codebook, and LaTeX PDF"
    )
    parser.add_argument("--symlink", action="store_true", help="Set up editor symlinks")
    parser.add_argument("--only-changed", action="store_true", help="Incrementally update changed files")
    parser.add_argument("--no-pdf", action="store_true", help="Skip compiling LaTeX codebook PDF")
    args = parser.parse_args()

    if args.symlink:
        setup_symlinks()
    elif args.only_changed:
        incremental_update(build_pdf=not args.no_pdf)
    else:
        full_build(build_pdf=not args.no_pdf)


if __name__ == "__main__":
    main()
