#!/usr/bin/env python3
"""Build PDF descriptions of the CLIF data model specification.

Sources (all inside this repository):
  * ddl/<version>/*.sql                 column names, types, definitions,
                                        permissible values
  * mCIDE/**.csv                        standardized vocabularies linked from
                                        the DDL "permissible" text
  * specification/<version>/tables.yaml maturity tiers and points of contact
  * specification/<version>/overview.md introductory text
  * specification/<version>/tables/*.md per-table description, notes, example

Usage:
  python specification/build_spec_pdf.py --version 3.0 --tier beta
  python specification/build_spec_pdf.py --version 3.0 --tier beta --check

--check validates the inputs (every table in the tier exists in the DDL,
linked mCIDE files exist, example columns and category values match the
DDL and mCIDE) without writing a PDF; it exits 1 on any problem.

Requires: reportlab, pyyaml (see specification/requirements.txt).
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import html
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

import yaml
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    CondPageBreak,
    Frame,
    KeepTogether,
    ListFlowable,
    ListItem,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

REPO = Path(__file__).resolve().parent.parent
GITHUB_BLOB = "https://github.com/Common-Longitudinal-ICU-data-Format/CLIF/blob/main/"

# ----------------------------------------------------------------------------
# Visual style
# ----------------------------------------------------------------------------
BRAND = colors.HexColor("#7A1F2B")  # CLIF burgundy
INK = colors.HexColor("#1F2328")
MUTED = colors.HexColor("#59636E")
RULE = colors.HexColor("#D0D7DE")
HEAD_BG = colors.HexColor("#F3EDEE")
ZEBRA = colors.HexColor("#FAFAFB")
CODE_BG = "#F2F2F4"
TIER_COLORS = {
    "beta": colors.HexColor("#B7791F"),
    "alpha": colors.HexColor("#2B6CB0"),
    "concept": colors.HexColor("#6B46C1"),
    "stable": colors.HexColor("#2F855A"),
}

PAGE_W, PAGE_H = letter
MARGIN = 0.75 * inch
CONTENT_W = PAGE_W - 2 * MARGIN

_ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=_ss["BodyText"], fontName="Helvetica",
                      fontSize=9.5, leading=13, textColor=INK, spaceAfter=5)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=8, leading=10.2, spaceAfter=0)
TINY = ParagraphStyle("tiny", parent=BODY, fontSize=7, leading=8.6, spaceAfter=0)
CELL = ParagraphStyle("cell", parent=SMALL)
CELL_HEAD = ParagraphStyle("cellhead", parent=SMALL, fontName="Helvetica-Bold")
H1 = ParagraphStyle("h1", parent=BODY, fontName="Helvetica-Bold", fontSize=20,
                    leading=24, textColor=BRAND, spaceBefore=0, spaceAfter=4)
H2 = ParagraphStyle("h2", parent=BODY, fontName="Helvetica-Bold", fontSize=12.5,
                    leading=16, textColor=INK, spaceBefore=12, spaceAfter=5, keepWithNext=1)
H3 = ParagraphStyle("h3", parent=BODY, fontName="Helvetica-Bold", fontSize=10.5,
                    leading=14, textColor=INK, spaceBefore=8, spaceAfter=3, keepWithNext=1)
CODE = ParagraphStyle("code", parent=BODY, fontName="Courier", fontSize=8.5, leading=11,
                      backColor=colors.HexColor(CODE_BG), borderPadding=(4, 6, 4, 6),
                      leftIndent=6, rightIndent=6, spaceBefore=4, spaceAfter=8)
META = ParagraphStyle("meta", parent=BODY, fontSize=9, textColor=MUTED, spaceAfter=8)
TOC_L0 = ParagraphStyle("toc0", parent=BODY, fontName="Helvetica-Bold", fontSize=10,
                        leftIndent=0, firstLineIndent=0, spaceBefore=4, spaceAfter=0)
TOC_L1 = ParagraphStyle("toc1", parent=BODY, fontSize=9.5, leftIndent=14,
                        firstLineIndent=0, spaceBefore=0, spaceAfter=0)


# ----------------------------------------------------------------------------
# Inputs
# ----------------------------------------------------------------------------
@dataclass
class Column:
    name: str
    dtype: str
    description: str
    permissible: str


@dataclass
class TableDef:
    name: str
    columns: list[Column]
    foreign_keys: list[tuple[str, str, str]] = field(default_factory=list)


def parse_ddl(path: Path) -> dict[str, TableDef]:
    text = path.read_text(encoding="utf-8")
    tables: dict[str, TableDef] = {}
    for m in re.finditer(r"CREATE TABLE\s+(\w+)\s*\((.*?)\n\);", text, re.S):
        tdef = TableDef(m.group(1), [])
        for line in m.group(2).split("\n"):
            cm = re.match(r"\s*(\w+)\s+([A-Z]+(?:\(\d+(?:,\d+)?\))?)\s+COMMENT\s+'(.*)',?\s*$", line)
            fk = re.match(r"\s*FOREIGN KEY\s*\((\w+)\)\s*REFERENCES\s+(\w+)\((\w+)\)", line)
            if cm:
                meta = json.loads(cm.group(3).replace("''", "'"))
                tdef.columns.append(Column(cm.group(1), cm.group(2), meta.get("description", ""),
                                           meta.get("permissible", "")))
            elif fk:
                tdef.foreign_keys.append((fk.group(1), fk.group(2), fk.group(3)))
        tables[tdef.name] = tdef
    return tables


def mcide_links(text: str) -> list[tuple[str, Path]]:
    """Return (link text, repo path) for every mCIDE CSV linked in text."""
    out = []
    for label, url in re.findall(r"\[([^\]]+)\]\((https?://github\.com/[^)]+?\.csv)\)", text):
        rel = re.sub(r"^https?://github\.com/[^/]+/CLIF/blob/[^/]+/", "", url, flags=re.I)
        out.append((label, REPO / rel))
    return out


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        rows = [{k.strip(): (v or "").strip() for k, v in r.items() if k} for r in reader]
        return [h.strip() for h in reader.fieldnames or []], rows


def read_table_content(path: Path) -> tuple[dict, dict[str, str]]:
    """Split a table markdown file into front matter and '## ' sections."""
    text = path.read_text(encoding="utf-8")
    meta: dict = {}
    fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if fm:
        meta = yaml.safe_load(fm.group(1)) or {}
        text = text[fm.end():]
    sections: dict[str, str] = {}
    current = None
    for line in text.split("\n"):
        hm = re.match(r"^## (.+?)\s*$", line)
        if hm:
            current = hm.group(1).strip()
            sections[current] = ""
        elif current is not None:
            sections[current] += line + "\n"
    return meta, {k: v.strip() for k, v in sections.items()}


# ----------------------------------------------------------------------------
# Markdown subset -> reportlab flowables
# ----------------------------------------------------------------------------
# Unicode super/subscripts are missing from the built-in PDF fonts.
_SUPER = {"\u207b": "-", "\u207a": "+", "\u00b2": "2", "\u00b3": "3"}
_SUB = {chr(0x2080 + i): str(i) for i in range(10)}


def _anchor(href: str) -> str:
    """Map website-style in-page anchors (#medication-admin-continuous) to ours."""
    if href.startswith("#") and not href.startswith("#t-"):
        return "#t-" + href[1:].replace("-", "_")
    return href


def inline(md: str) -> str:
    """Convert inline markdown (code, bold, italic, links) to reportlab markup."""
    md = md.replace("\\>", ">").replace("\\<", "<").replace("\\*", "\x00STAR\x00").replace("\\_", "_")
    codes: list[str] = []

    def stash(m):
        codes.append(f'<font face="Courier" backColor="{CODE_BG}">{html.escape(m.group(1), quote=False)}</font>')
        return f"\x01{len(codes) - 1}\x01"

    s = re.sub(r"`([^`]*)`", stash, md)
    s = re.sub(r"\\([#\[\]().+!_-])", r"\1", s)   # drop markdown backslash-escapes
    s = html.escape(s, quote=False)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)",
               lambda m: f'<a href="{_anchor(m.group(2))}" color="#7A1F2B"><u>{m.group(1)}</u></a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", s)
    for k, v in _SUPER.items():
        s = s.replace(k, f"<super>{v}</super>")
    for k, v in _SUB.items():
        s = s.replace(k, f"<sub>{v}</sub>")
    s = re.sub(r"\x01(\d+)\x01", lambda m: codes[int(m.group(1))], s)
    return s.replace("\x00STAR\x00", "*")


