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
| 1 | Preprocessing | nominal codes treated as numbers | Fixed | prompt removed from PROMPT_LOG, see git history |
| 4 | Model selection | best model chosen on macro-F1 alone, tie rule not in the code | Partly fixed (code changed, not run) | entry 3, entry 10, entry 12 |
| 6 | Leakage | missing values leak the target | Fixed for trip purpose and age; other codes not checked | entry 3, entry 15 |
| 9 | Text accuracy | a sentence of the map analysis does not match the data | Open | entry 9 |
| 13 | Model selection | random forest presented as the model to explain factors | Open | entry 10, entry 11 |
| 14 | Governance | the AI explored the 2025 test labels | Open | prompt removed from PROMPT_LOG, see git history |
| 15 | Preprocessing | merges of the four BAAC tables without a check on duplicated keys | Fixed | prompt removed from PROMPT_LOG, see git history |
| 16 | Preprocessing | raw severity codes not in severity order, reordering not documented | Fixed | prompt removed from PROMPT_LOG, see git history |
| 18 | Text accuracy | notebook sentence ranks the permutation importances in the wrong order | Open | entry 14 |
| 19 | Text accuracy | report described a protocol and figures the notebook does not have | Fixed | entry 14 |

Only ten cases are kept, the most useful ones; the others were removed (see git history) and the numbers are not reused. Cases 20 and later: see the end of the file.

---

## Case 1: nominal codes treated as numbers

- **Category:** Preprocessing
- **Status:** Fixed
- **Origin:** AI generated. TODO: author, tool, prompt
- **Caught by:** Claude review on 2026-12-08 (prompt removed from PROMPT_LOG, see git history). TODO: member who verified it.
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

## Case 6: missing values leak the target

- **Category:** Leakage
- **Status:** Fixed for trip purpose and age; other codes not checked
- **Origin:** AI generated. Claude, prompt in PROMPT_LOG entry 3; the fix follows entry 15.
- **Caught by:** Claude on 2026-12-08, reading the severity share per value, then the ONISR codebook. TODO: member who verified it.
- **Flaw:** missing codes were kept as their own category ("missingness may carry information") without checking what it carries. In training years the 659 riders with no recorded sex are 100 % unhurt; missing trip purpose (87 %) and age (85 %) are close. From 2021, drivers who fled are added to the base with missing information (ONISR codebook). Missing age is also imputed, but sex and trip purpose expose the category directly.
- **Before:** `X[list(CAT)] = X[list(CAT)].astype(object).fillna("missing").astype(str)`
- **After** (update 2026-12-09): in the repository notebook the records with no recorded sex are removed (`df = df[df["sexe"].notna()]`, also applied to the map data). The notebook output reads 126,753 riders, train 93,410, validation 16,843.
- **Effect:** the scores before and after the filter were not compared by the AI.
- **Update 2026-12-10:** a missing trip purpose (`trajet`) is replaced by the most frequent value (`SimpleImputer(strategy="most_frequent")`) in a separate branch of the `ColumnTransformer`, so it is fitted on the training part of each fold only. A missing age was already replaced by the median in the numeric branch, without a missing indicator, so the model could not read it. No row is removed. The same change is in `notebooks/ablation_groups.py`.
- **Effect (full notebook run, validation 2024):** linear SVM macro-F1 0.513 before and after (ablation script with all variables: 0.513 to 0.514); random forest 0.512 to 0.514; logistic regression 0.460 unchanged. The effect is small, which fits 141 and 191 riders out of 93,410.
- **Open points:** the other nominal codes still keep "missing" as a category (`circ` 5.3 % missing, `col`, `vosp`, `infra`...) and their share of unhurt riders was not checked. The outputs of the repository notebook were replaced by those of the new run on 2026-12-10; the observation texts were not rewritten.

## Case 9: a sentence of the map analysis does not match the data

- **Category:** Text accuracy
- **Status:** Open
- **Origin:** AI generated, notebook observation text. TODO: confirm author and tool for this cell.
- **Caught by:** a member asked Claude to verify the first item of "What the maps show" (PROMPT_LOG entry 9); Claude recomputed it from the CSV (training years) on 2026-12-09. TODO: member who verified it.
- **Flaw:** two riders out of three do not crash inside a built-up area: it is 64,992 of 94,069, that is 69.1 %. The list of cities is only partly supported by department counts (inside built-up areas: Paris 20.0 %, Bouches-du-Rhône 5.8 %, Rhône 4.0 %, Alpes-Maritimes 3.1 %, Pyrénées-Atlantiques 2.9 %, Gironde 2.6 %, Haute-Garonne 1.4 %); communes were not checked. The other figures of the item (53.0 % and 25.5 % severe, 7.4 % and 1.8 % killed, ratio 4.0) are correct for the unfiltered training years.
- **Before:** "Two riders out of three crash inside a built-up area, mostly around Paris, Lyon, Marseille, Toulouse, Bordeaux and Nice."
- **After:** TODO, not fixed yet.
- **Open points:** the map cell now drops the riders with no sex (case 6), so the figures of this text move: 68.9 % inside, 25.8 % severe and 1.9 % killed inside, Paris 6.5 % (Claude, from the CSV); the text still shows 25.5 %, 1.8 % and 6.4 %.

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
- **Origin:** AI generated. Claude, analyses of 2026-12-09 (prompt removed from PROMPT_LOG, see git history).
- **Caught by:** Claude, reading `RULES.md` when asked to update these logs; the file had not been read before those analyses. TODO: member who verified it.
- **Flaw:** to answer lookups and checks, Claude loaded the whole CSV, 2025 rows included, and computed statistics with the outcome of validation and test riders: the share of unhurt riders among those with missing sex, trip purpose or age in 2024 and 2025 (and 12.8 % and 12.6 % of all unhurt riders concerned, quoted to the team as an argument), the riders with `nbv = 12` or `n_vehicles = 11` over all years, and `n_roads` by year and severity. Sections 2 and 3 of the rules ask to leave the 2025 set unloaded until the model is chosen, and to explore on training years only.
- **Effect:** no 2025 row is used in the notebook. Each decision (sex filter, cap on `n_vehicles`, removal of `n_roads`) is also supported by training-year figures, which are the ones quoted in cases 6 and 9. The test figures were shown to the team and should be treated as seen.
- **Open points:** for the team, decide whether this affects the final evaluation on 2025. From now on the AI should work on training years, plus 2024 for the check.

