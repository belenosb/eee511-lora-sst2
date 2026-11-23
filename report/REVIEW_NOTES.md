# Review and feedback — EEE 511 final report

## Submission requirements checked
- **IEEE publication format:** IEEEtran conference style, two columns, abstract, index terms, citations, figure captions, tables, numbered equations.
- **Page limit:** five pages total, with the extra-credit work on page five. Assignment allows five core pages plus one more for extra-credit work.
- **Authors:** Bolivar Beleno, Sarvesh Kadam, Jacob Poland.
- **Submission name:** `Team4_Beleno_LoRA_SST2.pdf` follows `Team#_LastName_KeyWords`.
- **Team uploads:** each person must submit the same PDF. Also submit a PowerPoint presentation; talk and Q&A together should total 20 minutes.
- **Due date:** December 9, 2026.

## Alignment to the rubric
1. **Problem definition (15%):** binary SST-2 sentiment; input/output; success criteria relative to baseline.
2. **Approach and rationale (25%):** LoRA equation, parameter derivation, architectural placement, adapters versus full FT.
3. **Improvement over literature limitations (25%):** prior full FT/adapter/prefix trade-offs; published benchmark versus local reproduction; fair interpretation, including classifier-head accounting.
4. **Complete results (25%):** four models, time, PyTorch allocated memory, validation accuracy/loss, confusion matrices, figures, rank sensitivity, majority vote.
5. **Limitations and open research (10%):** one seed/epoch; alpha/r confound; differences in learning rates; validation reuse; no independent test set or total system VRAM measurement.

## Scientific checks performed
- r=4 adapter 147,456 + head 592,130 = total 739,586.
- r=8 adapter 294,912 + head 592,130 = total 887,042.
- r=16 adapter 589,824 + head 592,130 = total 1,181,954.
- Full FT 124,647,170 trainable parameters; ratios 168.54x, 140.52x, 105.46x.
- Correct validation predictions: full FT 804/872; r4 807/872; r8 807/872; r16 809/872.
- Error patterns: r4-only 8, r8-only 8, r16-only 5, r4+r8 4, r4+r16 5, r8+r16 5, all wrong 48, all correct 789. Total 872.
- Voting errors 4+5+5+48 = 62; majority vote accuracy 810/872 = 92.8899%.
- Pairwise disagreements: 26, 22, 22. All agree: 837/872.
- Exact paired binomial p-values: r4 versus r8 = 1.000; r8 versus r16 ≈0.832.

## Items to review before final submission
1. **Important reproducibility issue:** `02_training.ipynb` originally declares `NUM_EPOCHS=3` and writes this value into its metadata, although the executed official experiment trained for one epoch. Correct the notebook and corresponding saved configuration JSON values to one epoch **without rerunning or overwriting the trained results**. Keep a Git commit documenting the metadata correction.
2. **Check report numbers against the team's current `results/*.json` files** before final upload, especially full FT and r8 training times and losses. The generated report uses outputs supplied in this conversation; checkpoints are not locally available for independent rerunning.
3. **No claims of statistical superiority** should be made for the 0.23–0.57 percentage-point differences. The small sample, single seed, and shared validation set make results exploratory.
4. **Clarify memory units during presentation:** values are GiB from `max_memory_allocated()/1024**3`, not whole-system GPU utilization or VRAM occupancy.
5. **Keep original author contributions accurate:** names are included without claiming particular teammates completed work that was not independently verified.
6. **Verify bibliography and private repo access:** references to official LoRA and GLUE are included; the team repository URL may be private to outsiders.
7. **Presentation remains required:** a separate PPT file is required, with 20 minutes including Q&A; do not submit only the PDF.
8. **Read the final exported PDF once** and submit the identical copy from each team account using the instructor's file name convention.