def _split_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", line)]


def grid_table(header: list[str], rows: list[list[str]], col_widths=None, style=CELL,
               head_style=CELL_HEAD, markup=True, repeat=1) -> Table:
    def cell(text, st):
        return Paragraph(inline(text) if markup else html.escape(text, quote=False), st)

    data = [[cell(h, head_style) for h in header]]
    data += [[cell(c, style) for c in r] for r in rows]
    t = Table(data, colWidths=col_widths, repeatRows=repeat, hAlign="LEFT")
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), HEAD_BG),
        ("LINEBELOW", (0, 0), (-1, 0), 0.8, BRAND),
        ("LINEBELOW", (0, 1), (-1, -1), 0.25, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]
    for i in range(2, len(data), 2):
        cmds.append(("BACKGROUND", (0, i), (-1, i), ZEBRA))
    t.setStyle(TableStyle(cmds))
    return t


def auto_widths(header: list[str], rows: list[list[str]], total: float, char_w: float = 4.4) -> list[float]:
    """Column widths: at least the header's width where it fits, the rest
    shared in proportion to (capped) content length."""
    lens = []
    for i, h in enumerate(header):
        vals = [len(h)] + [len(r[i]) if i < len(r) else 0 for r in rows]
        lens.append(min(max(vals), 40) + 3)
    mins = [len(h) * char_w + 9 for h in header]
    if sum(mins) >= total:
        s = sum(lens)
        return [total * x / s for x in lens]
    widths = list(mins)
    spare = total - sum(mins)
    want = [max(lens[i] * char_w + 9 - mins[i], 0) for i in range(len(header))]
    tw = sum(want) or 1
    return [widths[i] + spare * want[i] / tw for i in range(len(header))]


