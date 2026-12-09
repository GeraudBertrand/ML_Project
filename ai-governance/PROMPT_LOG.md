# PROMPT_LOG (DRAFT)

Guidelines: 3 to 5 critical interactions (feature engineering and leakage, statistical tests and assumptions, model selection and metrics). Every member needs an entry of their own.

AI use declaration: Claude (Claude Code) was used to review the project documents and notebooks and to draft this folder. TODO: each member lists the other AI tools they used and for what.

## Reading guide

- **Prompt** is the English version of the prompt. The words actually typed are kept unchanged under *Original wording, exactly as sent*.
- **Sturdier version** (folded under each entry) is a suggestion written afterwards. It was **never sent to an AI** and is not part of the log. It shows how the same request would be asked with context, constraints and a checkable answer.
- **Guardrails** has two parts: what the wording of the prompt itself stated, and the rules of `RULES.md` that apply to the topic. The second part is what the work had to respect; it is not claimed to have been in the prompt.
- **Human verification** is a checklist for a person. Status is PENDING until the verifier ticks the boxes and signs. The AI does not decide it: when a verifier states in chat that the check was done, the AI only records that statement and says so in the field. An earlier name in this field is kept as *author-side mark*.
- Categories: **L** leakage and features, **S** statistical checks, **M** model and metric choice, **R** review.

A sturdy prompt has five parts: **Context** (data, split, target, cell), **Task** (one verb, one object), **Constraints** (rules of `RULES.md`: training years only, no 2025, fit inside the pipeline, forbidden columns), **Before** (assumptions and leakage risks listed first), **After** (what was run, what was not verified).

## Overview

| # | Author | Date | Cat. | Topic | Guardrails applied (RULES.md) | Audit cases | Human check (Géraud) |
|---|---|---|---|---|---|---|---|
| 1 | Géraud | 2026-12-08 | R | Review of the Drive folder | read-only; training years; no 2025 | 1 | verified (Géraud) |
| 2 | Géraud | 2026-12-08 | M | Notebook structure, models to add | Pipeline, baselines, year-ordered CV, no 2025 | none | verified (Géraud) |
| 3 | Géraud | 2026-12-08 | L, M | First implementation of the pipeline | no forbidden column, fit in Pipeline, full metrics | 4, 5, 6 | verified (Géraud) |
| 4 | Mouad | 2026-11-23 | L | Building the dataset from the four BAAC tables | one row per rider, no duplicates, split by year | 15, 16, 17 | verified (Géraud) |
| 6 | Anaïs | 2026-12-09 | L | Leakage warning of section 2.3 | training years; when recorded, outcome influence | 6, 14 | verified (Géraud) |
| 8 | Anaïs | 2026-12-09 | S | Extreme values | training years; fixed domain rules | 10, 11, 14 | verified (Géraud) |
| 9 | Anaïs | 2026-12-09 | R | A statement of the map analysis | figures checked on training years; association only | 9 | verified (Géraud) |
| 10 | Anaïs | 2026-12-09 | M | Model selection rule | year-ordered CV, macro-F1 plus recalls, no 2025 | 4, 13 | verified (Géraud) |
| 11 | Anaïs | 2026-12-09 | M | Is the random forest the most interpretable? | project outputs vs general knowledge | 13 | verified (Géraud) |
| 12 | Géraud | 2026-12-09 | M | Apply the tie rule in the code | change only what was asked; not re-run stated | 4 | verified (Géraud) |
| 13 | Mouad | 2026-12-08 | S | Interactive maps of the accidents | training years; association only; no extra library | 8, 9 | verified (Géraud) |

All entries: tool Claude. There is no entry 7 (numbers kept so `AI_AUDIT.md` references stay valid). Entry 5 is reserved for Abdessamad.

**Possible shortlist to submit (the team decides):** 3, 6, 8, 10, 11.

---

## Entry 1: project review

**Géraud · 2026-12-08 · Claude · R**

**Prompt**
> The project folder "ESILV/MachineLearningProject" in my Drive holds the project documents, the notebook and the CSV. look at the project in that folder: the documents, the notebook and the CSV.

<details><summary>Original wording, exactly as sent</summary>

> Le dossier de projet « ESILV/MachineLearningProject » dans mon Drive contient les documents du projet, le notebook et le fichier CSV. Consultez le projet dans ce dossier : les documents, le notebook et le fichier CSV.
</details>

