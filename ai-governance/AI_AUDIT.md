# AI_AUDIT (DRAFT)

Guidelines: at least 3 concrete flaws in AI-generated ML logic, each with the version before and after.

Géraud confirmed on 2026-12-08 that the notebook code behind these cases was AI generated. TODO for each case: tool, prompt, and the member who verified it.

Scores below are the saved notebook outputs (logistic regression, validation 2024). They were not re-run for this audit.

## Case 1: nominal codes treated as numbers

- **AI generated?** Yes. TODO: author, tool, prompt
- **Caught by:** Claude review on 2026-12-08. TODO: member who verified it.
- **Flaw:** BAAC codes (weather, vehicle category, collision type...) are read as numbers, so they are scaled as if 3 > 2 meant something.

Before (`Motorcyclist_Severity_Dataset_Baseline.ipynb`, still present in the latest version read):

```python
num_cols = X_train.select_dtypes(include=["int64", "float64"]).columns.tolist()
cat_cols = X_train.select_dtypes(include=["object", "category"]).columns.tolist()
```

After (`Notebook`; `BAAC_CODED` is the list of coded columns):

```python
coded_cols = [c for c in feature_cols if c in BAAC_CODED]

def to_categorical(X):
    X = X.copy()
    for c in coded_cols:
        X[c] = X[c].replace(-1, np.nan).astype("object")
    return X

X_train, X_val, X_test = to_categorical(X_train), to_categorical(X_val), to_categorical(X_test)
```

| Metric | Before | After |
|---|---|---|
| Macro-F1 | 0.410 | 0.474 |
| Balanced accuracy | 0.541 | 0.590 |
| Macro ROC-AUC (OvR) | 0.771 | 0.805 |
| Recall, killed | 0.618 | 0.670 |

## Case 2: one coded column missed by the fix

- **AI generated?** Yes. TODO: author, tool, prompt
- **Caught by:** Claude review on 2026-12-08. TODO: member who verified it.
- **Flaw:** `opp_manv` (manoeuvre of the other vehicle) is a code, but it is missing from `BAAC_CODED` and stays in the numeric list.
- **Before:** `BAAC_CODED = [..., "manv", "motor", "senc", ...]`
- **After** (`notebooks/Motorcyclist_Severity.ipynb`): `opp_manv` is listed in `CAT`, the nominal variables that are one-hot encoded. Run on the full data; the effect of this change alone was not measured.

## Case 3: analysis text and model disagree on `dep`

- **AI generated?** Yes. TODO: author, tool, prompt
- **Caught by:** Claude review on 2026-12-08. TODO: member who verified it.
- **Flaw:** the map section says one-hot encoding the 96 departments would add noise, but `dep` is still in `feature_cols` and is one-hot encoded.
- **After** (`notebooks/Motorcyclist_Severity.ipynb`): `dep` is removed from the features (position stays in `lat` / `long`). Effect on scores not measured yet.

## Case 4: "best model" chosen on macro-F1 alone

- **AI generated?** Yes. Claude, prompt in PROMPT_LOG entry 3.
- **Caught by:** Claude, reading its own results on 2026-12-08. TODO: member who verified it.
- **Flaw:** the project stresses recall on killed riders, but the code ranks models on macro-F1 only. It picks the linear SVM for a 0.001 lead (0.521 against 0.520 in cross-validation) although it finds far fewer killed riders on validation 2024: 0.363, against 0.525 for the random forest and 0.685 for logistic regression.
- **Before:** `best_name = max(results, key=lambda n: results[n]["cv"][0])`
- **After:** TODO, not fixed yet. The selection rule must be agreed first and applied to cross-validation scores.

## Case 5: constant feature not checked

- **AI generated?** Yes. Claude, prompt in PROMPT_LOG entry 3.
- **Caught by:** warnings during the full training, then a check of constant columns. TODO: member who verified it.
- **Flaw:** `n_roads` was put in the numeric features without checking its values by year. It is constant in the training part of all three cross-validation folds (2019–2022) and only varies once 2023 is included.
- **Before:** `"n_roads": "roads described for the accident"` listed in `NUM`.
- **After:** TODO, not fixed yet. Check how the variable is recorded each year, or remove it.

## Case 6: missing values leak the target

- **AI generated?** Yes. Claude, prompt in PROMPT_LOG entry 3.
- **Caught by:** Claude on 2026-12-08, reading the severity share per value, then the ONISR codebook. TODO: member who verified it.
- **Flaw:** missing codes were kept as their own category ("missingness may carry information") without checking what it carries. In training years the 659 riders with no recorded sex are 100 % unhurt; missing trip purpose (87 %) and age (85 %) are close. From 2021, drivers who fled are added to the base with missing information (ONISR codebook). Missing age is also imputed, but sex and trip purpose expose the category directly.
- **Before:** `X[list(CAT)] = X[list(CAT)].astype(object).fillna("missing").astype(str)`
- **After:** TODO, not fixed yet. Decide whether to remove these records or the missing indicator, then compare the "unhurt" scores.

## Case 7: observation text attributed a share to the wrong group

- **AI generated?** Yes. Claude, observation cells of the notebook.
- **Caught by:** Claude, rereading the text before the commit on 2026-12-08, then checked against training years. TODO: member who verified it.
- **Flaw:** the sentence gave 2.8 % killed to left and right curves. It is the share on straight roads (2.8 %); left and right curves are at 5.9 % and 7.8 %.
- **Before:** "Curves are more severe than straight sections (5.9 to 7.8 % killed against 2.8 % for left and right curves)."
- **After:** "Curves are more severe than straight sections (5.9 to 7.8 % killed in left and right curves, against 2.8 % on straight roads)."

## Case 8: maps failed on a fresh clone

- **AI generated?** TODO: origin of the map cell.
- **Caught by:** Claude on 2026-12-08, reading the code while writing the README. TODO: member who verified it.
- **Flaw:** the map cell downloads into `data/raw/`, a folder that only the build cell creates. The build is skipped when the CSV exists, so the download has no folder to write to.
- **Before:** `if not GEOJSON.exists():` with no folder creation.
- **After:** `GEOJSON.parent.mkdir(parents=True, exist_ok=True)` added before it, tested in an empty folder with the download simulated.

## Case 9 and more: TODO

Each member should have at least one case of their own. Note it when it happens: prompt, wrong output, how it was detected, fixed version.
