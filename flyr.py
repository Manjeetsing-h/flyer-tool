import pandas as pd

# Read Excel file
df = pd.read_excel("multi_track2026-06-21 15_51_05 +0530.xlsx")

# Clean columns
for col in ["ORDER ID", "TRACKING ID", "INVOICE NO"]:
    df[col] = df[col].fillna("").astype(str).str.strip()

# Remove duplicate values within a single cell and separate by space
def clean_cell(text):
    vals = str(text).split()
    return " ".join(dict.fromkeys(vals))

df["INVOICE NO"] = df["INVOICE NO"].apply(clean_cell)
df["TRACKING ID"] = df["TRACKING ID"].apply(clean_cell)

# Group by ORDER ID
summary = (
    df.groupby("ORDER ID")
      .agg(
          Tracking_IDs=("TRACKING ID",
                        lambda x: " ".join(pd.unique(x))),
          Invoice_Nos=("INVOICE NO",
                       lambda x: " ".join(pd.unique(x))),
          Total_Quantity=("PRODUCT QUANTITY", "sum")
      )
      .reset_index()
)

# Save output
summary.to_excel("ooo.xlsx", index=False)

print("Done!")