def example_table(header: list[str], rows: list[list[str]]) -> Table:
    """Render an example; transpose wide examples so each record is a column."""
    if len(header) <= 8:
        return grid_table(header, rows, auto_widths(header, rows, CONTENT_W), style=TINY,
                          head_style=ParagraphStyle("th", parent=TINY, fontName="Helvetica-Bold"),
                          markup=False)
    # Transposed: field | record 1 | record 2 ...
    per_page = 4
    blocks = []
    for start in range(0, len(rows), per_page):
        chunk = rows[start:start + per_page]
        t_header = ["field"] + [f"row {start + i + 1}" for i in range(len(chunk))]
        t_rows = [[h] + [r[i] if i < len(r) else "" for r in chunk] for i, h in enumerate(header)]
        first = 1.7 * inch
        rest = (CONTENT_W - first) / max(len(chunk), 1)
        blocks.append(grid_table(t_header, t_rows, [first] + [rest] * len(chunk), style=TINY,
                                 head_style=ParagraphStyle("th", parent=TINY, fontName="Helvetica-Bold"),
                                 markup=False))
    if len(blocks) == 1:
        return blocks[0]
    outer = Table([[b] for b in blocks], hAlign="LEFT")
    outer.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    return outer


def parse_md_tables(md: str) -> list[tuple[list[str], list[list[str]]]]:
    out = []
    lines = md.split("\n")
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{2,}", lines[i + 1]):
            header = _split_row(lines[i])
            rows = []
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(_split_row(lines[i]))
                i += 1
            out.append((header, rows))
        else:
            i += 1
    return out


def md_to_flowables(md: str, examples: bool = False) -> list:
    """Render a markdown subset: ###, paragraphs, nested bullet/numbered lists,
    pipe tables, inline code/bold/italic/links."""
    flow: list = []
    lines = md.split("\n")
    i = 0
    para: list[str] = []

    def flush_para():
        if para:
            flow.append(Paragraph(inline(" ".join(s.strip() for s in para)), BODY))
            para.clear()

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            flush_para()
            i += 1
            continue
        if line.startswith("    ") and not para:
            # indented code block
            flush_para()
            block = []
            while i < len(lines) and (lines[i].startswith("    ") or not lines[i].strip()):
                block.append(lines[i][4:])
                i += 1
            while block and not block[-1].strip():
                block.pop()
            flow.append(Paragraph("<br/>".join(html.escape(b, quote=False) for b in block), CODE))
            continue
        if stripped.startswith("### "):
            flush_para()
            flow.append(Paragraph(inline(stripped[4:]), H3))
            i += 1
            continue
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{2,}", lines[i + 1]):
            flush_para()
            header = _split_row(lines[i])
            rows = []
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(_split_row(lines[i]))
                i += 1
            if examples:
                flow.append(example_table(header, rows))
            else:
                flow.append(grid_table(header, rows, auto_widths(header, rows, CONTENT_W)))
            flow.append(Spacer(1, 6))
            continue
        if re.match(r"^\s*([-*+]|\d+\.)\s+", line):
            flush_para()
            block = []
            while i < len(lines) and (re.match(r"^\s*([-*+]|\d+\.)\s+", lines[i]) or
                                      (lines[i].startswith("  ") and lines[i].strip())):
                block.append(lines[i])
                i += 1
            flow.append(_list_flowable(block))
            continue
        para.append(line)
        i += 1
    flush_para()
    return flow


