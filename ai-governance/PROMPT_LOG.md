# PROMPT_LOG (DRAFT)

Guidelines: 3 to 5 critical interactions (feature engineering and leakage, statistical tests and assumptions, model selection and metrics). Every member needs an entry of their own.

AI use declaration: Claude (Claude Code) was used to review the project documents and notebooks and to draft this folder. TODO: each member lists the other AI tools they used and for what.

Prompts are quoted in the original French, with an English translation.

## Entry 1: project review (Géraud, 2026-12-08, Claude)

**Prompt**
> tu peux regarder dans mon drive "ESILV/MachineLearningProject" pour le projet, les documents, le notebook et le csv

*Translation: look in my Drive folder for the project, the documents, the notebook and the CSV.*

**Guardrails given:** none (no schema, assumptions or leakage rules).

**Output:** the AI reported that the merged notebook treats BAAC integer codes as numbers, while the other notebook converts them to categories (see AI_AUDIT, case 1).

**Limits:** nothing was re-run; only about the first 5,000 lines of the CSV were visible.

**Human verification:** Géraud

## Entry 2: notebook restructuring (Géraud, 2026-12-08, Claude)

**Prompt** (excerpt)
> Remanier la partie model [...] une section analyse des données d'entrée, des modèles et ensuite le lancement (assignation donnée -> moulage du modèle -> sortie des résultats dans un dict) puis zone de lecture/graphique des results. Rajouter decision tree, random forest, svm. Description des variables : graph de repartition, matrice de corrélation

*Translation: restructure the model part into input data analysis, model definitions, a training loop storing results in a dict, then result plots. Add decision tree, random forest and SVM, variable distributions and a correlation matrix.*

**Guardrails given:** structure of the pipeline only.

**Output:** proposal only, no code yet. The AI suggested a linear SVM (a kernel SVM is slow on about 94,000 training rows), Spearman for numeric variables and Cramér's V for categorical ones, tuning on 2019–2023 with year-ordered folds, and 2025 left untouched.

**Human verification:** Géraud

## Entry 3: first implementation of the pipeline (Géraud, 2026-12-08, Claude)

**Prompt**
> Ca a été fait avec IA c'est sur.
> On peut donc faire les tâches que j'avais dit au début par rapport à l'énoncé et en respectant les règles ?

*Translation: it was definitely done with AI. So can we do the tasks I listed at the start, following the assignment and the rules?*

**Guardrails given:** reference to the assignment and its rules; the task list of entry 2.

**Decisions taken by the AI:** preprocessing and feature selection inside the pipeline, fitted on training folds only; tuning and model choice by year-ordered folds on 2019–2023, 2024 as check, 2025 unused; BAAC codes one-hot encoded; `dep`, `secu1`–`secu3` and duplicate columns left out; speed limit outside 5–130 and lanes outside 1–12 set to missing; class weights.

**Output:** `notebooks/Motorcyclist_Severity.ipynb`. Validation 2024 macro-F1: dummy 0.178, logistic regression 0.472, decision tree 0.448, random forest 0.525, linear SVM 0.525.

**Flaws seen afterwards:** see AI_AUDIT, cases 4 and 5.

**Human verification:** Géraud

## Entry 4: TODO (Mouad)

## Entry 5: TODO (Abdessamad)

## Entry 6: leakage warning of section 2.3 (Anaïs author, 2026-12-09, Claude)

**Prompt**
> there is a data leakage warning at the end of the 2.3 part, is it to take into account ?

**Guardrails given:** none; the notebook was attached.

**Output:** the AI recomputed the figures of the warning from the CSV (659 training riders with no recorded sex, all unhurt; missing trip purpose 87 %; missing age 85 %) and advised removing the riders with no recorded sex before the split, then re-checking trip purpose and age. The team applied `df = df[df["sexe"].notna()]` (AI_AUDIT, case 6).