| | |
|---|---|
| Guardrails | **In the prompt:** nothing explicit in the wording. **Applying (RULES.md):** read-only review; explore training years only and never load or score 2025 (§2); judge the code against the rules on nominal codes (§4) and forbidden columns (§3) |
| Output | the merged notebook treats BAAC integer codes as numbers, the other notebook converts them to categories (AUDIT case 1) |
| Limits | nothing re-run; only about the first 5,000 lines of the CSV visible |
| Human verification | Author-side mark: Géraud. **Verifier: Géraud · Status: VERIFIED by hand (declared by Géraud in chat on 2026-12-09, boxes ticked by Claude on his instruction)**<br>☑ the notebooks named exist in the Drive folder and the finding on codes read as numbers matches the before-code of AUDIT case 1<br>☑ the Drive revision history shows no file changed by the AI on 2026-12-08<br>Signed: Géraud, 2026-12-09 |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Context:** Drive folder ESILV/MachineLearningProject (brief, notebooks, `riders_2019_2025.csv`).
> **Task:** read-only review. For each notebook, say how BAAC codes, missing values and the train/validation/test split are handled.
> **Constraints:** read `RULES.md` first; change nothing; do not load or score 2025 rows.
> **After:** a table of findings (file, cell, quote), then what you could not check.

*Why: no read-only instruction, no rules, no output format; the AI chose what to look at.*
</details>

## Entry 2: notebook restructuring

**Géraud · 2026-12-08 · Claude · M**

**Prompt**
> The notebook already has a model section; we want it clearer and with more models.
> Rework the model part of the notebook into:
> 1. a section that analyses the input data;
> 2. the models;
> 3. the run: assign the data, fit the model, store the results in a dict;
> 4. a section to read the results, with plots.
>
> Add a decision tree, a random forest and an SVM. Describe the variables with distribution plots and a correlation matrix.

<details><summary>Original wording, exactly as sent</summary>

> Le cahier de notes comporte déjà une section consacrée aux modèles ; nous souhaitons la rendre plus claire et y inclure davantage de modèles.
> Refontez la partie « modèles » du cahier de notes comme suit :
> 1. une section qui analyse les données d'entrée ;
> 2. les modèles ;
> 3. l'exécution : affectez les données, ajustez le modèle, stockez les résultats dans un dictionnaire ;
> 4. une section pour lire les résultats, avec des graphiques.
>
> Ajoutez un arbre de décision, une forêt aléatoire et un SVM. Décrivez les variables à l'aide de graphiques de distribution et d'une matrice de corrélation.

Traduit avec DeepL.com (version gratuite)
</details>

| | |
|---|---|
| Guardrails | **In the prompt:** structure of the pipeline only. **Applying (RULES.md):** models and preprocessing inside one `Pipeline` (§3); dummy and logistic regression kept as baselines, class weights (§4); year-ordered cross-validation inside 2019–2023, 2025 untouched (§2); ask before adding a library (§5) |
| Output | proposal only, no code. Linear SVM (a kernel SVM is slow on about 94,000 training rows), Spearman for numeric and Cramér's V for categorical variables, tuning on 2019–2023 with year-ordered folds, 2025 untouched |
| Human verification | Author-side mark: Géraud. **Verifier: Géraud · Status: VERIFIED by hand (declared by Géraud in chat on 2026-12-09, boxes ticked by Claude on his instruction)**<br>☑ the proposal matches the sections now in the notebook (0 to 5)<br>☑ the linear SVM choice is justified by the training size (93,410 training riders in the current notebook)<br>☑ Spearman and Cramér's V are in section 2.4<br>Signed: Géraud, 2026-12-09 |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Context:** 127,730 riders, target `severity_4`, train 2019–2023, validation 2024, test 2025.
> **Task:** propose, without code, a notebook structure: (1) input data analysis on training years, (2) model definitions: dummy, logistic regression, decision tree, random forest, SVM, (3) one loop fitting each model inside a `Pipeline` and storing results in a dict, (4) result plots.
> **Constraints:** class weights; year-ordered cross-validation inside 2019–2023; 2025 untouched.
> **Before:** list assumptions, leakage risks and the training cost of each model on about 94,000 rows.

*Why: structure only; no data scope, no cost limit, no leakage check.*
</details>

## Entry 3: first implementation of the pipeline

**Géraud · 2026-12-08 · Claude · L, M**

