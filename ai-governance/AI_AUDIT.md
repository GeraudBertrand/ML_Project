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
- **After** (`notebooks/Motorcyclist_Severity.ipynb`): `opp_manv` is listed in `CAT`, the nominal variables that are one-hot encoded. Code run on a test excerpt only; scores on the full data pending.

## Case 3: analysis text and model disagree on `dep`

- **AI generated?** Yes. TODO: author, tool, prompt
- **Caught by:** Claude review on 2026-12-08. TODO: member who verified it.
- **Flaw:** the map section says one-hot encoding the 96 departments would add noise, but `dep` is still in `feature_cols` and is one-hot encoded.
- **After** (`notebooks/Motorcyclist_Severity.ipynb`): `dep` is removed from the features (position stays in `lat` / `long`). Effect on scores not measured yet.

## Case 4 and more: TODO

Each member should have at least one case of their own. Note it when it happens: prompt, wrong output, how it was detected, fixed version.
