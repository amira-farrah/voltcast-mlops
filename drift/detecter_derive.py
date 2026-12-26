# detecter_derive.py - compare the training data with the new data to see if they changed
import sys
import pandas as pd
from scipy.stats import ks_2samp
sys.path.append("data")
from prepare_data import load_data, add_date_features, split_by_time, FEATURES_WEATHER
train, new = split_by_time(add_date_features(load_data()))
# reference = what the model learned on, current = what arrives after
ref, cur = train[FEATURES_WEATHER], new[FEATURES_WEATHER]
# KS test for each column: p-value under 0.05 = the column changed
rows = []
for col in FEATURES_WEATHER:
    stat, p = ks_2samp(ref[col], cur[col])
    rows.append({"column": col, "mean_ref": round(ref[col].mean(), 2), "mean_cur": round(cur[col].mean(), 2), "ks": round(stat, 3), "p_value": round(p, 4), "drift": p < 0.05})
    print(f"{col}: KS = {stat:.3f} | p = {p:.4f} | drift = {p < 0.05}")
table = pd.DataFrame(rows)
drifted = int(table["drift"].sum())
print(f"Drift on {drifted} of {len(FEATURES_WEATHER)} weather columns")
# small report page with the same table, to open in the browser
title = f"<h2>VoltCast - data drift (Jan-Sep vs Oct-Dec): {drifted} of {len(FEATURES_WEATHER)} columns changed</h2>"
with open("drift/rapport_derive.html", "w") as f:
    f.write(title + table.to_html(index=False))
print("Report saved in drift/rapport_derive.html")