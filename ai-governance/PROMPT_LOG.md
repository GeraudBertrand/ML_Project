# PROMPT_LOG (DRAFT)

Guidelines: 3 to 5 critical interactions (feature engineering and leakage, statistical tests and assumptions, model selection and metrics). Every member needs an entry of their own.

AI use declaration: Claude (Claude Code) was used to review the project documents and notebooks and to draft this folder. TODO: each member lists the other AI tools they used and for what.

Prompts are quoted **exactly as typed**, in the original language, with an English translation when needed. A quoted prompt is never edited. Better formulations are kept in a separate section at the end (Part B) and are **not** log entries.

## How to read this file

- **Part A** is the log: what was really asked, what came back, what was checked.
- **Part B** proposes, for each logged prompt, a sturdier way to ask it. These are suggestions for the next prompts and for the oral discussion. They were never sent to an AI.
- Categories: **L** = leakage and features, **S** = statistical checks and assumptions, **M** = model and metric choice, **R** = review and verification of existing work.

## Overview

| # | Author | Date | Tool | Cat. | Topic | Guardrails in the prompt | Audit cases | Human check |
|---|---|---|---|---|---|---|---|---|
| 1 | Géraud | 2026-12-08 | Claude | R | Review of the Drive folder | none | 1 | Géraud |
| 2 | Géraud | 2026-12-08 | Claude | M | Notebook structure and models to add | structure only | none | Géraud |
| 3 | Géraud | 2026-12-08 | Claude | L, M | First implementation of the pipeline | refers to the assignment and rules | 4, 5, 6 | Géraud |
| 4 | Mouad | TODO | TODO | TODO | TODO | TODO | TODO | TODO |
| 5 | Abdessamad | TODO | TODO | TODO | TODO | TODO | TODO | TODO |
| 6 | Anaïs | 2026-12-09 | Claude | L | Leakage warning of section 2.3 | none | 6, 14 | Anaïs |
| 8 | Anaïs | 2026-12-09 | Claude | S | Extreme values | none | 10, 11, 14 | Anaïs |
| 9 | Anaïs | 2026-12-09 | Claude | R | Statement of the map analysis | none | 9 | Anaïs |
| 10 | Anaïs | 2026-12-09 | Claude | M | Model selection rule | none | 4, 13 | Anaïs |
| 11 | Anaïs | 2026-12-09 | Claude | M | Is the random forest the most interpretable? | none | 13 | Anaïs |

There is no entry 7: numbers are kept as they are so that references from `AI_AUDIT.md` stay valid. Entries 4 and 5 are reserved for Mouad and Abdessamad.

**Possible shortlist to submit (the team decides, 3 to 5 prompts):** 3 (implementation, model and leakage decisions), 6 (leakage), 8 (statistical checks), 10 (model and metric choice), 11 (interpretability). Entries 1, 2 and 9 are review or planning prompts with fewer decisions in them.

---

# Part A: log of the prompts actually used

## Entry 1: project review

- **Author / date / tool:** Géraud, 2026-12-08, Claude
- **Category:** R (review)

**Prompt**
> tu peux regarder dans mon drive "ESILV/MachineLearningProject" pour le projet, les documents, le notebook et le csv

*Translation: look in my Drive folder for the project, the documents, the notebook and the CSV.*

- **Guardrails given:** none (no schema, assumptions or leakage rules).
- **Output:** the AI reported that the merged notebook treats BAAC integer codes as numbers, while the other notebook converts them to categories (AI_AUDIT, case 1).
- **Limits:** nothing was re-run; only about the first 5,000 lines of the CSV were visible.
- **Human verification:** Géraud

## Entry 2: notebook restructuring

- **Author / date / tool:** Géraud, 2026-12-08, Claude
- **Category:** M (model structure)

