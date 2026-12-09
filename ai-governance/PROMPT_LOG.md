# PROMPT_LOG (DRAFT)

Guidelines: 3 to 5 critical interactions (feature engineering and leakage, statistical tests and assumptions, model selection and metrics). Every member needs an entry of their own.

AI use declaration: Claude (Claude Code) was used to review the project documents and notebooks and to draft this folder. TODO: each member lists the other AI tools they used and for what.

## Reading guide

- **Prompt used** is the prompt as sent, lightly edited for readability: spelling, grammar, line breaks and translation into English. No instruction or constraint was added; context taken from earlier in the same chat is marked *Context*. The team did not know at first that the prompts would be submitted, so the originals are informal. They are kept word for word under *Original wording*, except for entries 4 and 13, whose originals are in Mouad's chat history.
- **Sturdier version** (folded under each entry) is a suggestion written afterwards. It was **never sent to an AI** and is not part of the log. It shows how the same request would be asked with context, constraints and a checkable answer.
- Categories: **L** leakage and features, **S** statistical checks, **M** model and metric choice, **R** review.

A sturdy prompt has five parts: **Context** (data, split, target, cell), **Task** (one verb, one object), **Constraints** (rules of `RULES.md`: training years only, no 2025, fit inside the pipeline, forbidden columns), **Before** (assumptions and leakage risks listed first), **After** (what was run, what was not verified).

## Overview

| # | Author | Date | Cat. | Topic | Guardrails in the prompt | Audit cases | Human check |
|---|---|---|---|---|---|---|---|
| 1 | Géraud | 2026-12-08 | R | Review of the Drive folder | none | 1 | Géraud |
| 2 | Géraud | 2026-12-08 | M | Notebook structure, models to add | structure only | none | Géraud |
| 3 | Géraud | 2026-12-08 | L, M | First implementation of the pipeline | refers to assignment and rules | 4, 5, 6 | Géraud |
| 4 | Mouad | 2026-11-23 | L | Building the dataset from the four BAAC tables | scope and target | 15, 16, 17 | Mouad |
| 5 | Abdessamad | TODO | TODO | TODO | TODO | TODO | TODO |
| 6 | Anaïs | 2026-12-09 | L | Leakage warning of section 2.3 | none | 6, 14 | Anaïs |
| 8 | Anaïs | 2026-12-09 | S | Extreme values | none | 10, 11, 14 | Anaïs |
| 9 | Anaïs | 2026-12-09 | R | A statement of the map analysis | none | 9 | Anaïs |
| 10 | Anaïs | 2026-12-09 | M | Model selection rule | none | 4, 13 | Anaïs |
| 11 | Anaïs | 2026-12-09 | M | Is the random forest the most interpretable? | none | 13 | Anaïs |
| 12 | Géraud | 2026-12-09 | M | Apply the tie rule in the code | none | 4 | TODO |
| 13 | Mouad | 2026-12-08 | S | Interactive maps of the accidents | example project, interactive maps | 8, 9 | Mouad |

All entries: tool Claude. There is no entry 7 (numbers kept so `AI_AUDIT.md` references stay valid). Entry 5 is reserved for Abdessamad.

**Possible shortlist to submit (the team decides):** 3, 6, 8, 10, 11.

---

## Entry 1: project review

**Géraud · 2026-12-08 · Claude · R**

**Prompt used**
> Look at the project in my Drive folder "ESILV/MachineLearningProject": the documents, the notebook and the CSV.

<details><summary>Original wording, exactly as sent</summary>

> tu peux regarder dans mon drive "ESILV/MachineLearningProject" pour le projet, les documents, le notebook et le csv
</details>

| | |
|---|---|
| Guardrails given | none |
| Output | the merged notebook treats BAAC integer codes as numbers, the other notebook converts them to categories (AUDIT case 1) |
| Limits | nothing re-run; only about the first 5,000 lines of the CSV visible |
| Human verification | Géraud |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Context:** Drive folder ESILV/MachineLearningProject (brief, notebooks, `riders_2019_2025.csv`).
> **Task:** read-only review. For each notebook, say how BAAC codes, missing values and the train/validation/test split are handled.
> **Constraints:** read `RULES.md` first; change nothing; do not load or score 2025 rows.
> **After:** a table of findings (file, cell, quote), then what you could not check.