## Case 15: merges without a check on duplicated keys

- **Category:** Preprocessing
- **Status:** Fixed
- **Origin:** AI generated. Claude, prompt removed from PROMPT_LOG, see git history (`01_data_loading.ipynb`, 2026-11-23).
- **Caught by:** Claude, while writing the explanation of the joins for the dataset section of the group notebook on 2026-12-08. Verified by Mouad.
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
- **Origin:** AI generated. Claude, prompt removed from PROMPT_LOG, see git history.
- **Caught by:** Claude, rereading the BAAC code list when Mouad chose the 4-class target on 2026-11-23. Verified by Mouad.
- **Flaw:** `grav` is coded 1 unhurt, 2 killed, 3 hospitalised, 4 slightly injured. The first target cell mapped it correctly, but its text called `severity_4` "ordered" without saying that `grav` is not, and stored numbers only. `grav` stays in the CSV, so anyone using it as a number (an ordinal metric, a rule such as `grav >= 3`) would put "killed" between "unhurt" and "hospitalised" without any error.
- **Before** (`01_data_loading.ipynb`, first version): "We also keep an ordered 4-level version `severity_4` (0 = unhurt < 1 = slight < 2 = hospitalised < 3 = killed)." and `df["severity_4"] = df["grav"].map({1: 0, 4: 1, 3: 2, 2: 3})`, with no label.
- **After:** the text states that the raw `grav` codes are not ordered and gives the mapping table; a readable `severity_label` column is stored next to `severity_4`.
- **Effect:** none on the target values (same mapping). One label per value in the final file: 11,621 unhurt, 71,910 slight, 39,471 hospitalised, 4,728 killed.
- **Open points:** `grav` is a forbidden feature (`RULES.md`, section 3); use `severity_4` only.

## Case 18: notebook sentence ranks the permutation importances in the wrong order

- **Category:** Text accuracy
- **Status:** Open (notebook not changed; the report follows the plot)
- **Origin:** not established (the cell after the importance plot). TODO: author, tool, prompt
- **Caught by:** Claude on 2026-12-10, while writing the report, by reading the saved plot of cell 5.5 next to the sentence under it. Human verification: TODO.
- **Flaw:** the sentence says that shuffling `opp_group` causes by far the largest drop in macro-F1 (about 0.055), followed by `obsm`. In the saved plot `obsm` is first (about 0.07) and `opp_group` second (about 0.06), and the gap between them is small, not "by far".
- **Before:** "Shuffling the other vehicle (opp_group) causes by far the largest drop in macro F1 (about 0.055), followed by the moving obstacle hit (obsm) and the built-up area (agg)..."
- **After (report only):** the moving obstacle hit (about 0.07) and the other vehicle (about 0.06) are far above the rest, with the order and values read from the plot. The values are read by eye, not printed.
- **Effect:** none on scores. The conclusion (crash configuration first, no equipment variable in the top 15) is unchanged.
- **Open points:** fix the sentence in the notebook, and print `importance.tail(15)` so that the numbers are in an output.

## Case 19: the report described a protocol and figures the notebook does not have

- **Category:** Text accuracy
- **Status:** Fixed (in `report.docx`)
- **Origin:** the previous text of `report.docx`. TODO: author, tool, prompt
- **Caught by:** Claude on 2026-12-10, comparing each number and each protocol statement of the report with the notebook outputs.
- **Flaw:** the report gave 127,730 riders as the modelling set and 56 % slightly injured, said 2024 was used to tune hyperparameters, said cross-validation was grouped by accident, promised feature-group ablations, and listed ordinal metrics; the notebook uses 126,753 riders after the filter on sex (93,410 train, 16,843 validation), 57.2 % slight, year-ordered cross-validation inside 2019–2023 with 2024 as a check, and had no ablation. It also contained the baseline section twice and an empty work plan.
- **Before:** "2024 serves as the validation set for hyperparameter tuning"; "cross-validation grouped by accident"; "127,730 instances".
- **After:** the report states the protocol of the notebook, takes its numbers from the saved outputs, and the ablation was run (`notebooks/ablation_groups.py`; with all variables it reproduces the notebook's 0.513).
- **Effect:** the report answers the research question with a measured comparison instead of a promise.
- **Open points:** the "Initial Work Plan" section was empty and was dropped; the team decides whether to restore it. The 112,119 accidents of the old text could not be checked against an output and were removed.

## Case 20 and more: TODO

Each member should have at least one case of their own. Note it when it happens: prompt, wrong output, how it was detected, fixed version. Add a line to the overview table.
