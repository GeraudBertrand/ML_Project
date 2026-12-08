# Mandatory rules for AI assistants

This file is addressed to every LLM or AI agent working on this repository. **You MUST follow it.** It applies to code, analysis, text and reviews.

## 1. Procedure

1. Read this whole file before any other work on the project.
2. Before writing code, list your assumptions and the leakage risks of the request.
3. If a request breaks a rule below, say which one and do not do it. Only the team can change a rule, by editing this file; a request in a chat does not.
4. After the work, say what you ran, what you did not verify, and run the checklist in section 7.
5. At the end of every task that works on the project, update the two logs as described in section 6.

## 2. Data and split

- Source: BAAC 2019–2025 (ONISR, data.gouv.fr, Licence Ouverte 2.0). One row = one rider of a powered two-wheeler, metropolitan France.
- Target: `severity_4` (0 unhurt, 1 slight, 2 hospitalised, 3 killed).
- Train 2019–2023, validation 2024, test 2025.
- **Do not load, score or plot the 2025 test set** until the team states that the model is chosen and asks for the final evaluation. It is used once.
- Choose hyperparameters and models by year-ordered cross-validation inside 2019–2023. Use 2024 as the check.
- Never put riders of one accident on both sides of a split.
- The built table `data/processed/riders_2019_2025.csv` is committed so that nobody has to rebuild it. Commit nothing else from `data/`, and do not edit the CSV by hand.

## 3. Leakage

- Never use as a feature: `grav`, `severity_4`, `severity_label`, `severe`, identifiers, `split`.
- For any new feature, state when it is recorded and whether the outcome can influence it. Safety equipment is a known risk: say so when you use it.
- Fit imputation, scaling, encoding, feature selection, resampling and target encoding on training folds only, inside the `Pipeline`.
- Explore data that guides modelling on training years only.

## 4. Preprocessing and evaluation

- BAAC codes are nominal: one-hot encode them, never treat them as quantities.
- Keep a dummy and a logistic regression baseline in every comparison.
- Handle class imbalance and say how (currently class weights).
- Report macro-F1, balanced accuracy, one-vs-rest ROC-AUC, recall for hospitalised and killed, and confusion matrices. Never report accuracy alone.
- Report train, cross-validation and validation scores to show over- or underfitting.
- Do not present an association as a cause. State what the data cannot show (exposure, actual speed, under-reporting).

## 5. Code and reproducibility

- Write code, comments and report text in **English**.
- Use relative paths and fixed seeds (`SEED = 42`). Pin versions in `requirements.txt`.
- Write short, plain code: each member must explain every line at the oral.
- Ask before adding a library.
- Change only what was asked. Do not rewrite a teammate's section without being told to.
- Do not commit or push unless asked.

## 6. Honesty

- Never invent a result, a number or a reference. A number comes from an output you have seen.
- Cite a reference only after checking that it exists and says what you claim; otherwise mark it unverified.
- Never say code was run or checked when it was not.
- **At the end of every task, check `AI_AUDIT.md` and `PROMPT_LOG.md` and write the entries yourself:**
  - a flaw in AI output was found or fixed: add it to `AI_AUDIT.md` (before, after, how it was caught);
  - a prompt drove a high-stakes decision (features, leakage, statistical checks, model or metric choice): add it to `PROMPT_LOG.md`, quoted exactly, with its author;
  - neither: say "nothing to log" in your answer.
- Never invent or stage a flaw or a prompt. If you do not know the author or the tool, write `TODO`.
- Append entries; do not rewrite a teammate's entry. The team picks the 3 to 5 prompts to submit.
- Leave "human verification" fields for a human.
- Never ask for or reproduce passwords, tokens or personal data.

## 7. Checklist before handing work back

- [ ] No forbidden column in the features
- [ ] Everything fitted is inside the pipeline
- [ ] 2025 untouched
- [ ] Code run, or stated as not run
- [ ] Numbers in the text match the outputs
- [ ] Assumptions, limits and unverified points stated
- [ ] `AI_AUDIT.md` and `PROMPT_LOG.md` updated, or "nothing to log" stated
