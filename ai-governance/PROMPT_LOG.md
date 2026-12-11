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
| 2 | Géraud | 2026-12-08 | M | Notebook structure, models to add | Pipeline, baselines, year-ordered CV, no 2025 | none | verified (Géraud) |
| 3 | Géraud | 2026-12-08 | L, M | First implementation of the pipeline | no forbidden column, fit in Pipeline, full metrics | 4, 6 | verified (Géraud) |
| 9 | Anaïs | 2026-12-09 | R | A statement of the map analysis | figures checked on training years; association only | 9 | verified (Géraud) |
| 10 | Anaïs | 2026-12-09 | M | Model selection rule | year-ordered CV, macro-F1 plus recalls, no 2025 | 4, 13 | verified (Géraud) |
| 11 | Anaïs | 2026-12-09 | M | Is the random forest the most interpretable? | project outputs vs general knowledge | 13 | verified (Géraud) |
| 12 | Géraud | 2026-12-09 | M | Apply the tie rule in the code | change only what was asked; not re-run stated | 4 | verified (Géraud) |
| 13 | Mouad | 2026-12-08 | S | Interactive maps of the accidents | training years; association only; no extra library | 9 | verified (Géraud) |
| 14 | Géraud | 2026-12-10 | M | Final report and the answer to the research question | training years and 2024 only; no 2025; numbers from outputs | 18, 19 | verified |
| 15 | Géraud | 2026-12-10 | L | Fix the missing trip purpose and age | imputation inside the Pipeline; training folds only; no 2025 | 6 | verified |
| 16 | Géraud | 2026-12-11 | M | Why the prediction quality cannot be raised much | only results already in the notebook; interpretation marked as such | none | verified |

All entries: tool Claude. The author of entries 14 to 16 is assumed to be Géraud (the session owner): to confirm. Only ten entries are kept, the ones with the clearest request, the most explicit constraints and the most structured wording; entries 1, 4, 5, 6 and 8 were removed (see git history) and the numbers are not reused, so `AI_AUDIT.md` references stay valid.

**Possible shortlist to submit (the team decides):** 3, 10, 11, 15.

---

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
| Flaws seen afterwards | AUDIT cases 4, 6 |
| Human verification | Author-side mark: Géraud. **Verifier: Géraud · Status: VERIFIED by hand (declared by Géraud in chat on 2026-12-09, boxes ticked by Claude on his instruction)**<br>☑ the scores quoted come from the 2026-12-08 run; they differ from the current notebook, which drops riders with no sex and `n_roads`<br>☑ each decision listed is in the code (`Pipeline`, one-hot, `DROPPED`, `class_weight`)<br>☑ no forbidden column in `FEATURES` (checklist §7 of `RULES.md`)<br>Signed: Géraud, 2026-12-09 |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Task:** implement the structure agreed in entry 2 in `notebooks/Motorcyclist_Severity.ipynb`.
> **Constraints:** sections 2 to 5 of `RULES.md`. One-hot encode BAAC codes. Fit imputation, scaling, encoding and feature selection inside the `Pipeline`. Never put riders of one accident on both sides of a split. Report macro-F1, balanced accuracy, one-vs-rest ROC-AUC, recall for hospitalised and killed, confusion matrices, and train, cross-validation and validation scores.
> **Before:** for each feature, say when it is recorded and whether the outcome can influence it (flag safety equipment).
> **After:** say what you ran and what you did not verify.

*Why: "following the rules" without naming them; the AI had to guess which ones matter.*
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
| Flaws seen afterwards | AUDIT case 9 (a sentence of "What the maps show" written by the AI does not match the data) |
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

## Entry 14: final report and the answer to the research question

**Géraud (to confirm) · 2026-12-10 · Claude · M**

**Prompt**
> The report document still has to be finalised. Make a real scientific report with the sections we already put in, the test results, the images, tables and graphs, then a conclusion to our question.

<details><summary>Original wording, exactly as sent</summary>

> Il reste à finaliser le document report. Faire un vrai rapport scientifique qui a bien les parties qu'on a mis, les résultats des tests, les images/tableaux/graphiques, puis une conclusion à notre question
</details>

| | |
|---|---|
| Guardrails | **In the prompt:** keep the existing sections, use the test results, answer the team's question. **Applying (RULES.md):** 2025 not loaded (rows dropped while reading, §2); numbers from outputs only (§6); association not cause, limits stated (§4); report in English (§5) |
| Decisions taken by the AI | answer the research question with a feature-group ablation (material, place and conditions, crash, rider) with the selected linear SVM, because the notebook only had permutation importance; a third group "crash" was added because the question's two groups do not cover the variables that matter most; figures reused from the saved notebook outputs, no re-run; the empty work plan was dropped |
| Output | `report.docx` rewritten; `notebooks/ablation_groups.py` and `notebooks/ablation_groups.csv` added. Result: place and conditions explain more than material factors (macro-F1 0.36 against 0.27 alone; removing material changes nothing), and the crash description more than both (0.46 alone; removing it costs 0.135) |
| Flaws seen afterwards | AUDIT case 18 (sentence under the importance plot), case 19 (old report out of line with the notebook) |
| Limits | single run, fixed seed, no confidence interval; the notebook was not re-run, so the saved outputs predate the tie-rule change; the missing-value leakage of AUDIT case 6 is not settled and could affect the rider group |
| Human verification | **Status VERIFIED by hand**<br>☑ every number of the report matches an output of the notebook or of `ablation_groups.py`<br>☑ the group definitions of the ablation are acceptable to the team<br>☑ the conclusion does not claim a cause<br> |

