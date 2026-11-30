"""Ledger parsing and search for experience-retrieval-mcp.

Entry format (one per line, pipe-separated)::

    YYYY-MM-DD | source | experience text

Lineage classification (gui-nei / gui-wai) travels with each entry: entries
whose source repository is a preserved upstream snapshot under a permissive
license are "external" (gui-wai) and safe to expose; entries derived from
in-house repositories are "internal" (gui-nei) and are filtered from public
tool output by default.
"""
from __future__ import annotations

import os
import re
from dataclasses import dataclass

LINE_RE = re.compile(r"^- (\d{4}-\d{2}-\d{2})\s*\|\s*(.+?)\s*\|\s*(.+)$")

# Bundled snapshot: experience points harvested from preserved upstream
# repositories (all permissively licensed, external lineage).
BUNDLED_ENTRIES: tuple[dict, ...] = (
    {
        "date": "2026-11-29",
        "source": "EasyExcel deep-read (upstream tanbopiao/easyexcel, Apache-2.0)",
        "experience": (
            "Company-led open-source projects stall when core authors leave "
            "('people leave, line breaks'): maintenance mode -> archived "
            "read-only, existing users left holding the bag; the successor "
            "FastExcel started a new organization (later Apache Fesod) while "
            "the original repo history froze. The first dependency-governance "
            "risk is maintainer concentration, not star count."
        ),
        "lineage": "external",
        "tags": ["maintenance", "bus-factor", "dependency-governance"],
    },
    {
        "date": "2026-11-29",
        "source": "EasyExcel deep-read (upstream tanbopiao/easyexcel, Apache-2.0)",
        "experience": (
            "Streaming core + thick API layer: the hard parts (SAX, temp "
            "files, cache selection) are done by the framework, the easy "
            "parts (annotations, callbacks) are left to users; caching, "
            "conversion and hooks are all interfaced -- the 'complex bottom, "
            "simple usage' adoption pattern for tool libraries."
        ),
        "lineage": "external",
        "tags": ["api-design", "streaming", "library-paradigm"],
    },
    {
        "date": "2026-11-30",
        "source": "WePY deep-read (preserved Tencent WePY snapshot 2.1.0, MIT)",
        "experience": (
            "Catch-up cost of cross-platform abstraction: porting Vue 2 "
            "reactivity wholesale into a mini-program runtime (Dep/Watcher/"
            "batch scheduling/array interception cloned piece by piece) also "
            "carries over the original boundaries (defineProperty cannot "
            "detect property addition/deletion and index assignment) -- "
            "porting fidelity is boundary fidelity, and the abstraction "
            "layer's debt is paid by its users."
        ),
        "lineage": "external",
        "tags": ["cross-platform", "reactivity", "porting-debt"],
    },
    {
        "date": "2026-11-30",
        "source": "WePY deep-read (preserved Tencent WePY snapshot 2.1.0, MIT)",
        "experience": (
            "Multi-platform adaptation pattern: one patch assembly pipeline "
            "(patchMixins->Props->Methods->Data->Lifecycle) shared, each "
            "platform mounts its own near-identical core (weapp/ant); array "
            "interception is finer than Vue 2 upstream -- after every "
            "mutation it calls delInvalidPaths to purge stale observation "
            "paths, preventing dirty-path residue."
        ),
        "lineage": "external",
        "tags": ["multi-platform", "patch-pipeline", "cache-invalidation"],
    },
)


@dataclass(frozen=True)
class Entry:
    date: str
    source: str
    experience: str
    lineage: str  # "external" (gui-wai) or "internal" (gui-nei)
    tags: tuple[str, ...]


def parse_ledger(text: str, lineage: str = "external") -> list[Entry]:
    """Parse ledger lines in ``date | source | experience`` format."""
    entries: list[Entry] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line.startswith("- "):
            continue
        m = LINE_RE.match(line)
        if not m:
            continue
        date, source, experience = m.group(1), m.group(2), m.group(3)
        entries.append(
            Entry(date=date, source=source, experience=experience,
                  lineage=lineage, tags=())
        )
    return entries


def load_entries() -> list[Entry]:
    """Load bundled entries plus any external ledger file (env override)."""
    entries = [
        Entry(date=e["date"], source=e["source"], experience=e["experience"],
              lineage=e["lineage"], tags=tuple(e.get("tags", ())))
        for e in BUNDLED_ENTRIES
    ]
    path = os.environ.get("EXP_MCP_LEDGER_PATH", "").strip()
    if path and os.path.isfile(path):
        with open(path, "r", encoding="utf-8") as fh:
            entries.extend(parse_ledger(fh.read()))
    entries.sort(key=lambda e: e.date, reverse=True)
    return entries


def search(entries: list[Entry], keyword: str, include_internal: bool = False) -> list[Entry]:
    """Case-insensitive keyword search across date/source/experience/tags."""
    kw = keyword.strip().lower()
    if not kw:
        return []
    hits = []
    for e in entries:
        if e.lineage == "internal" and not include_internal:
            continue
        haystack = " ".join([e.date, e.source, e.experience, *e.tags]).lower()
        if kw in haystack:
            hits.append(e)
    return hits