**Prompt**
> The existing notebook code was written with AI. At the start of the chat I gave a list of tasks (the restructuring of entry 2). The assignment and the project rules exist and must be followed. Now carry out the tasks I listed at the start, following the assignment and its rules.

<details><summary>Original wording, exactly as sent</summary>

> Le code actuel du cahier d'exercices a été rédigé à l'aide de l'IA. Au début de la conversation, je t'ai fourni une liste de tâches (la restructuration de l'entrée n° 2). Le sujet et les règles du projet sont définis et doivent être respectés. Réalise maintenant les tâches que j'ai énumérées au début, en respectant le sujet et ses règles.

</details>

| | |
|---|---|
| Guardrails | **In the prompt:** reference to the assignment and its rules; the task list of entry 2. **Applying (RULES.md):** no forbidden feature: `grav`, `severity_4`, `severity_label`, `severe`, identifiers, `split` (§3); everything fitted inside the `Pipeline` on training folds (§3); one-hot encoding of BAAC codes and the full metric list, not accuracy alone (§4); `SEED = 42`, relative paths, English (§5) |
| Decisions taken by the AI | preprocessing and feature selection inside the pipeline, fitted on training folds only; tuning and model choice by year-ordered folds on 2019–2023, 2024 as check, 2025 unused; BAAC codes one-hot encoded; `dep`, `secu1`–`secu3` and duplicate columns left out; speed limit outside 5–130 and lanes outside 1–12 set to missing; class weights |
| Output | `notebooks/Motorcyclist_Severity.ipynb`. Validation 2024 macro-F1: dummy 0.178, logistic regression 0.472, decision tree 0.448, random forest 0.525, linear SVM 0.525 |
| Flaws seen afterwards | AUDIT cases 4, 5, 6 |
| Human verification | Author-side mark: Géraud. **Verifier: Géraud · Status: VERIFIED by hand (declared by Géraud in chat on 2026-12-09, boxes ticked by Claude on his instruction)**<br>☑ the scores quoted come from the 2026-12-08 run; they differ from the current notebook, which drops riders with no sex and `n_roads`<br>☑ each decision listed is in the code (`Pipeline`, one-hot, `DROPPED`, `class_weight`)<br>☑ no forbidden column in `FEATURES` (checklist §7 of `RULES.md`)<br>Signed: Géraud, 2026-12-09 |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Task:** implement the structure agreed in entry 2 in `notebooks/Motorcyclist_Severity.ipynb`.
> **Constraints:** sections 2 to 5 of `RULES.md`. One-hot encode BAAC codes. Fit imputation, scaling, encoding and feature selection inside the `Pipeline`. Never put riders of one accident on both sides of a split. Report macro-F1, balanced accuracy, one-vs-rest ROC-AUC, recall for hospitalised and killed, confusion matrices, and train, cross-validation and validation scores.
> **Before:** for each feature, say when it is recorded and whether the outcome can influence it (flag safety equipment).
> **After:** say what you ran and what you did not verify.

*Why: "following the rules" without naming them; the AI had to guess which ones matter.*
</details>

## Entry 4: building the dataset from the four BAAC tables

**Mouad · 2026-11-23 · Claude · L**

**Prompt, three messages in a row**
> **Context given earlier in the same chat:** we chose the motorcycle subject: predict the injury severity of motorcyclists in French road accidents, from the BAAC data on data.gouv.fr, which includes the GPS position of each accident.
>
> 1. Which of the offered CSV files should we use?
> 2. Yes, write the notebook.
> 3. We will predict the 4 severity classes.

<details><summary>Original wording, exactly as sent</summary>

> dit moi quelle fichiers csv on doit prendre sur ceux proposés
>
> Oui, le notebook
>
> on va faire les 4 classes
</details>

| | |
|---|---|
| Guardrails | **In the prompt:** nothing explicit; the problem (severity of motorcyclists, BAAC data) had been framed earlier in the same chat. **Applying (RULES.md):** one row per rider, no duplicated row (joins checked as many-to-one); `grav` and its derivatives never used as features (§3); riders of one accident stay in the same split and the split is by year (§2); only the built CSV is committed from `data/` (§2) |
| Decisions taken by the AI | one row per rider: driver or passenger (`catu` 1 or 2) of a powered two-wheeler (`catv` 2, 30–34), metropolitan France; pedestrians hit by a motorcycle removed (6,306); one `lieux` row per accident (highest speed limit) plus `n_roads`; ids normalised (`Accident_Id` in 2022, non-breaking spaces in 2025); `grav` remapped to `severity_4`; train 2019–2023, validation 2024, test 2025 |
| Output | `01_data_loading.ipynb` (downloads the 28 CSV files, joins them, writes `riders_2019_2025.csv`): 139,072 drivers and passengers before and after the joins, 127,730 riders in the final file. Its join code is now cell 4 of `notebooks/Motorcyclist_Severity.ipynb` |
| Flaws seen afterwards | AUDIT cases 15, 16, 17 |
| Limits | the merges did not check key uniqueness until 2026-12-08 (AUDIT case 15); `01_data_loading.ipynb` itself is not in the repository |
| Human verification | **Verifier: Géraud · Status: VERIFIED by hand (declared by Géraud in chat on 2026-12-09, boxes ticked by Claude on his instruction)**<br>☑ 139,072 and 127,730 match the build cell output and the row count of the CSV<br>☑ the joins use `validate="many_to_one"` (AUDIT case 15)<br>☑ the absence of `01_data_loading.ipynb` from the repository is accepted as a limit<br>Signed: Géraud, 2026-12-09 |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Context:** BAAC 2019–2025 (data.gouv.fr), four tables per year: `caract`, `lieux`, `vehicules`, `usagers`. Target `grav`.
> **Task:** a notebook that builds one row per rider: driver or passenger (`catu` 1 or 2) of a powered two-wheeler (`catv` 2, 30–34), metropolitan France.
> **Constraints:** start from `usagers` and join the other tables with `validate="many_to_one"`; `lieux` has several rows per accident since 2023; the id columns are not written the same way every year; `grav` codes are not in severity order (1 unhurt, 2 killed, 3 hospitalised, 4 slight).
> **After:** print the number of rows after each step, so that no row is lost or duplicated.

*Why: no definition of a row and no expected counts; a merge that duplicates or drops rows runs without any error.*
</details>

## Entry 5: leakage warning of section 2.3

**Anaïs · 2026-12-09 · Claude · L**

**Prompt**
> The attached notebook ends section 2.3 with a data-leakage warning. Should we take that warning into account ?

<details><summary>Original wording, exactly as sent</summary>

> The attached notebook ends section 2.3 with a data-leakage warning. Should we take that warning into account ?
</details>

| | |
|---|---|
| Guardrails | **In the prompt:** nothing explicit; the notebook was attached. **Applying (RULES.md):** explore on training years only, 2025 not loaded (§2, §3); for each variable, say when it is recorded and whether the outcome can influence it (§3); any record filter is applied before the split and checked on training years |
| Output | figures recomputed from the CSV (659 training riders with no recorded sex, all unhurt; missing trip purpose 87 %; missing age 85 %). Advice: remove riders with no recorded sex before the split, then re-check trip purpose and age. Applied: `df = df[df["sexe"].notna()]` (AUDIT case 6) |
| Limits | figures computed outside the notebook; the AI also looked at validation and test years (AUDIT case 14) |
| Human verification | Author-side mark: Anaïs. **Verifier: Géraud · Status: VERIFIED by hand (declared by Géraud in chat on 2026-12-09, boxes ticked by Claude on his instruction)**<br>☑ 659 riders with no sex, 87 % and 85 % recomputed on training years from the CSV<br>☑ `df = df[df["sexe"].notna()]` is in the notebook<br>☑ the open decision on trip purpose and age is recorded (AUDIT case 6)<br>Signed: Géraud, 2026-12-09 |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Context:** the attached notebook, warning at the end of section 2.3.
> **Task:** using training years 2019–2023 only, recompute the figures quoted in the warning. For each variable concerned, say when it is recorded and whether the outcome can influence it. Propose options (remove the records, remove the missing indicator, keep) and the check that would compare them on validation 2024.
> **Constraints:** do not load 2025 rows.
> **After:** list the figures you could not reproduce.

*Why: no scope on the data the AI could open (leads to AUDIT case 14); no request to compare options.*
</details>

## Entry 8: extreme values

**Anaïs · 2026-12-09 · Claude · S**

**Prompt**
> The project notebook and its data, after the input analysis and the preprocessing were written. Check the surprising values, and check that the notebook handles extreme values correctly.

<details><summary>Original wording, exactly as sent</summary>

> Le notebook du projet et ses données ont été enregistrés après l'analyse des entrées et le prétraitement. Vérifiez les valeurs surprenantes et assurez-vous que le notebook gère correctement les valeurs extrêmes.
</details>

| | |
|---|---|
| Guardrails | **In the prompt:** nothing explicit in the wording. **Applying (RULES.md):** training years only, 2025 not loaded (§2); domain rules are fixed and learn nothing from the data (no leakage); scaling and imputation stay inside the `Pipeline` (§3); change the notebook only on request (§5) |
| Output | `nbv = 12` concerns 40 riders (36 accidents), mostly Île-de-France motorways; 11 riders doubtful (municipal or departmental roads at 50 km/h or less), not confirmable. Rules on `vma` and `nbv` correct; `n_vehicles` (maximum 11) had no treatment; "robust to outliers" about the standardisation is wrong (AUDIT cases 10, 11) |
| Limits | checked on the whole CSV, 2025 rows included (AUDIT case 14); nothing re-run in the notebook |
| Human verification | Author-side mark: Anaïs. **Verifier: Géraud · Status: VERIFIED by hand (declared by Géraud in chat on 2026-12-09, boxes ticked by Claude on his instruction)**<br>☑ 40 riders with `nbv = 12` recomputed on training years<br>☑ the cap on `n_vehicles` is in the building cell (AUDIT case 11)<br>☑ the preprocessing table says "median ignores outliers" (AUDIT case 10)<br>Signed: Géraud, 2026-12-09 |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Task:** for each numeric feature, give minimum, maximum and quantiles on the training years, the domain rule applied in the notebook, the number of riders it affects, and whether the model or the scaler is sensitive to it.
> **Constraints:** training years only; change nothing in the notebook; propose fixes with counts.
> **After:** list the values you could not confirm with the data.

*Why: "surprising" and "correct" are undefined; no scope, no output format.*
</details>

## Entry 9: check of a statement of the map analysis

**Anaïs · 2026-12-09 · Claude · R**

**Prompt**
> The map section of the notebook ends with a text, "What the maps show". Verify the figures in the first item of that text against the data.

<details><summary>Original wording, exactly as sent</summary>

> La partie « Cartes » du cahier se termine par un texte intitulé « Ce que montrent les cartes ». Vérifiez que les chiffres indiqués dans le premier paragraphe de ce texte correspondent bien aux données.
</details>

| | |
|---|---|
| Guardrails | **In the prompt:** nothing explicit in the wording. **Applying (RULES.md):** every figure checked against the output of the cell, on training years (§2); an association is not a cause and the limits of the data are stated (§4); numbers come from an output that was seen (§6) |
| Output | figures match the CSV except "two riders out of three" (69.1 %); the list of cities is only partly supported (AUDIT case 9) |
| Limits | department counts only, no commune level; not fixed in the notebook yet |
| Human verification | Author-side mark: Anaïs. **Verifier: Géraud · Status: VERIFIED by hand (declared by Géraud in chat on 2026-12-09, boxes ticked by Claude on his instruction)**<br>☑ 69.1 % recomputed on training years (68.9 % after the sex filter)<br>☑ the map text still differs from the data, so AUDIT case 9 stays open<br>Signed: Géraud, 2026-12-09 |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Task:** check each figure of the first item of "What the maps show" against `riders_2019_2025.csv`, training years, with the same filters as the map cell. Give, per figure: text value, recomputed value, match or not.
> **Constraints:** do not load 2025 rows.
> **After:** say what cannot be verified at department level (communes).

*Why: the data the figures must be checked against was not defined.*
</details>

## Entry 10: model selection rule

**Anaïs · 2026-12-09 · Claude · M**

**Prompt**
> The notebook compares several models and the team has to state how the final model is chosen. We choose the model on two criteria:
> 1. its ability to identify each accident correctly (we are not looking for the most severe accidents in particular);
> 2. its ability to identify accident factors.

<details><summary>Original wording, exactly as sent</summary>

> Le cahier de travail compare plusieurs modèles et l'équipe doit expliquer comment le modèle final a été choisi. Nous choisissons le modèle en fonction de deux critères :
> 1. sa capacité à identifier correctement chaque accident (nous ne recherchons pas spécifiquement les accidents les plus graves) ;
> 2. sa capacité à identifier les facteurs à l'origine des accidents.
</details>

| | |
|---|---|
| Guardrails | **In the prompt:** nothing explicit in the wording. **Applying (RULES.md):** selection by year-ordered cross-validation inside 2019–2023, 2024 as check, 2025 untouched (§2); macro-F1 reported with recall for hospitalised and killed, never accuracy alone (§4); importances are associations, not causes (§4) |
| Decisions taken by the AI | macro-F1 fits the first criterion, so `scoring="f1_macro"` is kept and nothing is retrained; recall on killed riders stays a reported figure, not a selection criterion; permutation importance on the model ranked first answers the second criterion; on a tie, keep the most interpretable model |
| Output | the team wrote the rule in the notebook and added the permutation importance cell (top variables `opp_group`, `obsm`, `agg`, from a screenshot of the output on validation 2024) |
| Limits | the code that picks the best model is unchanged, so the tie rule is not applied (AUDIT case 4); the README still says recall on killed riders matters |
| Human verification | Author-side mark: Anaïs. **Verifier: Géraud · Status: VERIFIED by hand (declared by Géraud in chat on 2026-12-09, boxes ticked by Claude on his instruction)**<br>☑ `scoring="f1_macro"` is in the training cell<br>☑ the rule written in 5.1 matches the code of 5.5 (tie rule since 2026-12-09)<br>☑ the permutation importance is computed on validation 2024, not on 2025<br>Signed: Géraud, 2026-12-09 |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Context:** selection criteria: (1) identify each class correctly, no priority on the most severe; (2) identify accident factors.
> **Task:** say whether the current tuning and selection code match these criteria; what must change in the code if not; how a tie is defined and broken (for example within one standard deviation of the cross-validation scores); how recall on killed riders is reported.
> **Constraints:** selection on cross-validation inside 2019–2023, 2024 as check, 2025 untouched.
> **After:** point to the lines of code that apply the rule.

*Why: a criterion was stated, but no request to check it against the code, to define a tie, or to say what changes.*
</details>

## Entry 11: is the random forest the most interpretable?

**Anaïs · 2026-12-09 · Claude · M**

**Prompt**
> The models compared are logistic regression, decision tree, random forest and linear SVM; under the rule of entry 10 a tie is broken by interpretability. Is the random forest the most interpretable model ?

<details><summary>Original wording, exactly as sent</summary>

> Les modèles comparés sont la régression logistique, l'arbre de décision, la forêt aléatoire et le SVM linéaire ; selon la règle n° 10, en cas d'égalité, c'est l'interprétabilité qui permet de départager les modèles. La forêt aléatoire est-elle le modèle le plus interprétable ?
</details>

| | |
|---|---|
| Guardrails | **In the prompt:** nothing explicit in the wording. **Applying (RULES.md):** claims from project outputs kept apart from general knowledge (§6); importances computed on validation 2024, not on 2025 (§2); associations, not causes (§4) |
| Output | no. The decision tree and the linear models are more readable; permutation importance works with any model; on a tie keep the linear SVM, with logistic regression as a check (AUDIT case 13) |
| Limits | general knowledge, no project output; the tie margin (one standard deviation of the cross-validation scores) was not computed |
| Human verification | Author-side mark: Anaïs. **Verifier: Géraud · Status: VERIFIED by hand (declared by Géraud in chat on 2026-12-09, boxes ticked by Claude on his instruction)**<br>☑ the readability claims against the course or the model documentation<br>☑ 0.626 on training against 0.509 in cross-validation is the output of cell 5.2<br>☑ the tie margin and the order of models are approved by the team<br>Signed: Géraud, 2026-12-09 |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Task:** compare the four models on interpretability for identifying accident factors: what each gives (coefficients, tree rules, permutation importance) and the caveats (correlated one-hot variables; the random forest overfits, 0.63 on training against 0.51 in cross-validation). Say which claims come from project outputs and which from general knowledge. Recommend a tie rule and how to check it.

*Why: a yes/no question lets the AI answer from general knowledge without separating it from project results.*
</details>

## Entry 12: apply the tie rule in the code

**Géraud · 2026-12-09 · Claude · M**

**Prompt, answer to the AI's offer to fix the two typos and the tie rule in the code**
> Just fix two typos in the notebook and to apply the tie rule of entry 10 in the selection code.

<details><summary>Original wording, exactly as sent</summary>

> Il suffit de corriger deux fautes de frappe dans le cahier et d'appliquer la règle d'égalité prévue à l'entrée n° 10 du code de sélection.
</details>

| | |
|---|---|
| Guardrails | **In the prompt:** nothing explicit beyond the offer made by the AI. **Applying (RULES.md):** change only what was asked (§5); selection on cross-validation, 2025 untouched (§2); say that the notebook was not re-run (§6) |
| Decisions taken by the AI | a tie means within one standard deviation of the top cross-validation macro-F1; among tied models keep the first of Linear SVM, Logistic regression, Decision tree, Random forest. Both choices are assumptions, not team decisions |
| Output | cell 5.5 of the notebook changed, typos of the 5.1 observation fixed (AUDIT case 4) |
| Limits | notebook not re-run, so saved outputs and the 5.5 texts are stale; logic checked only with made-up scores |
| Human verification | **Verifier: Géraud · Status: VERIFIED by hand (declared by Géraud in chat on 2026-12-09, boxes ticked by Claude on his instruction)**<br>☑ the code of cell 5.5 does what the entry says<br>☑ the two typos of 5.1 are fixed<br>☑ the notebook has not been re-run yet, so the 5.5 outputs and texts are still stale<br>Signed: Géraud, 2026-12-09 |

## Entry 13: interactive maps of the accidents

**Mouad · 2026-12-08 · Claude · S**

**Prompt**
> We analysed the data with tables and plots, but not yet on maps.
> 1. Make maps of France to analyse the accidents, and add them to the notebook.
> 2. Not heatmaps: I want the maps we already have to be interactive.

<details><summary>Original wording, exactly as sent</summary>

> Nous avons analysé les données à l'aide de tableaux et de graphiques, mais pas encore sur des cartes.
> 1. Créez des cartes de la France pour analyser les accidents, puis ajoutez-les au cahier.
> 2. Pas de cartes thermiques : je souhaite que les cartes dont nous disposons déjà soient interactives.
</details>

| | |
|---|---|
| Guardrails | **In the prompt:** nothing explicit in the wording. **Applying (RULES.md):** training years only for every map, 2024 and 2025 not loaded (§2); an association is not a cause, and under-reporting or exposure cannot be seen in the data (§4); ask before adding a library such as plotly (§5) |
| Decisions taken by the AI | training years only (2019–2023); one map of every rider coloured by severity, filterable by class; one map by department of the share hospitalised or killed, with 95 % Wilson intervals on hover; comparison inside and outside built-up areas (`agg`); the department is not added as a one-hot feature |
| Output | section 0.2 of `Motorcyclist_Severity_Dataset_Baseline.ipynb` (group Drive), later merged into `notebooks/Motorcyclist_Severity.ipynb`. 25.5 % hospitalised or killed inside built-up areas against 53.0 % outside; from 6.4 % in Paris to 79.5 % in Dordogne (training years, before the sex filter of AUDIT case 6) |
| Flaws seen afterwards | AUDIT case 9 (a sentence of "What the maps show" written by the AI does not match the data), case 8 (map outlines download on a fresh clone) |
| Limits | the first answer also made a killed-only map and heatmaps that were not asked for; both were removed at Mouad's request. Part of the gap between departments may come from how accidents are recorded, which the data cannot show |
| Human verification | **Verifier: Géraud · Status: VERIFIED by hand (declared by Géraud in chat on 2026-12-09, boxes ticked by Claude on his instruction)**<br>☑ the map cell filters on `split == "train"`<br>☑ 25.5 %, 53.0 %, 6.4 % and 79.5 % match the output of the map cells<br>☑ no heatmap or killed-only map is left in the notebook<br>Signed: Géraud, 2026-12-09 |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Context:** `riders_2019_2025.csv`, target `severity_4`, train 2019–2023, validation 2024, test 2025.
> **Task:** interactive maps (plotly) of motorcyclist accidents in metropolitan France: one map with every rider coloured by severity, which can be zoomed and filtered by class; one map by department of the share hospitalised or killed, with the numbers on hover.
> **Constraints:** training years only, 2024 and 2025 not loaded; 95 % confidence intervals, because some departments have few riders; compare inside and outside built-up areas (`agg`).
> **After:** check each figure written in the text against the output of the map cell.

*Why: "maps to analyse the accidents" does not say which years, which rate, or how to show that a small department is less reliable.*
</details>

---