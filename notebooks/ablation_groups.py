"""Feature-group ablation for the report: which kind of variable carries the signal?

Same data, filters, preprocessing and split as the notebook. Model = linear SVM with the
hyperparameters selected in the notebook (C = 0.01, all columns kept). Fitted on 2019-2023, scored on 2024.
The 2025 test rows are dropped while reading and never used. Run from the repository root:
    python notebooks/ablation_groups.py
"""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import balanced_accuracy_score, f1_score, recall_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.svm import LinearSVC

SEED = 42
GROUPS = {
    "material": ["catv", "motor", "helmet", "gloves", "airbag", "equipment_unknown"],
    "place_conditions": ["mois", "hour", "weekday", "lat", "long", "nbv", "vma", "lum", "atm", "surf", "agg", "catr",
                         "circ", "int", "prof", "plan", "vosp", "infra", "situ"],
    "crash": ["n_vehicles", "opp_group", "opp_manv", "col", "obs", "obsm", "choc", "manv", "senc"],
    "rider": ["age", "sexe", "catu", "place", "trajet"],
}
NUM = {"mois", "hour", "weekday", "lat", "long", "nbv", "vma", "n_vehicles", "age"}
BIN = {"helmet", "gloves", "airbag", "equipment_unknown"}

# read in chunks and keep train and validation rows only: 2025 is never held in memory
chunks = pd.read_csv("data/processed/riders_2019_2025.csv", low_memory=False, dtype={"dep": str}, chunksize=20000)
df = pd.concat(c[c["split"].isin(["train", "val"])] for c in chunks)
df.loc[~df["vma"].between(5, 130), "vma"] = np.nan
df.loc[~df["nbv"].between(1, 12), "nbv"] = np.nan
df["n_vehicles"] = df["n_vehicles"].clip(upper=5)
df = df[df["sexe"].notna()]
train, val = df[df["split"] == "train"], df[df["split"] == "val"]
assert train["year"].max() == 2023 and set(val["year"]) == {2024}


def fit_score(columns):
    num, binary = [c for c in columns if c in NUM], [c for c in columns if c in BIN]
    cat = [c for c in columns if c not in NUM | BIN | {"trajet"}]
    trip = [c for c in columns if c == "trajet"]   # missing replaced by the most frequent value, not a category of its own
    prep = ColumnTransformer([
        ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())]), num),
        ("bin", "passthrough", binary),
        ("trip", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                           ("ohe", OneHotEncoder(handle_unknown="infrequent_if_exist", min_frequency=20))]), trip),
        ("cat", OneHotEncoder(handle_unknown="infrequent_if_exist", min_frequency=20), cat)])
    model = Pipeline([("prep", prep), ("clf", LinearSVC(C=0.01, class_weight="balanced", max_iter=5000, random_state=SEED))])

    def inputs(d):
        X = d[columns].copy()
        X[cat] = X[cat].astype(object).fillna("missing").astype(str)
        return X

    model.fit(inputs(train), train["severity_4"])
    pred = model.predict(inputs(val))
    y = val["severity_4"]
    r = recall_score(y, pred, labels=[0, 1, 2, 3], average=None, zero_division=0)
    return {"features": len(columns), "macro F1": f1_score(y, pred, average="macro"),
            "balanced accuracy": balanced_accuracy_score(y, pred), "recall hospitalised": r[2], "recall killed": r[3]}


allcols = [c for g in GROUPS.values() for c in g]
rows = {"all variables": fit_score(allcols)}
rows.update({f"only {g}": fit_score(c) for g, c in GROUPS.items()})
rows.update({f"without {g}": fit_score([c for c in allcols if c not in cols]) for g, cols in GROUPS.items()})
rows["material + place_conditions"] = fit_score(GROUPS["material"] + GROUPS["place_conditions"])
out = pd.DataFrame(rows).T
print(out.round(3).to_string())
out.round(4).to_csv("notebooks/ablation_groups.csv")