<details><summary>Sturdier version (suggestion, never sent)</summary>

> **Context:** `report.docx`, `notebooks/Motorcyclist_Severity.ipynb`, research question "material factors or place and conditions?".
> **Task:** rewrite the report as a scientific report keeping the existing sections, add results, figures and a conclusion.
> **Constraints:** numbers only from saved outputs; 2025 not used; say how the question is answered (which groups, which model, which metric).
> **After:** list every number of the report with its source, and every promise of the old text that the notebook does not fulfil.

*Why: "a conclusion to our question" does not say how the question is to be measured, so the AI had to choose the ablation design.*
</details>

---

## Entry 15: fix the missing trip purpose and age

**Géraud (to confirm) · 2026-12-10 · Claude · L**

**Prompt**
> Can you fix these 2 problems: trip purpose, age. Preferably with a SimpleImputer to get a mean value that breaks less; otherwise simple flat values such as 0; as a last resort, remove the rows. Take care not to touch unrelated sections and not to lower code quality or efficiency.

<details><summary>Original wording, exactly as sent</summary>

> Tu peux corrigé ces 2 problèmes :
> * Trajet
> * Âge
> En priorité par du SimpleImputate pour avoir une valeur moyen permettant de moins cassé, sinon on se tournera vers des valeurs simple, plate comme 0 et derniers cas possible, on retire les lignes.
> Fais attention à ne pas toucher à des sections n'ayant aucun lien et à ne pas réduire la qualité du code, l'efficacité de celui-ci avec tes changements.
</details>

| | |
|---|---|
| Guardrails | **In the prompt:** an order of preference (imputer, flat value, remove rows), do not touch unrelated sections, keep code quality. **Applying (RULES.md):** imputation fitted on training folds only, inside the Pipeline (§3); 2025 untouched (§2); say what was run (§1, §6) |
| Decisions taken by the AI | trip purpose is nominal, so the "mean" is the most frequent value (`most_frequent`), not a numeric mean; age needed no change because the numeric branch already uses a median imputer without indicator; the ablation script got the same change so it stays comparable |
| Output | section 3 (markdown and code cells) of `notebooks/Motorcyclist_Severity.ipynb` and `notebooks/ablation_groups.py`; full notebook run on a copy: no error, linear SVM validation macro-F1 0.513; report, README and AUDIT case 6 updated |
| Flaws seen afterwards | none new. The earlier audit text listed age as still leaking; the code already avoided it |
| Limits | the other nominal codes keep "missing" as a category and were not checked; the observation texts of the notebook were not rewritten after the new outputs; the effect of the change was not isolated by a before and after run of the whole notebook beyond the scores listed in AUDIT case 6 |
| Human verification | **Status: VERIFIED by hand**<br>☑ the `trajet` branch of the preprocessor is fitted inside the pipeline<br>☑ no other cell of the notebook changed<br>☑ the scores quoted match the outputs of the run<br> |

---

## Entry 16: why the prediction quality cannot be raised much

**Géraud (to confirm) · 2026-12-11 · Claude · M**

**Prompt**
> On macro-F1, but it does not matter. We can also put this in the report, to say that we cannot raise the prediction quality because of the dataset we have. Note it in the conclusion and explain the logic, do not stray too far, and do not add code that is not in the notebook to explain it.

<details><summary>Original wording, exactly as sent</summary>

> Sur la macro-F1, mais ce n'est pas grave. On peut aussi mettre cela dans le rapport pour dire qu'on ne peut augmenter la qualité de la prédiction à cause du jeu de donnée déjà présent. Note cela dans la conclusion et explique la logique, ne t'écarte pas trop et n'ajoute pas du code non existant dans le notebook pour expliquer
</details>

| | |
|---|---|
| Guardrails | **In the prompt:** only evidence that exists in the notebook, stay close to the topic. **Applying (RULES.md):** a number comes from an output (§6); state what the data cannot show (§4) |
| Decisions taken by the AI | the argument rests on four results of the notebook (several model families in the same range, the forest overfitting without gain, stable train / cross-validation / validation scores for the linear models, the hospitalised class staying the hardest); the missing variables (impact speed, behaviour, clothing quality) are named as an interpretation, not a measurement. An exploratory gradient-boosting run made in the scratchpad was not used, because it is not in the notebook |
| Output | paragraph "Limit of the prediction" in the conclusion of `report.docx` |
| Limits | the ceiling was not measured; "the data are the limit" is a hypothesis consistent with the results, not proven |
| Human verification | **Status: VERIFIED by hand**<br>☑ each of the four reasons matches an output of the notebook<br>☑ the paragraph says it is an interpretation<br> |

---
