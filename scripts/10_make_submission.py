"""Build the course deliverable Team_<N>.zip:
  Solution.csv, Project_Document.docx (from REPORT.md), REPORT.md, README.md, code, demo, results summaries,
  MODELS.txt (public link to the final checkpoints).
  python scripts/10_make_submission.py --team 7 --solution submissions/sub_lstm_beam8.csv --models_link https://...
"""
import argparse
import re
import zipfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt

ROOT = Path(__file__).resolve().parents[1]
INLINE = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\[[^\]]+\]\([^)]+\)|\*[^*\s][^*]*\*)")


def add_inline(par, text):
    for part in INLINE.split(text):
        if not part:
            continue
        if part.startswith("**"):
            par.add_run(part[2:-2]).bold = True
        elif part.startswith("`"):
            r = par.add_run(part[1:-1])
            r.font.name = "Consolas"
        elif part.startswith("["):
            par.add_run(re.match(r"\[([^\]]+)\]", part).group(1))
        elif part.startswith("*"):
            par.add_run(part[1:-1]).italic = True
        else:
            par.add_run(part)


def md_to_docx(md_path, out_path):
    doc = Document()
    doc.styles["Normal"].font.size = Pt(10.5)
    lines = Path(md_path).read_text(encoding="utf-8").splitlines()
    i, para = 0, []

    def flush():
        if para:
            add_inline(doc.add_paragraph(), " ".join(s.strip() for s in para))
            para.clear()

    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```"):
            flush()
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                p = doc.add_paragraph()
                r = p.add_run(lines[i])
                r.font.name, r.font.size = "Consolas", Pt(8.5)
                p.paragraph_format.space_after = Pt(0)
                i += 1
        elif ln.startswith("#"):
            flush()
            lvl = len(ln) - len(ln.lstrip("#"))
            h = doc.add_heading(level=min(lvl - 1, 3) if lvl > 1 else 0)
            add_inline(h, ln.lstrip("#").strip())
        elif ln.strip().startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells if c):
                    rows.append(cells)
                i += 1
            i -= 1
            t = doc.add_table(rows=len(rows), cols=max(map(len, rows)))
            t.style = "Table Grid"
            for r, cells in enumerate(rows):
                for c, txt in enumerate(cells):
                    p = t.cell(r, c).paragraphs[0]
                    add_inline(p, txt)
                    for run in p.runs:
                        run.font.size = Pt(9)
                        if r == 0:
                            run.bold = True
            doc.add_paragraph()
        elif re.match(r"\s*([-*]|\d+\.)\s", ln):
            flush()
            indent = len(ln) - len(ln.lstrip())
            numbered = bool(re.match(r"\s*\d+\.", ln))
            text = re.sub(r"^\s*([-*]|\d+\.)\s+", "", ln)
            while i + 1 < len(lines) and lines[i + 1].startswith(" " * (indent + 2)) and \
                    not re.match(r"\s*([-*]|\d+\.)\s", lines[i + 1]) and lines[i + 1].strip():
                i += 1
                text += " " + lines[i].strip()
            style = "List Number" if numbered else "List Bullet"
            if indent >= 2:
                style += " 2"
            add_inline(doc.add_paragraph(style=style), text)
        elif ln.strip() in ("", "---"):
            flush()
        else:
            para.append(ln)
        i += 1
    flush()
    doc.save(out_path)


ap = argparse.ArgumentParser()
ap.add_argument("--team", required=True)
ap.add_argument("--solution", required=True, help="the Kaggle submission CSV to include as Solution.csv")
ap.add_argument("--models_link", default="", help="public link to the final checkpoints")
ap.add_argument("--out_dir", default=str(ROOT))
a = ap.parse_args()

docx_path = ROOT / "Project_Document.docx"
md_to_docx(ROOT / "REPORT.md", docx_path)
left = re.findall(r"⟨[^⟩]+⟩", (ROOT / "REPORT.md").read_text(encoding="utf-8"))
if left:
    print("WARNING: placeholders still in REPORT.md:", sorted(set(left)))

zpath = Path(a.out_dir) / f"Team_{a.team}.zip"
with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(a.solution, "Solution.csv")
    z.write(docx_path, "Project_Document.docx")
    for f in ["REPORT.md", "README.md", "app.py", "requirements.txt"]:
        z.write(ROOT / f, f)
    for d in ["franco2egy", "scripts", "kaggle", "tests"]:
        for f in sorted((ROOT / d).rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts:
                z.write(f, f.relative_to(ROOT).as_posix())
    for f in sorted((ROOT / "results").glob("*")):
        if f.suffix in (".md", ".json") and f.stat().st_size < 2_000_000:
            z.write(f, f.relative_to(ROOT).as_posix())
    z.writestr("MODELS.txt", "Final model checkpoints (public):\n" + (a.models_link or "<add link>") + "\n\n"
               "best_model.pt  - LSTM (char+word features), final single model\n"
               "tr_more_a.pt   - Transformer (used to rescore the LSTM's beam candidates)\n"
               "ctc_up2.pt / ctc_up3.pt - CTC models\n"
               "Put them in checkpoints/ and see README.md.\n")
print(f"wrote {zpath} ({zpath.stat().st_size / 1e6:.1f} MB) and {docx_path}")
