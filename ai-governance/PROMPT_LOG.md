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

**Human verification:** TODO

## Entry 2: notebook restructuring (Géraud, 2026-12-08, Claude)

**Prompt** (excerpt)
> Remanier la partie model [...] une section analyse des données d'entrée, des modèles et ensuite le lancement (assignation donnée -> moulage du modèle -> sortie des résultats dans un dict) puis zone de lecture/graphique des results. Rajouter decision tree, random forest, svm. Description des variables : graph de repartition, matrice de corrélation

*Translation: restructure the model part into input data analysis, model definitions, a training loop storing results in a dict, then result plots. Add decision tree, random forest and SVM, variable distributions and a correlation matrix.*

**Guardrails given:** structure of the pipeline only.

**Output:** proposal only, no code yet. The AI suggested a linear SVM (a kernel SVM is slow on about 94,000 training rows), Spearman for numeric variables and Cramér's V for categorical ones, tuning on 2019–2023 with year-ordered folds, and 2025 left untouched.

**Human verification:** TODO

## Entry 3: TODO (Mouad)

## Entry 4: TODO (Abdessamad)

## Entry 5: TODO (Anaïs)

---

## Template for the next high-stakes prompt (NOT USED YET, do not count it as an entry)

> Context: 127,730 riders, one row per rider, target `severity_4` (4 ordered classes, "killed" 3.7%). Split by year: train 2019–2023, validation 2024, test 2025.
> Task: [name the model and the features].
> Constraints: BAAC integer codes are nominal; fit imputers, encoders, scalers and feature selection on training folds only; never use `grav`, `severity_label` or `severe` as features; do not touch 2025; report macro-F1 and per-class recall, not accuracy alone.
> Before writing code, list the assumptions and the leakage risks. After, say how to check each one.