def _list_flowable(block: list[str], base_indent: int | None = None) -> ListFlowable:
    items: list[tuple[str, list[str]]] = []
    if base_indent is None:
        base_indent = len(block[0]) - len(block[0].lstrip())
    numbered = bool(re.match(r"^\s*\d+\.", block[0]))
    for line in block:
        indent = len(line) - len(line.lstrip())
        m = re.match(r"^\s*([-*+]|\d+\.)\s+(.*)$", line)
        if m and indent <= base_indent + 1:
            items.append((m.group(2), []))
        elif items:
            items[-1][1].append(line)
    list_items = []
    for text, children in items:
        parts = [Paragraph(inline(text), ParagraphStyle("li", parent=BODY, spaceAfter=2))]
        child_items = [c for c in children if re.match(r"^\s*([-*+]|\d+\.)\s+", c)]
        cont = [c for c in children if c not in child_items and not re.match(r"^\s*([-*+]|\d+\.)\s+", c)]
        if cont and not child_items:
            parts[0] = Paragraph(inline(text + " " + " ".join(c.strip() for c in cont)),
                                 ParagraphStyle("li", parent=BODY, spaceAfter=2))
        if child_items:
            ci = len(child_items[0]) - len(child_items[0].lstrip())
            parts.append(_list_flowable([c for c in children if c.strip()], ci))
        list_items.append(ListItem(parts, leftIndent=14))
    return ListFlowable(list_items, bulletType="1" if numbered else "bullet", start="1" if numbered else "•",
                        bulletFontSize=8 if not numbered else 9, leftIndent=14, bulletOffsetY=0)


# ----------------------------------------------------------------------------
# mCIDE vocabulary rendering
# ----------------------------------------------------------------------------
SMALL_VOCAB = 60          # at or below: show descriptions
EXCLUDE_COLS = re.compile(r"(_examples$|^example|^notes$|^NIH CDE Category$)", re.I)
STRUCT_COLS = re.compile(r"(unit|units|_group|lab_order_category|lab_specimen_category)$")


def vocab_flowables(path: Path, governed: list[str]) -> list:
    header, rows = read_csv(path)
    key = header[0]
    rel = path.relative_to(REPO).as_posix()
    keep = [key] + [h for h in header[1:] if not EXCLUDE_COLS.search(h) and
                    (STRUCT_COLS.search(h) or (h == "description" and len(rows) <= SMALL_VOCAB))]
    uniq_keys = list(dict.fromkeys(r[key] for r in rows if r.get(key)))
    title = (f'<b>{html.escape(rel.split("/")[-1])}</b> '
             f'<font color="#59636E">({len(uniq_keys)} values; governs '
             f'{", ".join(f"<font face=Courier>{g}</font>" for g in governed)})</font>')
    flow: list = [Paragraph(title, ParagraphStyle("vt", parent=SMALL, spaceBefore=6, spaceAfter=3))]
    if len(keep) == 1:
        # compact multi-column value list
        ncols = 4 if max(len(k) for k in uniq_keys) < 34 else 3
        per = -(-len(uniq_keys) // ncols)
        cols = [uniq_keys[i * per:(i + 1) * per] for i in range(ncols)]
        data = [[Paragraph(f'<font face="Courier">{html.escape(cols[c][r])}</font>' if r < len(cols[c]) else "", TINY)
                 for c in range(ncols)] for r in range(per)]
        t = Table(data, colWidths=[CONTENT_W / ncols] * ncols, hAlign="LEFT", repeatRows=0)
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                               ("LEFTPADDING", (0, 0), (-1, -1), 3),
                               ("TOPPADDING", (0, 0), (-1, -1), 0.6),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 0.6),
                               ("LINEABOVE", (0, 0), (-1, 0), 0.6, BRAND),
                               ("LINEBELOW", (0, -1), (-1, -1), 0.4, RULE)]))
        flow.append(t)
    else:
        trows = [[f"`{r[key]}`"] + [r.get(h, "") for h in keep[1:]] for r in rows]
        if "description" in keep:
            others = len(keep) - 2
            kw = 1.7 * inch
            ow = 1.1 * inch
            widths = [kw] + [ow if h != "description" else CONTENT_W - kw - ow * others for h in keep[1:]]
        else:
            widths = auto_widths(keep, trows, CONTENT_W)
        flow.append(grid_table(keep, trows, widths, style=TINY,
                               head_style=ParagraphStyle("th", parent=TINY, fontName="Helvetica-Bold")))
    flow.append(Paragraph(f'Source: <a href="{GITHUB_BLOB}{rel}" color="#7A1F2B"><u>{rel}</u></a>',
                          ParagraphStyle("src", parent=TINY, textColor=MUTED, spaceBefore=2, spaceAfter=4)))
    return flow


