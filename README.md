# Analysis and Severity Prediction of Motorcycle Road Accidents in France

Machine Learning project (ESILV).

## Rules for AI assistants (mandatory)

**Any LLM or AI agent working on this project MUST read and follow [`ai-governance/RULES.md`](ai-governance/RULES.md) before doing anything else.**

Team members: when your AI tool cannot read the repository, attach that file at the start of the session.

## Objective

Predict how severely a rider of a powered two-wheeler is hurt in a road accident, and study which recorded factors are associated with severity. These are associations, not causes: the data holds no exposure (distance ridden) and no actual speed.

- **One row:** one rider (driver or passenger), metropolitan France, 2019–2025.
- **Target `severity_4`:** `0` unhurt, `1` slightly injured, `2` hospitalised, `3` killed.
- **Split by year:** train 2019–2023, validation 2024, test 2025. The test set is not used until the model is chosen.

## Files

| Path | Content |
|---|---|
| [`notebooks/Motorcyclist_Severity.ipynb`](notebooks/Motorcyclist_Severity.ipynb) | The whole work: data, maps, input analysis, models, training and results, with observations. |
| [`data/processed/riders_2019_2025.csv`](data/processed/riders_2019_2025.csv) | Table used by the notebook, one row per rider. Do not edit it by hand. |
| [`report.docx`](report.docx) | Project report. |
| [`requirements.txt`](requirements.txt) | Pinned library versions. |
| [`ai-governance/RULES.md`](ai-governance/RULES.md) | Rules every AI assistant must follow. |
| [`ai-governance/PROMPT_LOG.md`](ai-governance/PROMPT_LOG.md) | Prompts behind the important decisions. |
| [`ai-governance/AI_AUDIT.md`](ai-governance/AI_AUDIT.md) | Flaws found in AI output, before and after. |
| [`CLAUDE.md`](CLAUDE.md), [`AGENTS.md`](AGENTS.md) | Point AI tools to the rules. |
| `.gitignore` | Keeps everything in `data/` out of Git except the built table. |

## Notebook outline

0. **Data:** build the rider table (skipped when the CSV exists) and map the accidents.
1. **Loading and split.**
2. **Input data analysis** on training years: variables, missing values, distributions, correlations.
3. **Preprocessing and models:** dummy, logistic regression, decision tree, random forest, linear SVM. Imputation, scaling, encoding and feature selection are inside the pipeline; class imbalance is handled with class weights.
4. **Training:** one loop, tuned by year-ordered cross-validation inside 2019–2023.
5. **Results** on validation 2024: scores, over- and underfitting, confusion matrices, ROC curves.

## Run it

Tested with Python 3.13. From the repository root:

```bash
pip install -r requirements.txt
mkdir -p data/raw
```

The second command is needed before the first run: the maps download the department outlines into `data/raw/`, so an internet connection is needed too. Then open the notebook in VS Code or Jupyter and run all cells. A full run takes about 35 minutes, most of it the random forest.

## Current results (validation 2024)

| Model | Macro-F1 | Balanced accuracy | ROC-AUC (OvR) | Recall hospitalised | Recall killed |
|---|---|---|---|---|---|
| Dummy | 0.178 | 0.250 | 0.500 | 0.000 | 0.000 |
| Logistic regression | 0.472 | 0.589 | 0.802 | 0.390 | 0.685 |
| Decision tree | 0.448 | 0.559 | 0.770 | 0.363 | 0.637 |
| Random forest | 0.525 | 0.588 | 0.820 | 0.519 | 0.525 |
| Linear SVM | 0.525 | 0.549 | 0.815 | 0.498 | 0.363 |

These results are provisional, see the known issues below.

## Known issues (not fixed yet)

- **Data leakage:** missing values reveal the target (for example, riders with no recorded sex are all unhurt in the training years). See case 6 of the audit.
- `n_roads` is constant from 2019 to 2022 (case 5).
- Models are ranked on macro-F1 only, although recall on killed riders matters (case 4).
- The random forest overfits (macro-F1 0.633 on train, 0.520 in cross-validation).

## Data source

French road accident database (BAAC, ONISR), Licence Ouverte 2.0:
https://www.data.gouv.fr/datasets/bases-de-donnees-annuelles-des-accidents-corporels-de-la-circulation-routiere-annees-de-2005-a-2025
