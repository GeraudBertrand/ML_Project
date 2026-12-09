# AI_AUDIT (DRAFT)

Guidelines: at least 3 concrete flaws in AI-generated ML logic, each with the version before and after.

Géraud confirmed on 2026-12-08 that the notebook code behind these cases was AI generated. TODO for each case: tool, prompt, and the member who verified it.

Scores below are the saved notebook outputs (logistic regression, validation 2024). They were not re-run for this audit.

## How to read this file

Every case uses the same fields, in this order:

- **Category:** Leakage, Preprocessing, Model selection, Text accuracy, Reproducibility, or Governance.
- **Status:** Fixed, Partly fixed, or Open. Taken from what each case says; not re-checked against the notebook for this reorganisation.
- **Origin:** AI generated or not, tool, and the prompt (see `PROMPT_LOG.md`).
- **Caught by:** who or what found it, when, and how.
- **Flaw:** what was wrong and why it matters.
- **Before / After:** the version with the flaw and the corrected one.
- **Effect:** what changed in the scores or figures, if measured.
- **Open points:** what remains to decide or do.

## Overview

| # | Category | Flaw in one line | Status | Prompt |
|---|---|---|---|---|
| 1 | Preprocessing | nominal codes treated as numbers | Fixed | entry 1 |
| 2 | Preprocessing | `opp_manv` missed by the fix | Fixed | TODO |
| 3 | Preprocessing | text and model disagree on `dep` | Fixed | TODO |
| 4 | Model selection | best model chosen on macro-F1 alone, tie rule not in the code | Partly fixed (code changed, not run) | entry 3, entry 10, entry 12 |
| 5 | Leakage / Preprocessing | constant feature `n_roads` not checked | Fixed | entry 3 |
| 6 | Leakage | missing values leak the target | Partly fixed | entry 3, entry 6 |
| 7 | Text accuracy | share given to the wrong group | Fixed | TODO |
| 8 | Reproducibility | maps failed on a fresh clone | Fixed | TODO |
| 9 | Text accuracy | a sentence of the map analysis does not match the data | Open | entry 9 |
| 10 | Text accuracy | standardisation described as robust to outliers | Fixed | entry 8 |
| 11 | Preprocessing | extreme values of `n_vehicles` not handled | Fixed | entry 8 |
| 12 | Text accuracy | the leakage fix did not reach the whole notebook | Partly fixed | entry 6 |
| 13 | Model selection | random forest presented as the model to explain factors | Open | entry 10, entry 11 |
| 14 | Governance | the AI explored the 2025 test labels | Open | entry 6, entry 8 |
| 15 | Preprocessing | merges of the four BAAC tables without a check on duplicated keys | Fixed | entry 4 |
| 16 | Preprocessing | raw severity codes not in severity order, reordering not documented | Fixed | entry 4 |
| 17 | Reproducibility | crash on missing values (`cannot convert NA to integer`) | Fixed | entry 4 |

Cases 18 and later: see the end of the file.

---

## Case 1: nominal codes treated as numbers

- **Category:** Preprocessing
- **Status:** Fixed
- **Origin:** AI generated. TODO: author, tool, prompt
- **Caught by:** Claude review on 2026-12-08 (PROMPT_LOG entry 1). TODO: member who verified it.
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

- **Effect** (logistic regression, validation 2024):

| Metric | Before | After |
|---|---|---|
| Macro-F1 | 0.410 | 0.474 |
| Balanced accuracy | 0.541 | 0.590 |
| Macro ROC-AUC (OvR) | 0.771 | 0.805 |
| Recall, killed | 0.618 | 0.670 |

## Case 2: one coded column missed by the fix

- **Category:** Preprocessing
- **Status:** Fixed
- **Origin:** AI generated. TODO: author, tool, prompt
- **Caught by:** Claude review on 2026-12-08. TODO: member who verified it.
- **Flaw:** `opp_manv` (manoeuvre of the other vehicle) is a code, but it is missing from `BAAC_CODED` and stays in the numeric list.
- **Before:** `BAAC_CODED = [..., "manv", "motor", "senc", ...]`
- **After** (`notebooks/Motorcyclist_Severity.ipynb`): `opp_manv` is listed in `CAT`, the nominal variables that are one-hot encoded.
- **Effect:** run on the full data; the effect of this change alone was not measured.

## Case 3: analysis text and model disagree on `dep`