*Why: no read-only instruction, no rules, no output format; the AI chose what to look at.*
</details>

## Entry 2: notebook restructuring

**Géraud · 2026-12-08 · Claude · M**

**Prompt used** (excerpt)
> Rework the model part of the notebook into:
> 1. a section that analyses the input data;
> 2. the models;
> 3. the run: assign the data, fit the model, store the results in a dict;
> 4. a section to read the results, with plots.
>
> Add a decision tree, a random forest and an SVM. Describe the variables with distribution plots and a correlation matrix.

<details><summary>Original wording, exactly as sent</summary>

> Remanier la partie model [...] une section analyse des données d'entrée, des modèles et ensuite le lancement (assignation donnée -> moulage du modèle -> sortie des résultats dans un dict) puis zone de lecture/graphique des results. Rajouter decision tree, random forest, svm. Description des variables : graph de repartition, matrice de corrélation
</details>

| | |
|---|---|
| Guardrails given | structure of the pipeline only |
| Output | proposal only, no code. Linear SVM (a kernel SVM is slow on about 94,000 training rows), Spearman for numeric and Cramér's V for categorical variables, tuning on 2019–2023 with year-ordered folds, 2025 untouched |
| Human verification | Géraud |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Context:** 127,730 riders, target `severity_4`, train 2019–2023, validation 2024, test 2025.
> **Task:** propose, without code, a notebook structure: (1) input data analysis on training years, (2) model definitions: dummy, logistic regression, decision tree, random forest, SVM, (3) one loop fitting each model inside a `Pipeline` and storing results in a dict, (4) result plots.
> **Constraints:** class weights; year-ordered cross-validation inside 2019–2023; 2025 untouched.
> **Before:** list assumptions, leakage risks and the training cost of each model on about 94,000 rows.

*Why: structure only; no data scope, no cost limit, no leakage check.*
</details>

## Entry 3: first implementation of the pipeline

**Géraud · 2026-12-08 · Claude · L, M**

**Prompt used**
> It was definitely done with AI.
> So can we now do the tasks I listed at the start, following the assignment and its rules?

<details><summary>Original wording, exactly as sent</summary>

> Ca a été fait avec IA c'est sur.
> On peut donc faire les tâches que j'avais dit au début par rapport à l'énoncé et en respectant les règles ?
</details>

| | |
|---|---|
| Guardrails given | reference to the assignment and its rules; the task list of entry 2 |
| Decisions taken by the AI | preprocessing and feature selection inside the pipeline, fitted on training folds only; tuning and model choice by year-ordered folds on 2019–2023, 2024 as check, 2025 unused; BAAC codes one-hot encoded; `dep`, `secu1`–`secu3` and duplicate columns left out; speed limit outside 5–130 and lanes outside 1–12 set to missing; class weights |
| Output | `notebooks/Motorcyclist_Severity.ipynb`. Validation 2024 macro-F1: dummy 0.178, logistic regression 0.472, decision tree 0.448, random forest 0.525, linear SVM 0.525 |
| Flaws seen afterwards | AUDIT cases 4, 5, 6 |
| Human verification | Géraud |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Task:** implement the structure agreed in entry 2 in `notebooks/Motorcyclist_Severity.ipynb`.
> **Constraints:** sections 2 to 5 of `RULES.md`. One-hot encode BAAC codes. Fit imputation, scaling, encoding and feature selection inside the `Pipeline`. Never put riders of one accident on both sides of a split. Report macro-F1, balanced accuracy, one-vs-rest ROC-AUC, recall for hospitalised and killed, confusion matrices, and train, cross-validation and validation scores.
> **Before:** for each feature, say when it is recorded and whether the outcome can influence it (flag safety equipment).
> **After:** say what you ran and what you did not verify.

*Why: "following the rules" without naming them; the AI had to guess which ones matter.*
</details>

## Entry 4: building the dataset from the four BAAC tables

**Mouad · 2026-11-23 · Claude · L**

**Prompt used** (three messages in a row)
> *Context given earlier in the same chat:* we chose the motorcycle subject: predict the injury severity of motorcyclists in French road accidents, from the BAAC data on data.gouv.fr, which includes the GPS position of each accident.
>
> Which of the offered CSV files should we use?
>
> Yes, write the notebook.
>
> We will predict the 4 severity classes.

