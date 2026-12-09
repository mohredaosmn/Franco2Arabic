"""Build the dev comparison table and select the best model by dev CER (never by hidden test)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import argparse
import json
import shutil

from franco2egy import config

ap = argparse.ArgumentParser()
ap.add_argument("--names", nargs="+", help="compare only these experiment names")
a = ap.parse_args()

if a.names:
    metric_paths = [config.RESULTS_DIR / f"{name}_dev_metrics.json" for name in a.names]
    missing = [p for p in metric_paths if not p.is_file()]
    if missing:
        raise SystemExit("Missing evaluation results: " + ", ".join(str(p) for p in missing))
else:
    metric_paths = sorted(config.RESULTS_DIR.glob("*_dev_metrics.json"))

rows = [json.loads(p.read_text(encoding="utf-8")) for p in metric_paths]
if not rows:
    raise SystemExit("No *_dev_metrics.json found. Run scripts/04_evaluate.py first.")
rows.sort(key=lambda r: r["CER"])
md = ["# Development-set comparison (own split of dataset.csv; NOT the hidden test)", "",
      "Headline columns are DOCUMENT level (whole dev documents, as the hidden test will be). Selection = lowest document-level CER.", "",
      "| experiment | model | features | CER | CER (no diacritics) | WER | exact match | segment CER | dev docs |", "|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    md.append(f"| {r['name']} | {r['cfg']['model']} | {r['cfg']['features']} | {r['CER']:.4f} | "
              f"{r['CER_no_diacritics']:.4f} | {r['WER']:.4f} | {r['exact_match']:.4f} | "
              f"{r['segment_level']['CER']:.4f} | {r['n_docs']} |")
best = rows[0]
md += ["", f"Selected (lowest dev CER): **{best['name']}**", ""]
(config.RESULTS_DIR / "comparison.md").write_text("\n".join(md), encoding="utf-8")
config.CKPT_DIR.mkdir(exist_ok=True)
shutil.copy(best["ckpt"], config.CKPT_DIR / "best_model.pt")
(config.RESULTS_DIR / "best_model.json").write_text(json.dumps(
    {"selected": best["name"], "criterion": "lowest development-set CER", "dev_CER": best["CER"],
     "dev_WER": best["WER"], "dev_exact_match": best["exact_match"]}, indent=2))
print("\n".join(md))
print("copied ->", config.CKPT_DIR / "best_model.pt")