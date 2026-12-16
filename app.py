"""Demo: type one Franco/Arabizi sentence, see Egyptian Arabic script.
  Web UI : python app.py            (needs `pip install gradio`)
  CLI    : python app.py --cli "ana 3ayza aroo7 el gam3a"
  Ensemble (LSTM beam + Transformer rescoring): add --tr checkpoints/tr_more_a.pt [--lam 0.5]
"""
import argparse
from pathlib import Path

from franco2egy import config
from franco2egy.infer import load_bundle, transliterate
from franco2egy.rescore import combine, lstm_nbest, split_docs, tr_scores

ap = argparse.ArgumentParser()
ap.add_argument("--ckpt", default=str(config.CKPT_DIR / "best_model.pt"))
ap.add_argument("--cli", default=None, help="transliterate this sentence and exit")
ap.add_argument("--share", action="store_true")
ap.add_argument("--beam", type=int, default=4, help="beam size (1 = greedy)")
ap.add_argument("--tr", default=None, help="Transformer checkpoint: rescore the LSTM's beam candidates (ensemble)")
ap.add_argument("--lam", type=float, default=0.5, help="ensemble weight of the LSTM (1 = LSTM only)")
a = ap.parse_args()
for p in [a.ckpt] + ([a.tr] if a.tr else []):
    if not Path(p).exists():
        raise SystemExit(f"checkpoint not found: {p}")
bundle = load_bundle(a.ckpt)
tr_bundle = load_bundle(a.tr) if a.tr else None


def convert(text):
    if not text or not text.strip():
        return ""
    if tr_bundle is None:
        return transliterate(bundle, [text], beam=a.beam)[0]
    plans, pieces, slots = split_docs([text])
    cands = lstm_nbest(bundle, pieces, beam=max(a.beam, 2))
    return combine(plans, slots, cands, tr_scores(tr_bundle, pieces, cands), a.lam)[0]


if a.cli is not None:
    print(convert(a.cli))
else:
    import gradio as gr
    gr.Interface(fn=convert, inputs=gr.Textbox(label="Franco / Arabizi", lines=2),
                 outputs=gr.Textbox(label="Egyptian Arabic", rtl=True, lines=2),
                 title="Franco -> Egyptian Arabic",
                 examples=[["ana 3ayza aroo7 el gam3a"], ["enta 3amel eh?"], ["momken tes3edny?"]]
                 ).launch(share=a.share)