- **Category:** Preprocessing
- **Status:** Fixed
- **Origin:** AI generated. TODO: author, tool, prompt
- **Caught by:** Claude review on 2026-12-08. TODO: member who verified it.
- **Flaw:** the map section says one-hot encoding the 96 departments would add noise, but `dep` is still in `feature_cols` and is one-hot encoded.
- **After** (`notebooks/Motorcyclist_Severity.ipynb`): `dep` is removed from the features (position stays in `lat` / `long`).
- **Effect:** scores not measured yet.

## Case 4: "best model" chosen on macro-F1 alone

- **Category:** Model selection
- **Status:** Partly fixed (code changed 2026-12-09, notebook not re-run)
- **Origin:** AI generated. Claude, prompt in PROMPT_LOG entry 3.
- **Caught by:** Claude, reading its own results on 2026-12-08. TODO: member who verified it.
- **Flaw:** the project stresses recall on killed riders, but the code ranks models on macro-F1 only. It picks the linear SVM for a 0.001 lead (0.521 against 0.520 in cross-validation) although it finds far fewer killed riders on validation 2024: 0.363, against 0.525 for the random forest and 0.685 for logistic regression.
- **Before:** `best_name = max(results, key=lambda n: results[n]["cv"][0])`
- **After:** TODO, not fixed yet. The selection rule must be agreed first and applied to cross-validation scores.
- **Update 2026-12-09:** a member stated the rule in chat (PROMPT_LOG entry 10): models are chosen on macro-F1 in cross-validation, and on a tie the most interpretable one is kept. It is written in the notebook (section 5 title, cells of 5.1 and 5.5) but not in the code: `best_name = max(results, key=lambda n: results[n]["cv"][0])` is unchanged, so the tie rule is not applied. The README still lists this case under known issues.
- **Update 2026-12-09 (code fixed, not run):** cell 5.5 now applies the tie rule: the top model by cross-validation macro-F1 is found, every model within one standard deviation of it is tied, and the first tied model in the order Linear SVM, Logistic regression, Decision tree, Random forest is selected (`best_name = tied[0]`). The order and the one-standard-deviation margin are assumptions of the AI, to be confirmed by the team. The typos of the cell 5.1 observation were corrected and its text now states the rule. The selection logic was only checked with made-up scores, not with the notebook.
- **Open points:** re-run the notebook: the saved outputs and the observation texts of 5.5 (tie with the linear SVM, importances of the random forest) were produced by the old selection and may now be wrong. Confirm the margin and the order. The README known issues were updated on 2026-12-09.

## Case 5: constant feature not checked

- **Category:** Leakage / Preprocessing
- **Status:** Fixed
- **Origin:** AI generated. Claude, prompt in PROMPT_LOG entry 3.
- **Caught by:** warnings during the full training, then a check of constant columns. TODO: member who verified it.
- **Flaw:** `n_roads` was put in the numeric features without checking its values by year. It is constant in the training part of all three cross-validation folds (2019–2022) and only varies once 2023 is included.
- **Before:** `"n_roads": "roads described for the accident"` listed in `NUM`.
- **After:** in the repository notebook `n_roads` is removed from `NUM` and listed in `DROPPED`; the observation cell now says 39 features, 9 numeric (update 2026-12-09).
- **Effect:** not measured.

## Case 6: missing values leak the target

- **Category:** Leakage
- **Status:** Partly fixed
- **Origin:** AI generated. Claude, prompt in PROMPT_LOG entry 3; the fix follows entry 6.
- **Caught by:** Claude on 2026-12-08, reading the severity share per value, then the ONISR codebook. TODO: member who verified it.
- **Flaw:** missing codes were kept as their own category ("missingness may carry information") without checking what it carries. In training years the 659 riders with no recorded sex are 100 % unhurt; missing trip purpose (87 %) and age (85 %) are close. From 2021, drivers who fled are added to the base with missing information (ONISR codebook). Missing age is also imputed, but sex and trip purpose expose the category directly.
- **Before:** `X[list(CAT)] = X[list(CAT)].astype(object).fillna("missing").astype(str)`
- **After** (update 2026-12-09): in the repository notebook the records with no recorded sex are removed (`df = df[df["sexe"].notna()]`, also applied to the map data). The notebook output reads 126,753 riders, train 93,410, validation 16,843.
- **Effect:** the scores before and after the filter were not compared by the AI.
- **Open points:** after this filter 141 training riders still have no trip purpose (27.0 % unhurt) and 191 have no age (32.5 % unhurt), against 8.6 % unhurt overall (computed by Claude from the CSV, training years). Decide whether to remove these records or the missing indicator, then compare the "unhurt" scores.

