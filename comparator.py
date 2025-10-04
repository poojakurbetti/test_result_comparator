import pandas as pd

# Load CSVs
expected = pd.read_csv("data/expected.csv")
actual = pd.read_csv("data/actual.csv")

# Merge on unique identifier (id)
merged = expected.merge(actual, on="id", suffixes=("_expected", "_actual"))

# List to store differences
differences = []

# Compare each column (except id)
for col in expected.columns:
    if col == "id":
        continue
    col_expected = f"{col}_expected"
    col_actual = f"{col}_actual"
    mismatches = merged[merged[col_expected] != merged[col_actual]]
    for _, row in mismatches.iterrows():
        differences.append({
            "id": row["id"],
            "column": col,
            "expected": row[col_expected],
            "actual": row[col_actual]
        })

# Save report
if differences:
    diff_df = pd.DataFrame(differences)
    diff_df.to_csv("diff_report.csv", index=False)
    print("Differences found! See diff_report.csv")
else:
    print("All values match expected results!")