| | |
|---|---|
| Guardrails given | scope set by Mouad: motorcyclists only, BAAC files offered on data.gouv.fr; target fixed to the 4 severity classes. No constraint on the joins or on leakage |
| Decisions taken by the AI | one row per rider: driver or passenger (`catu` 1 or 2) of a powered two-wheeler (`catv` 2, 30–34), metropolitan France; pedestrians hit by a motorcycle removed (6,306); one `lieux` row per accident (highest speed limit) plus `n_roads`; ids normalised (`Accident_Id` in 2022, non-breaking spaces in 2025); `grav` remapped to `severity_4`; train 2019–2023, validation 2024, test 2025 |
| Output | `01_data_loading.ipynb` (downloads the 28 CSV files, joins them, writes `riders_2019_2025.csv`): 139,072 drivers and passengers before and after the joins, 127,730 riders in the final file. Its join code is now cell 4 of `notebooks/Motorcyclist_Severity.ipynb` |
| Flaws seen afterwards | AUDIT cases 15, 16, 17 |
| Limits | the merges did not check key uniqueness until 2026-12-08 (AUDIT case 15); `01_data_loading.ipynb` itself is not in the repository |
| Human verification | Mouad |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Context:** BAAC 2019–2025 (data.gouv.fr), four tables per year: `caract`, `lieux`, `vehicules`, `usagers`. Target `grav`.
> **Task:** a notebook that builds one row per rider: driver or passenger (`catu` 1 or 2) of a powered two-wheeler (`catv` 2, 30–34), metropolitan France.
> **Constraints:** start from `usagers` and join the other tables with `validate="many_to_one"`; `lieux` has several rows per accident since 2023; the id columns are not written the same way every year; `grav` codes are not in severity order (1 unhurt, 2 killed, 3 hospitalised, 4 slight).
> **After:** print the number of rows after each step, so that no row is lost or duplicated.

*Why: no definition of a row and no expected counts; a merge that duplicates or drops rows runs without any error.*
</details>

## Entry 5: TODO (Abdessamad)

TODO: exact prompt, date, tool, guardrails, output, limits, human verification.

## Entry 6: leakage warning of section 2.3

**Anaïs · 2026-12-09 · Claude · L**

**Prompt used**
> There is a data leakage warning at the end of section 2.3. Should we take it into account?

<details><summary>Original wording, exactly as sent</summary>

> there is a data leakage warning at the end of the 2.3 part, is it to take into account ?
</details>

| | |
|---|---|
| Guardrails given | none; the notebook was attached |
| Output | figures recomputed from the CSV (659 training riders with no recorded sex, all unhurt; missing trip purpose 87 %; missing age 85 %). Advice: remove riders with no recorded sex before the split, then re-check trip purpose and age. Applied: `df = df[df["sexe"].notna()]` (AUDIT case 6) |
| Limits | figures computed outside the notebook; the AI also looked at validation and test years (AUDIT case 14) |
| Human verification | Anaïs |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Context:** the attached notebook, warning at the end of section 2.3.
> **Task:** using training years 2019–2023 only, recompute the figures quoted in the warning. For each variable concerned, say when it is recorded and whether the outcome can influence it. Propose options (remove the records, remove the missing indicator, keep) and the check that would compare them on validation 2024.
> **Constraints:** do not load 2025 rows.
> **After:** list the figures you could not reproduce.

*Why: no scope on the data the AI could open (leads to AUDIT case 14); no request to compare options.*
</details>

## Entry 8: extreme values

**Anaïs · 2026-12-09 · Claude · S**

**Prompt used**
> Check the surprising values, and check that the notebook handles extreme values correctly.

<details><summary>Original wording, exactly as sent</summary>

> fais la vérification pour les valeurs étonnantes et vérifie également que les valeurs extrêmes sont correctement gérées dans le notebook
</details>