## Case 7: observation text attributed a share to the wrong group

- **Category:** Text accuracy
- **Status:** Fixed
- **Origin:** AI generated. Claude, observation cells of the notebook.
- **Caught by:** Claude, rereading the text before the commit on 2026-12-08, then checked against training years. TODO: member who verified it.
- **Flaw:** the sentence gave 2.8 % killed to left and right curves. It is the share on straight roads (2.8 %); left and right curves are at 5.9 % and 7.8 %.
- **Before:** "Curves are more severe than straight sections (5.9 to 7.8 % killed against 2.8 % for left and right curves)."
- **After:** "Curves are more severe than straight sections (5.9 to 7.8 % killed in left and right curves, against 2.8 % on straight roads)."

## Case 8: maps failed on a fresh clone

- **Category:** Reproducibility
- **Status:** Fixed
- **Origin:** TODO: origin of the map cell.
- **Caught by:** Claude on 2026-12-08, reading the code while writing the README. TODO: member who verified it.
- **Flaw:** the map cell downloads into `data/raw/`, a folder that only the build cell creates. The build is skipped when the CSV exists, so the download has no folder to write to.
- **Before:** `if not GEOJSON.exists():` with no folder creation.
- **After:** `GEOJSON.parent.mkdir(parents=True, exist_ok=True)` added before it, tested in an empty folder with the download simulated.

## Case 9: a sentence of the map analysis does not match the data

- **Category:** Text accuracy
- **Status:** Open
- **Origin:** AI generated, notebook observation text. TODO: confirm author and tool for this cell.
- **Caught by:** a member asked Claude to verify the first item of "What the maps show" (PROMPT_LOG entry 9); Claude recomputed it from the CSV (training years) on 2026-12-09. TODO: member who verified it.
- **Flaw:** two riders out of three do not crash inside a built-up area: it is 64,992 of 94,069, that is 69.1 %. The list of cities is only partly supported by department counts (inside built-up areas: Paris 20.0 %, Bouches-du-Rhône 5.8 %, Rhône 4.0 %, Alpes-Maritimes 3.1 %, Pyrénées-Atlantiques 2.9 %, Gironde 2.6 %, Haute-Garonne 1.4 %); communes were not checked. The other figures of the item (53.0 % and 25.5 % severe, 7.4 % and 1.8 % killed, ratio 4.0) are correct for the unfiltered training years.
- **Before:** "Two riders out of three crash inside a built-up area, mostly around Paris, Lyon, Marseille, Toulouse, Bordeaux and Nice."
- **After:** TODO, not fixed yet.
- **Open points:** the map cell now drops the riders with no sex (case 6), so the figures of this text move: 68.9 % inside, 25.8 % severe and 1.9 % killed inside, Paris 6.5 % (Claude, from the CSV); the text still shows 25.5 %, 1.8 % and 6.4 %.

## Case 10: standardisation described as robust to outliers

- **Category:** Text accuracy
- **Status:** Fixed
- **Origin:** AI generated, text of the preprocessing table. TODO: author and tool.
- **Caught by:** Claude, while checking extreme values at a member's request on 2026-12-09 (PROMPT_LOG entry 8). TODO: member who verified it.
- **Flaw:** `StandardScaler` uses the mean and the standard deviation, so it is sensitive to outliers; only the median imputation is robust.
- **Before:** `| Numeric | median imputation, standardisation | robust to outliers; needed by logistic regression and SVM |`
- **After:** `| Numeric | median imputation, standardisation | median ignores outliers; needed by logistic regression and SVM |`

## Case 11: extreme values of `n_vehicles` not handled