**Prompt** (excerpt)
> Remanier la partie model [...] une section analyse des données d'entrée, des modèles et ensuite le lancement (assignation donnée -> moulage du modèle -> sortie des résultats dans un dict) puis zone de lecture/graphique des results. Rajouter decision tree, random forest, svm. Description des variables : graph de repartition, matrice de corrélation

*Translation: restructure the model part into input data analysis, model definitions, a training loop storing results in a dict, then result plots. Add decision tree, random forest and SVM, variable distributions and a correlation matrix.*

- **Guardrails given:** structure of the pipeline only.
- **Output:** proposal only, no code yet. The AI suggested a linear SVM (a kernel SVM is slow on about 94,000 training rows), Spearman for numeric variables and Cramér's V for categorical ones, tuning on 2019–2023 with year-ordered folds, and 2025 left untouched.
- **Human verification:** Géraud

## Entry 3: first implementation of the pipeline

- **Author / date / tool:** Géraud, 2026-12-08, Claude
- **Category:** L and M (features, leakage, model and metric choice)

**Prompt**
> Ca a été fait avec IA c'est sur.
> On peut donc faire les tâches que j'avais dit au début par rapport à l'énoncé et en respectant les règles ?

*Translation: it was definitely done with AI. So can we do the tasks I listed at the start, following the assignment and the rules?*

- **Guardrails given:** reference to the assignment and its rules; the task list of entry 2.
- **Decisions taken by the AI:** preprocessing and feature selection inside the pipeline, fitted on training folds only; tuning and model choice by year-ordered folds on 2019–2023, 2024 as check, 2025 unused; BAAC codes one-hot encoded; `dep`, `secu1`–`secu3` and duplicate columns left out; speed limit outside 5–130 and lanes outside 1–12 set to missing; class weights.
- **Output:** `notebooks/Motorcyclist_Severity.ipynb`. Validation 2024 macro-F1: dummy 0.178, logistic regression 0.472, decision tree 0.448, random forest 0.525, linear SVM 0.525.
- **Flaws seen afterwards:** AI_AUDIT, cases 4, 5 and 6.
- **Human verification:** Géraud

## Entry 4: TODO (Mouad)

TODO: prompt (exact), date, tool, guardrails, output, limits, human verification.

## Entry 5: TODO (Abdessamad)

TODO: prompt (exact), date, tool, guardrails, output, limits, human verification.

## Entry 6: leakage warning of section 2.3

- **Author / date / tool:** Anaïs, 2026-12-09, Claude
- **Category:** L (leakage)

**Prompt**
> there is a data leakage warning at the end of the 2.3 part, is it to take into account ?

- **Guardrails given:** none; the notebook was attached.
- **Output:** the AI recomputed the figures of the warning from the CSV (659 training riders with no recorded sex, all unhurt; missing trip purpose 87 %; missing age 85 %) and advised removing the riders with no recorded sex before the split, then re-checking trip purpose and age. The team applied `df = df[df["sexe"].notna()]` (AI_AUDIT, case 6).
- **Limits:** figures computed outside the notebook. The AI also looked at validation and test years (AI_AUDIT, case 14).
- **Human verification:** Anaïs

## Entry 8: extreme values

- **Author / date / tool:** Anaïs, 2026-12-09, Claude
- **Category:** S (statistical checks)

**Prompt**
> fais la vérification pour les valeurs étonnantes et vérifie également que les valeurs extrêmes sont correctement gérées dans le notebook

*Translation: check the surprising values and also check that extreme values are correctly handled in the notebook.*

- **Guardrails given:** none.
- **Output:** `nbv = 12` concerns 40 riders (36 accidents), mostly motorways in Île-de-France; 11 riders are doubtful (municipal or departmental roads at 50 km/h or less) and could not be confirmed with the data. The rules on `vma` and `nbv` are correct; `n_vehicles` (maximum 11) had no treatment; the "robust to outliers" sentence about the standardisation is wrong (AI_AUDIT, cases 10 and 11).
- **Limits:** checked on the whole CSV, including 2025 rows (AI_AUDIT, case 14). Nothing was re-run in the notebook by the AI.
- **Human verification:** Anaïs