| | |
|---|---|
| Guardrails given | none |
| Output | `nbv = 12` concerns 40 riders (36 accidents), mostly Île-de-France motorways; 11 riders doubtful (municipal or departmental roads at 50 km/h or less), not confirmable. Rules on `vma` and `nbv` correct; `n_vehicles` (maximum 11) had no treatment; "robust to outliers" about the standardisation is wrong (AUDIT cases 10, 11) |
| Limits | checked on the whole CSV, 2025 rows included (AUDIT case 14); nothing re-run in the notebook |
| Human verification | Anaïs |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Task:** for each numeric feature, give minimum, maximum and quantiles on the training years, the domain rule applied in the notebook, the number of riders it affects, and whether the model or the scaler is sensitive to it.
> **Constraints:** training years only; change nothing in the notebook; propose fixes with counts.
> **After:** list the values you could not confirm with the data.

*Why: "surprising" and "correct" are undefined; no scope, no output format.*
</details>

## Entry 9: check of a statement of the map analysis

**Anaïs · 2026-12-09 · Claude · R**

**Prompt used**
> Verify the figures in the first item of "What the maps show".

<details><summary>Original wording, exactly as sent</summary>

> verify the data of the first item in "What the maps show"
</details>

| | |
|---|---|
| Guardrails given | none |
| Output | figures match the CSV except "two riders out of three" (69.1 %); the list of cities is only partly supported (AUDIT case 9) |
| Limits | department counts only, no commune level; not fixed in the notebook yet |
| Human verification | Anaïs |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Task:** check each figure of the first item of "What the maps show" against `riders_2019_2025.csv`, training years, with the same filters as the map cell. Give, per figure: text value, recomputed value, match or not.
> **Constraints:** do not load 2025 rows.
> **After:** say what cannot be verified at department level (communes).

*Why: the data the figures must be checked against was not defined.*
</details>

## Entry 10: model selection rule

**Anaïs · 2026-12-09 · Claude · M**

**Prompt used**
> We choose the model on two criteria:
> 1. its ability to identify each accident correctly (we are not looking for the most severe accidents in particular);
> 2. its ability to identify accident factors.

<details><summary>Original wording, exactly as sent</summary>

> nous faisons le choix du modele en fonction de sa capacité à correctement identifier chaque accident (on ne cherche pas les accidents les plus graves en particulier) et sa capacité à identifier des facteurs d'accident
</details>

| | |
|---|---|
| Guardrails given | none |
| Decisions taken by the AI | macro-F1 fits the first criterion, so `scoring="f1_macro"` is kept and nothing is retrained; recall on killed riders stays a reported figure, not a selection criterion; permutation importance on the model ranked first answers the second criterion; on a tie, keep the most interpretable model |
| Output | the team wrote the rule in the notebook and added the permutation importance cell (top variables `opp_group`, `obsm`, `agg`, from a screenshot of the output on validation 2024) |
| Limits | the code that picks the best model is unchanged, so the tie rule is not applied (AUDIT case 4); the README still says recall on killed riders matters |
| Human verification | Anaïs |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Context:** selection criteria: (1) identify each class correctly, no priority on the most severe; (2) identify accident factors.
> **Task:** say whether the current tuning and selection code match these criteria; what must change in the code if not; how a tie is defined and broken (for example within one standard deviation of the cross-validation scores); how recall on killed riders is reported.
> **Constraints:** selection on cross-validation inside 2019–2023, 2024 as check, 2025 untouched.
> **After:** point to the lines of code that apply the rule.

*Why: a criterion was stated, but no request to check it against the code, to define a tie, or to say what changes.*
</details>

## Entry 11: is the random forest the most interpretable?

**Anaïs · 2026-12-09 · Claude · M**

**Prompt used**
> Is the random forest the most interpretable model?

<details><summary>Original wording, exactly as sent</summary>

> est-ce que random forest est le plus interprétable ?
</details>

| | |
|---|---|
| Guardrails given | none |
| Output | no. The decision tree and the linear models are more readable; permutation importance works with any model; on a tie keep the linear SVM, with logistic regression as a check (AUDIT case 13) |
| Limits | general knowledge, no project output; the tie margin (one standard deviation of the cross-validation scores) was not computed |
| Human verification | Anaïs |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Task:** compare the four models on interpretability for identifying accident factors: what each gives (coefficients, tree rules, permutation importance) and the caveats (correlated one-hot variables; the random forest overfits, 0.63 on training against 0.51 in cross-validation). Say which claims come from project outputs and which from general knowledge. Recommend a tie rule and how to check it.