- **Category:** Preprocessing
- **Status:** Fixed
- **Origin:** AI generated, preprocessing of the notebook. TODO: author and tool.
- **Caught by:** Claude, same check as case 10, on 2026-12-09 (PROMPT_LOG entry 8). TODO: member who verified it.
- **Flaw:** `n_vehicles` is standardised without any treatment of rare large values. In the training years the maximum is 11 (2 riders), about 16 standard deviations above the mean (1.81, standard deviation 0.56); 193 riders have 5 vehicles or more. Linear models and the SVM are the most exposed. The domain rules for `vma` (5 to 130) and `nbv` (1 to 12) were checked and are correct; the upper bound of `nbv` removes nothing, because 12 is the observed maximum.
- **Before:** no rule on `n_vehicles`.
- **After** (cell that builds `df`): `df["n_vehicles"] = df["n_vehicles"].clip(upper=5)      # 5 = "5 or more vehicles"`
- **Effect:** not measured on its own.

## Case 12: the leakage fix did not reach the whole notebook

- **Category:** Text accuracy
- **Status:** Partly fixed
- **Origin:** AI generated. Claude, the fix of case 6 and the texts that depend on it.
- **Caught by:** Claude, comparing the working copy of 2026-12-09 with the previous version. TODO: member who verified it.
- **Flaw:** (a) the map data was loaded without the filter, so part 0 used 94,069 riders and the rest 93,410; (b) several observation texts kept the old numbers (for example 23,798 of 94,069 riders with no other vehicle); (c) the ROC observation still referred to a leakage warning of section 2.3 that had been removed.
- **Before:** `geo = geo[geo["split"] == "train"].copy()` with no filter on `sexe`; "(23,798 of 94,069)"; "partly because of the leakage noted in section 2.3".
- **After** (repository notebook): the same filter on `sexe` is applied to the map data; the texts now read 23 464 of 93 410, 9.7 % killed at night without light, 1.9 % and 23.9 % inside built-up areas, 11.5 % and 8.2 % killed, 3.8 % of drivers killed; the reference to section 2.3 is removed.
- **Open points:** the text of "What the maps show" is still to update (case 9).

## Case 13: random forest presented as the model to explain the factors

- **Category:** Model selection
- **Status:** Open
- **Origin:** AI generated. Claude, chat answer of 2026-12-09 (PROMPT_LOG entry 10).
- **Caught by:** a member's question (PROMPT_LOG entry 11). TODO: member who verified it.
- **Flaw:** to break the tie between the random forest and the linear SVM, the answer discussed the forest for its interactions and its importances, which suggested it was the better model for identifying factors. It is the least readable of the four models, and it overfits (0.63 on training, 0.51 in cross-validation and validation), so its importances are less reliable.
- **Before:** the forest is described by "it captures interactions" in the tie-break section.
- **After:** the corrected answer says that the decision tree and the linear models are more readable, that permutation importance works with any model, and that on a tie the linear SVM should win, with logistic regression as a check.
- **Open points:** not applied in the code (case 4).

## Case 14: the AI explored the 2025 test labels

- **Category:** Governance (leakage of the test set)
- **Status:** Open
- **Origin:** AI generated. Claude, analyses of 2026-12-09 (PROMPT_LOG entries 6 and 8).
- **Caught by:** Claude, reading `RULES.md` when asked to update these logs; the file had not been read before those analyses. TODO: member who verified it.
- **Flaw:** to answer lookups and checks, Claude loaded the whole CSV, 2025 rows included, and computed statistics with the outcome of validation and test riders: the share of unhurt riders among those with missing sex, trip purpose or age in 2024 and 2025 (and 12.8 % and 12.6 % of all unhurt riders concerned, quoted to the team as an argument), the riders with `nbv = 12` or `n_vehicles = 11` over all years, and `n_roads` by year and severity. Sections 2 and 3 of the rules ask to leave the 2025 set unloaded until the model is chosen, and to explore on training years only.
- **Effect:** no 2025 row is used in the notebook. Each decision (sex filter, cap on `n_vehicles`, removal of `n_roads`) is also supported by training-year figures, which are the ones quoted in cases 6, 9, 11 and 12. The test figures were shown to the team and should be treated as seen.
- **Open points:** for the team, decide whether this affects the final evaluation on 2025. From now on the AI should work on training years, plus 2024 for the check.

## Case 15: merges without a check on duplicated keys