**Limits:** figures computed outside the notebook. The AI also looked at validation and test years (AI_AUDIT, case 14).

**Human verification:** Anaïs

## Entry 8: extreme values (Anaïs author, 2026-12-09, Claude)

**Prompt**
> fais la vérification pour les valeurs étonnantes et vérifie également que les valeurs extrêmes sont correctement gérées dans le notebook

*Translation: check the surprising values and also check that extreme values are correctly handled in the notebook.*

**Guardrails given:** none.

**Output:** `nbv = 12` concerns 40 riders (36 accidents), mostly motorways in Île-de-France; 11 riders are doubtful (municipal or departmental roads at 50 km/h or less) and could not be confirmed with the data. The rules on `vma` and `nbv` are correct; `n_vehicles` (maximum 11) had no treatment; the "robust to outliers" sentence about the standardisation is wrong (AI_AUDIT, cases 10 and 11).

**Limits:** checked on the whole CSV, including 2025 rows (AI_AUDIT, case 14). Nothing was re-run in the notebook by the AI.

**Human verification:** Anaïs

## Entry 9: check of a statement of the map analysis (Anaïs author, 2026-12-09, Claude)

**Prompt**
> verify the data of the first item in "What the maps show"

**Guardrails given:** none.

**Output:** the figures of the item match the CSV except "two riders out of three" (69.1 %); the list of cities is only partly supported (AI_AUDIT, case 9).

**Limits:** department counts only, no commune level. Not fixed in the notebook yet.

**Human verification:** Anaïs

## Entry 10: model selection rule (Anaïs author, 2026-12-09, Claude)

**Prompt**
> nous faisons le choix du modele en fonction de sa capacité à correctement identifier chaque accident (on ne cherche pas les accidents les plus graves en particulier) et sa capacité à identifier des facteurs d'accident

*Translation: we choose the model on its ability to identify each accident correctly (we are not looking for the most severe accidents in particular) and on its ability to identify accident factors.*

**Guardrails given:** none.

**Decisions taken by the AI:** macro-F1 already fits the first criterion, so the tuning (`scoring="f1_macro"`) is kept and nothing has to be retrained; recall on killed riders stays a reported figure, not a selection criterion; permutation importance on the model ranked first answers the second criterion; on a tie, keep the most interpretable model.

**Output:** the team wrote the rule in the notebook and added the permutation importance cell (top variables: `opp_group`, `obsm`, `agg`, from a screenshot of the output on validation 2024).

**Limits:** the code that picks the best model is unchanged, so the tie rule is not applied (AI_AUDIT, case 4). The README still says that recall on killed riders matters (case 4 of its known issues).

**Human verification:** Anaïs

## Entry 11: is the random forest the most interpretable? (Anaïs author, 2026-12-09, Claude)

**Prompt**
> est-ce que random forest est le plus interprétable ?

*Translation: is the random forest the most interpretable?*

**Guardrails given:** none.

**Output:** no. The decision tree and the linear models (logistic regression, linear SVM) are more readable; permutation importance can be applied to any model; on a tie the linear SVM should be kept, with logistic regression as a check (AI_AUDIT, case 13).

**Limits:** general knowledge about the models, no project output; the tie margin (one standard deviation of the cross-validation scores) was not computed.

**Human verification:** Anaïs

---

## Template for the next high-stakes prompt (NOT USED YET, do not count it as an entry)

> Context: 127,730 riders, one row per rider, target `severity_4` (4 ordered classes, "killed" 3.7%). Split by year: train 2019–2023, validation 2024, test 2025.
> Task: [name the model and the features].
> Constraints: BAAC integer codes are nominal; fit imputers, encoders, scalers and feature selection on training folds only; never use `grav`, `severity_label` or `severe` as features; do not touch 2025; report macro-F1 and per-class recall, not accuracy alone.
> Before writing code, list the assumptions and the leakage risks. After, say how to check each one.