## Entry 9: check of a statement of the map analysis

- **Author / date / tool:** Anaïs, 2026-12-09, Claude
- **Category:** R (review)

**Prompt**
> verify the data of the first item in "What the maps show"

- **Guardrails given:** none.
- **Output:** the figures of the item match the CSV except "two riders out of three" (69.1 %); the list of cities is only partly supported (AI_AUDIT, case 9).
- **Limits:** department counts only, no commune level. Not fixed in the notebook yet.
- **Human verification:** Anaïs

## Entry 10: model selection rule

- **Author / date / tool:** Anaïs, 2026-12-09, Claude
- **Category:** M (model and metric choice)

**Prompt**
> nous faisons le choix du modele en fonction de sa capacité à correctement identifier chaque accident (on ne cherche pas les accidents les plus graves en particulier) et sa capacité à identifier des facteurs d'accident

*Translation: we choose the model on its ability to identify each accident correctly (we are not looking for the most severe accidents in particular) and on its ability to identify accident factors.*

- **Guardrails given:** none.
- **Decisions taken by the AI:** macro-F1 already fits the first criterion, so the tuning (`scoring="f1_macro"`) is kept and nothing has to be retrained; recall on killed riders stays a reported figure, not a selection criterion; permutation importance on the model ranked first answers the second criterion; on a tie, keep the most interpretable model.
- **Output:** the team wrote the rule in the notebook and added the permutation importance cell (top variables: `opp_group`, `obsm`, `agg`, from a screenshot of the output on validation 2024).
- **Limits:** the code that picks the best model is unchanged, so the tie rule is not applied (AI_AUDIT, case 4). The README still says that recall on killed riders matters (case 4 of its known issues).
- **Human verification:** Anaïs

## Entry 11: is the random forest the most interpretable?

- **Author / date / tool:** Anaïs, 2026-12-09, Claude
- **Category:** M (model choice)

**Prompt**
> est-ce que random forest est le plus interprétable ?

*Translation: is the random forest the most interpretable?*

- **Guardrails given:** none.
- **Output:** no. The decision tree and the linear models (logistic regression, linear SVM) are more readable; permutation importance can be applied to any model; on a tie the linear SVM should be kept, with logistic regression as a check (AI_AUDIT, case 13).
- **Limits:** general knowledge about the models, no project output; the tie margin (one standard deviation of the cross-validation scores) was not computed.
- **Human verification:** Anaïs

---

# Part B: how each prompt could be written better (suggestions, never sent)

Common weaknesses of the logged prompts: no context (data, split, target), no constraint taken from `RULES.md`, no request to list assumptions and leakage risks first, no request to say what was not checked, and no scope for the data the AI may open. Every entry from 6 on left the AI free to load the whole CSV, which led to AI_AUDIT case 14.

A sturdy prompt has five parts:

1. **Context:** data, split, target, file or cell concerned.
2. **Task:** one verb, one object, what the answer looks like.
3. **Constraints:** the relevant rules of `RULES.md` (training years only, no 2025, fit inside the pipeline, forbidden columns).
4. **Before:** assumptions and leakage risks listed first.
5. **After:** what was run, what was not verified, how a human can check each point.