- **Category:** Preprocessing
- **Status:** Fixed
- **Origin:** AI generated. Claude, prompt in PROMPT_LOG entry 4 (`01_data_loading.ipynb`, 2026-11-23).
- **Caught by:** Claude, while writing the explanation of the joins for the dataset section of the group notebook on 2026-12-08. TODO: member who verified it.
- **Flaw:** three traps of the BAAC files make a join wrong without any error: pedestrians hit by a motorcycle are recorded as users of that motorcycle (`catu = 3`, 6,306 people); since 2023 `lieux` has several rows per accident (430,628 rows for 382,721 accidents); the ids are not written the same way every year (`Accident_Id` in 2022, non-breaking spaces in 2025). The first build handled the three, found by inspecting the files before writing it, but its merges did not check that the keys of the right-hand table were unique. A duplicated key in a new file would have copied riders silently.

Before (`01_data_loading.ipynb`, 2026-11-23):

```python
riders = tabs["usagers"].merge(moto_veh, on=["Num_Acc", "id_vehicule", "num_veh", "year"], how="inner")
df = (riders.merge(tabs["caract"].drop(columns=["year"]), on="Num_Acc", how="left")
             .merge(lieux.drop(columns=["year"]), on="Num_Acc", how="left"))
```

After (cell 4 of `notebooks/Motorcyclist_Severity.ipynb`):

```python
df = usa.merge(moto, on=["Num_Acc", "id_vehicule", "num_veh", "year"], validate="many_to_one")   # step 1
df = (df.merge(opp, on=["Num_Acc", "id_vehicule"], how="left", validate="many_to_one")           # step 2
        .merge(car.drop(columns="year"), on="Num_Acc", how="left", validate="many_to_one")      # step 3
        .merge(lie.drop(columns="year"), on="Num_Acc", how="left", validate="many_to_one"))     # step 4
```

- **Effect:** none on the data: 139,072 drivers and passengers before and after the joins, 127,730 riders in the final file. A duplicated key now raises an error instead of copying riders.

## Case 16: raw severity codes not in severity order

- **Category:** Preprocessing
- **Status:** Fixed
- **Origin:** AI generated. Claude, prompt in PROMPT_LOG entry 4.
- **Caught by:** Claude, rereading the BAAC code list when Mouad chose the 4-class target on 2026-11-23. TODO: member who verified it.
- **Flaw:** `grav` is coded 1 unhurt, 2 killed, 3 hospitalised, 4 slightly injured. The first target cell mapped it correctly, but its text called `severity_4` "ordered" without saying that `grav` is not, and stored numbers only. `grav` stays in the CSV, so anyone using it as a number (an ordinal metric, a rule such as `grav >= 3`) would put "killed" between "unhurt" and "hospitalised" without any error.
- **Before** (`01_data_loading.ipynb`, first version): "We also keep an ordered 4-level version `severity_4` (0 = unhurt < 1 = slight < 2 = hospitalised < 3 = killed)." and `df["severity_4"] = df["grav"].map({1: 0, 4: 1, 3: 2, 2: 3})`, with no label.
- **After:** the text states that the raw `grav` codes are not ordered and gives the mapping table; a readable `severity_label` column is stored next to `severity_4`.
- **Effect:** none on the target values (same mapping). One label per value in the final file: 11,621 unhurt, 71,910 slight, 39,471 hospitalised, 4,728 killed.
- **Open points:** `grav` is a forbidden feature (`RULES.md`, section 3); use `severity_4` only.

## Case 17: crash on missing values (`cannot convert NA to integer`)

- **Category:** Reproducibility
- **Status:** Fixed
- **Origin:** AI generated. Claude, prompt in PROMPT_LOG entry 4.
- **Caught by:** running the whole notebook (`nbconvert --execute`) on 2026-11-23, before it was shared.
- **Flaw:** the `-1` codes are turned into missing values, so `lum` and `agg` are nullable integers. The comparison gives NA for the missing rows and the cast to `int` fails: `ValueError: cannot convert NA to integer`.
- **Before:** `"night (lum>=3)": df.groupby(df["lum"].ge(3).astype(int))["severe"].mean(),`
- **After:** `"night (lum>=3)": df.groupby(df["lum"].ge(3).fillna(False).astype(int))["severe"].mean(),` (same for `agg`).
- **Effect:** the notebook runs end to end. A missing value counts as "not night" in this descriptive table only; the models handle missing values with the imputer inside the pipeline.
- **Open points:** the fix is in `01_data_loading.ipynb`, which is not in the repository; the repository notebook does not use this indicator.

## Case 18 and more: TODO

Each member should have at least one case of their own. Note it when it happens: prompt, wrong output, how it was detected, fixed version. Add a line to the overview table.
