# ======================================================
# W6 D5 – Portfolio & Reproducibility Mini Project
# Sales Trends & Distribution Analysis
# ======================================================

# ----------------------
# 1. SETUP & SEED
# ----------------------
SEED = 10

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

np.random.seed(SEED)

# ----------------------
# 2. FOLDER SETUP
# ----------------------
BASE_DIR = Path(".")
DATA_DIR = BASE_DIR / "data"
FIG_DIR = BASE_DIR / "figures"

DATA_DIR.mkdir(exist_ok=True)
FIG_DIR.mkdir(exist_ok=True)

# ----------------------
# 3. CREATE / LOAD DATA
# ----------------------
data_path = DATA_DIR / "sales.csv"

# Create data only if it doesn't exist
if not data_path.exists():
    sales_data = {
        "date": [
            "2023-01-01","2023-02-01","2023-03-01",
            "2023-04-01","2023-05-01","2023-06-01",
            "2023-01-01","2023-02-01","2023-03-01",
            "2023-04-01","2023-05-01","2023-06-01"
        ],
        "region": [
            "North","North","North","North","North","North",
            "South","South","South","South","South","South"
        ],
        "sales": [
            42000, 45000, 48000, 47000, 51000, 54000,
            38000, 40000, 42000, 41000, 43000, 46000
        ]
    }

    pd.DataFrame(sales_data).to_csv(data_path, index=False)

# Load data
df = pd.read_csv(data_path)
df["date"] = pd.to_datetime(df["date"])

# ----------------------
# 4. PLOT 1 – SALES TREND
# ----------------------
fig, ax = plt.subplots(figsize=(8, 5))

for region, g in df.groupby("region"):
    ax.plot(g["date"], g["sales"], label=region)

ax.set_title("Sales Over Time by Region")
ax.set_xlabel("Date")
ax.set_ylabel("Sales")
ax.legend()

fig.savefig(FIG_DIR / "sales_trend.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# ----------------------
# 5. PLOT 2 – DISTRIBUTION
# ----------------------
fig, ax = plt.subplots(figsize=(7, 5))

ax.hist(df["sales"], bins=6)
ax.set_title("Distribution of Sales")
ax.set_xlabel("Sales")
ax.set_ylabel("Frequency")

fig.savefig(FIG_DIR / "sales_distribution.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# ----------------------
# 6. PLOT 3 – CATEGORY COMPARISON
# ----------------------
fig, ax = plt.subplots(figsize=(7, 5))

df.boxplot(column="sales", by="region", ax=ax)
ax.set_title("Sales by Region")
ax.set_xlabel("Region")
ax.set_ylabel("Sales")

plt.suptitle("")  # remove automatic pandas title

fig.savefig(FIG_DIR / "sales_by_region.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# ----------------------
# 7. DONE
# ----------------------
print("✅ Project completed successfully")
print("📁 Figures saved in /figures")
print("📊 Data saved in /data")