| Entry | What was weak | Suggested formulation |
|---|---|---|
| 1 | no read-only instruction, no rules, no output format, so the AI chose what to look at | *Context:* Drive folder ESILV/MachineLearningProject (brief, notebooks, `riders_2019_2025.csv`). *Task:* read-only review. For each notebook, say how BAAC codes, missing values and the train/validation/test split are handled. *Constraints:* read `RULES.md` first; change nothing; do not load or score 2025 rows. *After:* a table of findings with file, cell and a quote each, then a list of what you could not check. |
| 2 | structure asked, but no data scope, no cost limit, no leakage check | *Context:* 127,730 riders, target `severity_4`, train 2019–2023, validation 2024, test 2025. *Task:* propose, without code, a notebook structure: (1) input data analysis, training years only, (2) model definitions: dummy, logistic regression, decision tree, random forest, SVM, (3) one loop that fits each model inside a `Pipeline` and stores results in a dict, (4) result plots. *Constraints:* class weights; year-ordered cross-validation inside 2019–2023; 2025 untouched. *Before:* list assumptions, leakage risks and the training cost of each model on about 94,000 rows. |
| 3 | "following the rules" without naming them, so the AI had to guess which ones matter | *Task:* implement the structure agreed in entry 2 in `notebooks/Motorcyclist_Severity.ipynb`. *Constraints:* sections 2 to 5 of `RULES.md`; one-hot encode BAAC codes; fit imputation, scaling, encoding and feature selection inside the `Pipeline`; never put riders of one accident on both sides of a split; report macro-F1, balanced accuracy, one-vs-rest ROC-AUC, recall for hospitalised and killed, confusion matrices, and train, cross-validation and validation scores. *Before:* for each feature, say when it is recorded and whether the outcome can influence it (flag safety equipment). *After:* say what you ran and what you did not verify. |
| 6 | no scope for the data the AI could open, no request to compare options | *Context:* the attached notebook, warning at the end of 2.3. *Task:* using training years 2019–2023 only, recompute the figures quoted in the warning; for each variable concerned, say when it is recorded and whether the outcome can influence it; propose options (remove the records, remove the missing indicator, keep) and the check that would compare them on validation 2024. *Constraints:* do not load 2025 rows. *After:* list the figures you could not reproduce. |
| 8 | "surprising" and "correct" are not defined; no scope, no output format | *Task:* for each numeric feature, give minimum, maximum and quantiles on the training years, the domain rule applied in the notebook, the number of riders it affects, and whether the model or the scaler is sensitive to it. *Constraints:* training years only; change nothing in the notebook; propose fixes with counts. *After:* list the values you could not confirm with the data. |
| 9 | no definition of the data the figures must be checked against | *Task:* check each figure of the first item of "What the maps show" against `riders_2019_2025.csv`, training years, with the same filters as the map cell. Give, per figure: text value, recomputed value, match or not. *Constraints:* do not load 2025 rows. *After:* say what cannot be verified at department level (communes). |
| 10 | a choice criterion stated, but no request to check it against the code, to define a tie, or to say what changes | *Context:* selection criteria: (1) identify each class correctly, with no priority on the most severe; (2) identify accident factors. *Task:* say whether the current tuning and the selection code match these criteria, what must change in the code if not, how a tie between models is defined and broken (for example within one standard deviation of the cross-validation scores), and how recall on killed riders is reported. *Constraints:* selection on cross-validation inside 2019–2023, 2024 as check, 2025 untouched. *After:* point to the lines of code that apply the rule. |
| 11 | a yes/no question, so the AI could answer from general knowledge without separating it from project results | *Task:* compare the four models on interpretability for the purpose of identifying accident factors: what each gives (coefficients, tree rules, permutation importance), and the caveats (correlated one-hot variables; the random forest overfits: 0.63 on training against 0.51 in cross-validation). Say which claims come from project outputs and which from general knowledge. Recommend a tie rule and say how to check it. |

---

## Template for the next high-stakes prompt (NOT USED YET, do not count it as an entry)

> Context: 127,730 riders, one row per rider, target `severity_4` (4 ordered classes, "killed" 3.7%). Split by year: train 2019–2023, validation 2024, test 2025.
> Task: [name the model and the features].
> Constraints: BAAC integer codes are nominal; fit imputers, encoders, scalers and feature selection on training folds only; never use `grav`, `severity_label` or `severe` as features; do not touch 2025; report macro-F1 and per-class recall, not accuracy alone.
> Before writing code, list the assumptions and the leakage risks. After, say how to check each one.
