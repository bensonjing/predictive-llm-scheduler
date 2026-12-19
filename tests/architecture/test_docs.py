"""Validate the repository's inline Markdown conventions offline."""

import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_navigation() -> None:
    pages = {*ROOT.glob("*.md"), *DOCS.rglob("*.md")}
    pending = [ROOT / "AGENTS.md"]
    seen: set[Path] = set()
    while pending:
        page = pending.pop()
        if page in seen:
            continue
        seen.add(page)
        for url in re.findall(r"\]\(([^)]+)\)", read(page)):
            if url.startswith(("https://", "http://")):
                continue
            name, _, anchor = unquote(url).partition("#")
            dest = (page.parent / name).resolve() if name else page
            assert dest.is_relative_to(ROOT) and dest.is_file(), (
                f"{page}: repair local link {url}"
            )
            if dest.suffix == ".md":
                pending.append(dest)
                headings = re.findall(r"^#+ (.+)$", read(dest), re.M)
                anchors = {
                    re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                    for h in headings
                }
                assert not anchor or anchor in anchors, (
                    f"{page}: repair heading link {url}"
                )
    assert not pages - seen, (
        f"Link orphan pages from the documentation index: {pages - seen}"
    )
    for required in (
        "design/principles.md",
        "roadmap.md",
        "verification/invariants.md",
        "verification/strategy.md",
    ):
        assert DOCS / required in seen, f"Restore and link {required}"


def test_phase_contracts() -> None:
    phases = re.split(r"^## Phase (\d+) .+$", read(DOCS / "roadmap.md"), flags=re.M)
    assert phases[1::2] == list("1234567"), "Keep all seven phases in dependency order"
    for number, body in enumerate(phases[2::2], 1):
        for field in (
            "Depends on",
            "Objective",
            "Deliverables",
            "Architecture",
            "Verification",
            "Benchmark",
            "Exit",
        ):
            assert re.search(rf"^- \*\*{field}\*\* \S", body, re.M), (
                f"Phase {number} needs {field}"
            )


def test_registry() -> None:
    rows = [
        line
        for line in read(DOCS / "verification/invariants.md").splitlines()
        if line.startswith("|")
    ][2:]
    ids: set[str] = set()
    evidence = {
        "Proposed": None,
        "Implemented": "src/",
        "Tested": "tests/",
        "Model-checked": "specs/",
        "Formally proven": "specs/",
    }
    for row in rows:
        cells = [cell.strip() for cell in row.strip("|").split("|")]
        assert len(cells) == 7 and all(cells), f"Fill all registry fields: {row}"
        key, status = cells[0], cells[-1]
        assert re.fullmatch(r"[A-Z]+-\d{2,}", key) and key not in ids, (
            f"Fix duplicate or malformed ID {key}"
        )
        ids.add(key)
        assert status in evidence, f"{key}: unknown status {status}"
        folder = evidence[status]
        if folder:
            cell = cells[4] if status == "Implemented" else cells[5]
            assert f"](../../{folder}" in cell, (
                f"{key}: link {folder} evidence or lower status"
            )
        if status in {"Model-checked", "Formally proven"}:
            assert cells[5].count("](") >= 2, (
                f"{key}: link a reproducible verification record too"
            )
    assert ids, "Restore the invariant registry"