# ----------------------------------------------------------------------------
# Validation
# ----------------------------------------------------------------------------
def validate(version_dir: Path, registry: dict, tier: str, ddl: dict[str, TableDef]) -> list[str]:
    problems = []
    for tname in registry["tiers"][tier]["tables"]:
        if tname not in ddl:
            problems.append(f"{tname}: not found in DDL")
            continue
        tdef = ddl[tname]
        vocab_by_col: dict[str, set[str]] = {}
        # unit column -> (category column, {category value: permitted units})
        units_by_cat: dict[str, tuple[str, dict[str, set[str]]]] = {}
        for col in tdef.columns:
            for _, p in mcide_links(col.permissible):
                if not p.exists():
                    problems.append(f"{tname}.{col.name}: linked mCIDE file missing: {p.relative_to(REPO)}")
                    continue
                header, rows = read_csv(p)
                if col.name in header:
                    src = col.name
                elif col.name + "s" in header:          # e.g. volume_infusion_rate_units
                    src = col.name + "s"
                elif col.name.endswith("_category"):
                    src = header[0]
                else:
                    continue
                is_unit = "unit" in col.name
                # Category cells may list several permitted values slash-delimited;
                # unit cells contain "/" as part of the unit itself.
                sep = r";" if is_unit else r"[/;]"
                vals = set()
                for r in rows:
                    cell = {v.strip() for v in re.split(sep, r.get(src, "")) if v.strip()}
                    vals |= cell
                    if is_unit and src != header[0]:
                        cat_map = units_by_cat.setdefault(col.name, (header[0], {}))[1]
                        cat_map.setdefault(r[header[0]], set()).update(cell)
                vocab_by_col.setdefault(col.name, set()).update(vals)
        content = version_dir / "tables" / f"{tname}.md"
        if not content.exists():
            problems.append(f"{tname}: missing content file {content.relative_to(REPO)}")
            continue
        _, sections = read_table_content(content)
        if "Description" not in sections:
            problems.append(f"{tname}: content has no '## Description' section")
        colnames = [c.name for c in tdef.columns]
        for header, rows in parse_md_tables(sections.get("Example", "")):
            unknown = [h for h in header if h not in colnames]
            if unknown:
                problems.append(f"{tname}: example columns not in DDL: {unknown}")
            missing = [c for c in colnames if c not in header]
            if missing:
                problems.append(f"{tname}: DDL columns missing from example: {missing}")
            def weightless(u: str) -> str:
                # The kg-adjusted or weight-naive form of a listed unit is accepted.
                return u.replace("/kg/", "/")

            for r in rows:
                rec = dict(zip(header, r))
                for h, v in rec.items():
                    if not v or v in ("NA", "NULL") or h not in vocab_by_col:
                        continue
                    if h in units_by_cat:
                        cat_col, cat_map = units_by_cat[h]
                        allowed = cat_map.get(rec.get(cat_col, ""))
                        if allowed is not None:
                            if weightless(v) not in {weightless(a) for a in allowed}:
                                problems.append(f"{tname}: example {cat_col}={rec[cat_col]!r} uses "
                                                f"{h}={v!r}; mCIDE lists {sorted(allowed)}")
                            continue
                        if weightless(v) not in {weightless(a) for a in vocab_by_col[h]}:
                            problems.append(f"{tname}: example value {h}={v!r} not in mCIDE")
                    elif v not in vocab_by_col[h]:
                        problems.append(f"{tname}: example value {h}={v!r} not in mCIDE")
    return problems


