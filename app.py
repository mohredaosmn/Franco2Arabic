"""Demo: type one Franco/Arabizi sentence, see Egyptian Arabic script.
  Web UI : python app.py            (needs `pip install gradio`)
  CLI    : python app.py --cli "ana 3ayza aroo7 el gam3a"
"""
import argparse
from pathlib import Path

from franco2egy import config
from franco2egy.infer import load_bundle, transliterate

ap = argparse.ArgumentParser()
ap.add_argument("--ckpt", default=str(config.CKPT_DIR / "lstm_more_avg.pt"))
ap.add_argument("--cli", default=None, help="transliterate this sentence and exit")
ap.add_argument("--share", action="store_true")
ap.add_argument("--beam", type=int, default=4, help="beam size (1 = greedy)")
a = ap.parse_args()
if not Path(a.ckpt).exists():
    raise SystemExit(f"checkpoint not found: {a.ckpt} (train + run scripts/05_compare_and_select.py first)")
bundle = load_bundle(a.ckpt)

def convert(text):
    return transliterate(bundle, [text], beam=a.beam)[0] if text and text.strip() else ""

if a.cli is not None:
    print(convert(a.cli))
else:
    import gradio as gr
    gr.Interface(fn=convert, inputs=gr.Textbox(label="Franco / Arabizi", lines=2),
                 outputs=gr.Textbox(label="Egyptian Arabic", rtl=True, lines=2),
                 title="Franco -> Egyptian Arabic",
                 examples=[["ana 3ayza aroo7 el gam3a"], ["enta 3amel eh?"], ["momken tes3edny?"]]
                 ).launch(share=a.share)
