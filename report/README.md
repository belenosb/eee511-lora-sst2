# Team 4 — EEE 511 Final Project Report (Fall 2026)

**Authors:** Bolivar Beleno, Sarvesh Kadam, Jacob Poland  
**Project:** Parameter-Efficient Fine-Tuning with LoRA: A RoBERTa-Base Study on SST-2 Sentiment Classification

## Files
- `Team4_Beleno_LoRA_SST2.tex` — IEEEtran LaTeX source (the editable report)
- `Team4_Beleno_LoRA_SST2.pdf` — compiled final report preview
- `figures/` — publication-ready PDF graphics (vector figures)
- `make_figures.py` — recreates the figures from recorded experimental values (optional)
- `REVIEW_NOTES.md` — rubric alignment, verified results, and remaining items to check

## Compile using Overleaf
1. In Overleaf, select **New Project → Upload Project** and upload the ZIP containing this README.
2. Select `Team4_Beleno_LoRA_SST2.tex` as the main document if Overleaf does not choose it automatically.
3. Use pdfLaTeX and press Recompile.
4. The submitted file must be a **PDF**, not the ZIP or `.tex`.

## Compile locally
With a TeX installation that includes `IEEEtran.cls`:

```bash
pdflatex Team4_Beleno_LoRA_SST2.tex
pdflatex Team4_Beleno_LoRA_SST2.tex
```

The report fits in 5 pages total (4 for the core report and 1 for the extra-credit extension); the assignment allows up to 5 + 1 pages.

## Scope and evidence
The numerical results were transcribed from completed project notebook outputs provided by the team. Independent rerunning of the trained checkpoints was not performed when building the LaTeX artifact. The example error overlap and majority vote were cross-checked arithmetically from the supplied analysis summaries.