# ----------------------------------------------------------------------------
# Document assembly
# ----------------------------------------------------------------------------
class SpecDoc(BaseDocTemplate):
    def __init__(self, filename, title, footer_left, **kw):
        super().__init__(filename, pagesize=letter, leftMargin=MARGIN, rightMargin=MARGIN,
                         topMargin=MARGIN, bottomMargin=MARGIN, title=title,
                         author="CLIF Consortium", subject=title, creator="specification/build_spec_pdf.py",
                         **kw)
        self.footer_left = footer_left
        self.current_table = ""
        frame = Frame(MARGIN, MARGIN, CONTENT_W, PAGE_H - 2 * MARGIN, id="body",
                      leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([PageTemplate("cover", [frame], onPage=self._cover),
                               PageTemplate("body", [frame], onPageEnd=self._decorate)])

    def _cover(self, canv, doc):
        canv.saveState()
        canv.setFillColor(BRAND)
        canv.rect(0, PAGE_H - 0.35 * inch, PAGE_W, 0.35 * inch, stroke=0, fill=1)
        canv.restoreState()

    def _decorate(self, canv, doc):
        canv.saveState()
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.5)
        canv.line(MARGIN, PAGE_H - MARGIN + 14, PAGE_W - MARGIN, PAGE_H - MARGIN + 14)
        canv.line(MARGIN, MARGIN - 16, PAGE_W - MARGIN, MARGIN - 16)
        canv.setFont("Helvetica", 7.5)
        canv.setFillColor(MUTED)
        canv.drawString(MARGIN, PAGE_H - MARGIN + 18, self.title)
        if self.current_table:
            canv.drawRightString(PAGE_W - MARGIN, PAGE_H - MARGIN + 18, self.current_table)
        canv.drawString(MARGIN, MARGIN - 26, self.footer_left)
        canv.drawRightString(PAGE_W - MARGIN, MARGIN - 26, f"Page {doc.page}")
        canv.restoreState()

    def beforeDocument(self):
        self.current_table = ""

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            key = getattr(flowable, "_toc", None)
            if key:
                level, text, anchor = key
                self.notify("TOCEntry", (level, text, self.page, anchor))
            tname = getattr(flowable, "_table_name", None)
            if tname is not None:
                self.current_table = tname


def notice_box(md: str, tier: str) -> Table:
    """A bordered call-out holding a short markdown notice."""
    color = TIER_COLORS.get(tier, BRAND)
    inner = md_to_flowables(md)
    t = Table([[inner]], colWidths=[CONTENT_W], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 0.8, color),
        ("LINEBEFORE", (0, 0), (0, -1), 4, color),
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F7F9FC")),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def heading(text: str, style, level: int | None, anchor: str, table_name: str | None = None):
    p = Paragraph(f'<a name="{anchor}"/>{text}', style)
    if level is not None:
        p._toc = (level, re.sub(r"<[^>]+>", "", text), anchor)
    if table_name is not None:
        p._table_name = table_name
    return p


def tier_badge(tier: str, label: str) -> str:
    c = TIER_COLORS.get(tier, MUTED).hexval().replace("0x", "#")
    return f'<font color="{c}"><b>{label.upper()}</b></font>'


def column_table(tdef: TableDef) -> Table:
    header = ["Column", "Type", "Description", "Permissible values"]
    rows = []
    for c in tdef.columns:
        perm = c.permissible
        for label, p in mcide_links(perm):
            rel = p.relative_to(REPO).as_posix() if p.is_relative_to(REPO) else str(p)
            perm = re.sub(r"\[" + re.escape(label) + r"\]\([^)]+\)",
                          f"mCIDE: [{rel.split('/')[-1]}]({GITHUB_BLOB}{rel})", perm)
        rows.append([f"**{c.name}**", c.dtype, c.description, perm])
    widths = [1.55 * inch, 0.72 * inch, 2.75 * inch, CONTENT_W - 5.02 * inch]
    return grid_table(header, rows, widths)


