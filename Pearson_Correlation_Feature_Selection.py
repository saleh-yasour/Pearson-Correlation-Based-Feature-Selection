
import pandas as pd
import numpy as np
from pathlib import Path
from scipy.stats import pearsonr

# ==================================================
# 1. تنظیمات قابل تغییر | Configuration
# ==================================================

INPUT_FILE = r"C:\Users\saleh\Desktop\Spectroscopy\mangos.xlsx"

# Feature selection mode: "top_k" or "threshold"
SELECTION_MODE = "top_k"

# Number of features to select
TOP_K = 20

# Minimum absolute Pearson correlation
CORRELATION_THRESHOLD = 0.30

# Output file
OUTPUT_FILE = str(
    Path(INPUT_FILE).parent / "Pearson_Feature_Selection.xlsx"
)

# ==================================================
# 2. Load data | بارگذاری داده‌ها
# ==================================================

df = pd.read_excel(INPUT_FILE)

if df.shape[1] < 3:
    raise ValueError("At least 3 columns are required.")

# First column: Sample name
sample_names = df.iloc[:, 0]

# Last column: Response variable
y = pd.to_numeric(df.iloc[:, -1], errors="coerce")

# Middle columns: Spectral features
X = df.iloc[:, 1:-1].apply(
    pd.to_numeric, errors="coerce"
)

# Remove rows with missing response values
valid_rows = y.notna()

X = X.loc[valid_rows]
y = y.loc[valid_rows]
sample_names = sample_names.loc[valid_rows]

# ==================================================
# 3. Pearson correlation analysis
# ==================================================

results = []

for feature in X.columns:

    valid = X[feature].notna() & y.notna()

    x_values = X.loc[valid, feature]
    y_values = y.loc[valid]

    # Skip constant or insufficient features
    if len(x_values) < 3 or x_values.nunique() < 2:
        continue

    if y_values.nunique() < 2:
        continue

    r, p_value = pearsonr(x_values, y_values)

    results.append({
        "Feature": feature,
        "Pearson_r": r,
        "Absolute_r": abs(r),
        "P_value": p_value,
        "Valid_samples": len(x_values)
    })

if not results:
    raise ValueError("No valid spectral features were found.")

# Rank features by absolute correlation
ranking = pd.DataFrame(results)

ranking = ranking.sort_values(
    by="Absolute_r",
    ascending=False
).reset_index(drop=True)

ranking.insert(
    0, "Rank", range(1, len(ranking) + 1)
)

# ==================================================
# 4. Feature selection
# ==================================================

if SELECTION_MODE == "top_k":

    selected = ranking.head(TOP_K)

elif SELECTION_MODE == "threshold":

    selected = ranking[
        ranking["Absolute_r"] >= CORRELATION_THRESHOLD
    ]

else:
    raise ValueError(
        "SELECTION_MODE must be 'top_k' or 'threshold'."
    )

if selected.empty:
    raise ValueError("No features passed the selection criteria.")

selected_features = selected["Feature"].tolist()

# ==================================================
# 5. Prepare selected dataset
# ==================================================

selected_data = pd.concat(
    [
        sample_names.rename("Sample"),
        X[selected_features],
        y.rename("Response")
    ],
    axis=1
)

# ==================================================
# 6. Export results
# ==================================================

with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:

    ranking.to_excel(
        writer,
        sheet_name="Feature_Ranking",
        index=False
    )

    selected.to_excel(
        writer,
        sheet_name="Selected_Features",
        index=False
    )

    selected_data.to_excel(
        writer,
        sheet_name="Selected_Data",
        index=False
    )

print("Pearson feature selection completed.")
print(f"Total features: {X.shape[1]}")
print(f"Selected features: {len(selected_features)}")
print(f"Output file: {OUTPUT_FILE}")