*Why: a yes/no question lets the AI answer from general knowledge without separating it from project results.*
</details>

## Entry 12: apply the tie rule in the code

**Géraud · 2026-12-09 · Claude · M**

**Prompt used** (answer to the AI's offer to fix the two typos and the tie rule in the code)
> Yes, fix it.

<details><summary>Original wording, exactly as sent</summary>

> Oui, corrige
</details>

| | |
|---|---|
| Guardrails given | none beyond the offer made by the AI |
| Decisions taken by the AI | a tie means within one standard deviation of the top cross-validation macro-F1; among tied models keep the first of Linear SVM, Logistic regression, Decision tree, Random forest. Both choices are assumptions, not team decisions |
| Output | cell 5.5 of the notebook changed, typos of the 5.1 observation fixed (AUDIT case 4) |
| Limits | notebook not re-run, so saved outputs and the 5.5 texts are stale; logic checked only with made-up scores |
| Human verification | TODO |

## Entry 13: interactive maps of the accidents

**Mouad · 2026-12-08 · Claude · S**

**Prompt used** (four messages in a row)
> *Context:* the rider dataset of entry 4 and the group notebook.
>
> This one is about something we have not done yet: analysing the data on maps. Make maps of France to analyse the accidents, and add them to the notebook.
>
> Can we have maps like the ones in a project I already did? https://github.com/GeraudBertrand/ESILV_Python
>
> Keep only the map of riders hospitalised or killed, not the killed-only one, and make the heatmaps too.
>
> Not heatmaps: I want the maps we already have to be interactive.

| | |
|---|---|
| Guardrails given | an example project to follow; only the hospitalised-or-killed map by department; the maps must be interactive |
| Decisions taken by the AI | plotly for the interactive maps; training years only (2019–2023); one map of every rider coloured by severity, filterable by class; one map by department of the share hospitalised or killed, with 95 % Wilson intervals on hover; comparison inside and outside built-up areas (`agg`); the department is not added as a one-hot feature |
| Output | section 0.2 of `Motorcyclist_Severity_Dataset_Baseline.ipynb` (group Drive), later merged into `notebooks/Motorcyclist_Severity.ipynb`. 25.5 % hospitalised or killed inside built-up areas against 53.0 % outside; from 6.4 % in Paris to 79.5 % in Dordogne (training years, before the sex filter of AUDIT case 6) |
| Flaws seen afterwards | AUDIT case 9 (a sentence of "What the maps show" written by the AI does not match the data), case 8 (map outlines download on a fresh clone) |
| Limits | a killed-only map was made at first and removed at Mouad's request; heatmaps were added, then removed when Mouad said he wanted the existing maps to be interactive. Part of the gap between departments may come from how accidents are recorded, which the data cannot show |
| Human verification | Mouad |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Context:** `riders_2019_2025.csv`, target `severity_4`, train 2019–2023, validation 2024, test 2025.
> **Task:** interactive maps (plotly) of motorcyclist accidents in metropolitan France: one map with every rider coloured by severity, which can be zoomed and filtered by class; one map by department of the share hospitalised or killed, with the numbers on hover.
> **Constraints:** training years only, 2024 and 2025 not loaded; 95 % confidence intervals, because some departments have few riders; compare inside and outside built-up areas (`agg`).
> **After:** check each figure written in the text against the output of the map cell.

*Why: "maps to analyse the accidents" does not say which years, which rate, or how to show that a small department is less reliable.*
</details>

---

## Template for the next high-stakes prompt (NOT USED YET, do not count it as an entry)

> **Context:** 127,730 riders, one row per rider, target `severity_4` (4 ordered classes, "killed" 3.7 %). Split by year: train 2019–2023, validation 2024, test 2025.
> **Task:** [name the model and the features].
> **Constraints:** BAAC integer codes are nominal; fit imputers, encoders, scalers and feature selection on training folds only; never use `grav`, `severity_label` or `severe` as features; do not touch 2025; report macro-F1 and per-class recall, not accuracy alone.
> **Before writing code,** list the assumptions and the leakage risks. **After,** say how to check each one.