def id_links(tname: str, tdef: TableDef, all_tables: dict[str, TableDef]) -> str:
    """Describe how a table joins to the rest of the model via *_id columns."""
    owners = {"patient_id": "patient", "hospitalization_id": "hospitalization",
              "organism_id": "microbiology_culture", "med_order_id": "medication_orders",
              "model_id": "model_registry"}
    parts = []
    for c in tdef.columns:
        if c.name in owners and owners[c.name] != tname and owners[c.name] in all_tables:
            parts.append(f"`{c.name}` → `{owners[c.name]}`")
    return ", ".join(parts)


def build(version: str, tier: str, out: Path | None, check_only: bool) -> int:
    version_dir = REPO / "specification" / version
    registry = yaml.safe_load((version_dir / "tables.yaml").read_text(encoding="utf-8"))
    ddl = parse_ddl(REPO / registry["ddl"])
    if tier not in registry["tiers"]:
        print(f"Unknown tier {tier!r}; choose from {', '.join(registry['tiers'])}.", file=sys.stderr)
        return 2
    tier_info = registry["tiers"][tier]
    if not tier_info.get("pdf", True):
        print(f"No specification PDF is built for {tier} tables: {tier_info.get('no_pdf_reason', '').strip()}",
              file=sys.stderr)
        return 2

    problems = validate(version_dir, registry, tier, ddl)
    for p in problems:
        print(f"WARNING: {p}", file=sys.stderr)
    if check_only:
        print(f"{len(problems)} problem(s) found." if problems else "OK: inputs are consistent.")
        return 1 if problems else 0

    out = out or version_dir / f"CLIF_{version}_{tier}_tables.pdf"
    title = tier_info.get("running_title", f"CLIF {version} Specification: {tier_info['label']} Tables")
    cover_title = tier_info.get("title", f"CLIF {version} Data Model Specification")
    cover_subtitle = tier_info.get("subtitle", f"{tier_info['label']} Tables")
    notice = (tier_info.get("notice") or "").strip()
    today = dt.date.today().isoformat()
    doc = SpecDoc(str(out), title, f"CLIF {version}  |  generated {today} from the CLIF repository")

    story: list = []
    # ---- Cover
    story += [
        Spacer(1, 1.6 * inch),
        Paragraph("Common Longitudinal ICU data Format", ParagraphStyle("k", parent=BODY, fontSize=12, textColor=MUTED)),
        Paragraph(cover_title, ParagraphStyle("t", parent=H1, fontSize=30, leading=36)),
        Paragraph(cover_subtitle, ParagraphStyle("t2", parent=H1, fontSize=22, leading=28, textColor=INK)),
        Spacer(1, 0.3 * inch),
        Paragraph(f"CLIF version {version}, released {registry['release_date']}", META),
        Paragraph(f"{len(tier_info['tables'])} tables at {tier_info['label'].lower()} maturity", META),
        Spacer(1, 0.25 * inch),
    ]
    if notice:
        story += [notice_box(notice, tier), Spacer(1, 0.2 * inch)]
    story += [
        Paragraph(f"<b>{tier_info['label']} maturity.</b> {tier_info['definition']}", BODY),
        Spacer(1, (1.2 if notice else 2.2) * inch),
        Paragraph(
            f"Generated {today} from the CLIF repository. Column definitions come from "
            f"<font face='Courier'>{registry['ddl']}</font>; permissible values from the mCIDE CSVs in "
            f"<font face='Courier'>mCIDE/</font>; table descriptions and notes from "
            f"<font face='Courier'>specification/{version}/tables/</font>. Online data dictionary: "
            f"<a href='{registry['data_dictionary_url']}' color='#7A1F2B'><u>{registry['data_dictionary_url']}</u></a>.",
            ParagraphStyle("c", parent=SMALL, textColor=MUTED)),
        NextPageTemplate("body"),
        PageBreak(),
    ]
    # ---- Contents
    toc = TableOfContents()
    toc.levelStyles = [TOC_L0, TOC_L1]
    toc.dotsMinLevel = 0
    story += [Paragraph("Contents", H1), Spacer(1, 6), toc, PageBreak()]

    # ---- Overview
    story.append(heading("Overview", H1, 0, "overview", table_name=""))
    if notice:
        story.append(heading(f"Status of {tier_info['label'].lower()} tables", H2, 1, "ov-status"))
        story.append(notice_box(notice, tier))
    overview = (version_dir / "overview.md").read_text(encoding="utf-8")
    for sec_title, body in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", overview, re.S | re.M):
        story.append(heading(inline(sec_title), H2, 1, "ov-" + re.sub(r"\W+", "-", sec_title.lower())))
        story += md_to_flowables(body)

    # Tables at this tier
    story.append(CondPageBreak(3 * inch))
    story.append(heading(f"{tier_info['label']} tables in CLIF {version}", H2, 1, "tier-list"))
    rows = []
    for tname, poc in tier_info["tables"].items():
        meta, sections = read_table_content(version_dir / "tables" / f"{tname}.md")
        desc = sections.get("Description", "").split("\n\n")[0]
        first = re.split(r"(?<!e\.g\.)(?<!i\.e\.)(?<=[.!?])\s+(?=[A-Z])", desc)[0] if desc else ""
        joins = id_links(tname, ddl[tname], ddl) or ("(top level)" if tname == "patient" else "none")
        rows.append([f"[**{tname}**](#t-{tname})", first, joins, poc or "TBD"])
    story.append(grid_table(["Table", "Purpose", "Joins via", "POC"], rows,
                            [1.65 * inch, 2.85 * inch, 1.35 * inch, CONTENT_W - 5.85 * inch]))
    for k, t in registry["tiers"].items():
        if k == tier:
            continue
        names = ", ".join(f"`{n}`" for n in t["tables"])
        if t.get("pdf", True):
            where = f"are documented in `CLIF_{version}_{k}_tables.pdf`"
        else:
            where = ("have no specification PDF because they are early drafts; see the online data dictionary"
                     if k == "concept" else "have no specification PDF")
        story.append(Spacer(1, 6))
        story.append(Paragraph(inline(f"**{t['label']} tables** ({names}) {where}."), SMALL))

    # ---- Per-table sections
    for tname, poc in tier_info["tables"].items():
        tdef = ddl[tname]
        meta, sections = read_table_content(version_dir / "tables" / f"{tname}.md")
        story.append(PageBreak())
        story.append(heading(f"{tname}", H1, 0, f"t-{tname}", table_name=tname))
        story.append(Paragraph(
            f"{tier_badge(tier, tier_info['label'])} &nbsp;&nbsp;|&nbsp;&nbsp; POC: {html.escape(poc) or 'TBD'}"
            f" &nbsp;&nbsp;|&nbsp;&nbsp; {len(tdef.columns)} columns", META))
        story.append(heading("Description", H2, None, f"t-{tname}-desc"))
        story += md_to_flowables(sections.get("Description", ""))
        links = id_links(tname, tdef, ddl)
        if links:
            story.append(Paragraph(f"<b>Joins to:</b> {inline(links)}", BODY))

        story.append(CondPageBreak(1.6 * inch))
        story.append(heading("Columns", H2, None, f"t-{tname}-cols"))
        story.append(column_table(tdef))

        for name in [s for s in sections if s not in ("Description", "Example")]:
            story.append(CondPageBreak(1.6 * inch))
            story.append(heading(inline(name), H2, None, f"t-{tname}-{re.sub(r'\W+', '-', name.lower())}"))
            story += md_to_flowables(sections[name])

        if sections.get("Example"):
            story.append(CondPageBreak(1.5 * inch))
            story.append(heading("Example", H2, None, f"t-{tname}-example"))
            story += md_to_flowables(sections["Example"], examples=True)

        # Vocabularies (one block per CSV, listing the columns it governs)
        vocab: dict[Path, list[str]] = {}
        for c in tdef.columns:
            for _, p in mcide_links(c.permissible):
                if p.exists():
                    vocab.setdefault(p, []).append(c.name)
        if vocab:
            story.append(CondPageBreak(1.5 * inch))
            story.append(heading("mCIDE permissible values", H2, None, f"t-{tname}-mcide"))
            for p, governed in vocab.items():
                story += vocab_flowables(p, governed)

    doc.multiBuild(story)
    print(f"Wrote {out.relative_to(REPO) if out.is_relative_to(REPO) else out}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--version", default="3.0")
    ap.add_argument("--tier", default="beta", help="maturity tier key in tables.yaml (beta, alpha, concept)")
    ap.add_argument("--out", type=Path, help="output PDF path (default: specification/<version>/CLIF_<version>_<tier>_tables.pdf)")
    ap.add_argument("--check", action="store_true", help="validate inputs only; exit 1 on problems")
    args = ap.parse_args()
    return build(args.version, args.tier, args.out, args.check)


if __name__ == "__main__":
    sys.exit(main())
