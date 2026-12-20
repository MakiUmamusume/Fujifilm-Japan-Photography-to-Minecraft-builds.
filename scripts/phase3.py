import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
excel_path = os.path.join(BASE_DIR, "data", "japan_feelings_dataset_2.csv.xlsx")
df = pd.read_excel(excel_path)

for col in df.select_dtypes(include=["object", "string"]).columns:
    df[col] = df[col].str.strip()

# Fix typo in folder label just for cleaner chart display
df["feeling"] = df["feeling"].replace({"Nolstalgic": "Nostalgic"})

sns.set_theme(style="whitegrid", font_scale=1.0)
fig, axes = plt.subplots(2, 2, figsize=(15, 10), dpi=110)
fig.suptitle("Japan Urban Atmosphere & Architecture Analysis (n = 41 Photos)", fontsize=16, fontweight="bold", y=0.97)

# --- PANEL 1: Top 8 Building / Subject Types ---
top_types = df["building_type"].value_counts().head(8)
sns.barplot(
    x=top_types.values,
    y=top_types.index,
    ax=axes[0, 0],
    palette="viridis",
    hue=top_types.index,
    legend=False
)
axes[0, 0].set_title("Top 8 Architectural & Street Subjects", fontweight="bold", pad=10)
axes[0, 0].set_xlabel("Photo Count")
axes[0, 0].set_ylabel("")
axes[0, 0].bar_label(axes[0, 0].containers[0], padding=4)
axes[0, 0].set_xlim(0, top_types.max() + 1.2)

# --- PANEL 2: Architectural Style Share ---
style_pct = (df["architectural_style"].value_counts(normalize=True) * 100).round(1)
sns.barplot(
    x=style_pct.values,
    y=style_pct.index,
    ax=axes[0, 1],
    palette="crest",
    hue=style_pct.index,
    legend=False
)
axes[0, 1].set_title("Architectural Style Share (%)", fontweight="bold", pad=10)
axes[0, 1].set_xlabel("Percentage of Photos (%)")
axes[0, 1].set_ylabel("")
axes[0, 1].bar_label(axes[0, 1].containers[0], fmt="%.1f%%", padding=4)
axes[0, 1].set_xlim(0, style_pct.max() + 15)

# --- PANEL 3: Ward vs. Feeling Heatmap ---
ward_feeling = pd.crosstab(df["location"], df["feeling"])
sns.heatmap(
    ward_feeling,
    annot=True,
    fmt="d",
    cmap="YlGnBu",
    cbar=False,
    ax=axes[1, 0],
    linewidths=1.5,
    linecolor="white"
)
axes[1, 0].set_title("Atmospheric Feelings by Ward / City", fontweight="bold", pad=10)
axes[1, 0].set_xlabel("")
axes[1, 0].set_ylabel("")
axes[1, 0].tick_params(axis="x", rotation=20)

# --- PANEL 4: Fujifilm Focal Length (mm) by Atmosphere ---
df["focal_length_num"] = pd.to_numeric(df["focal_length"], errors="coerce")
focal_by_feeling = df.groupby("feeling")["focal_length_num"].mean().sort_values(ascending=False)

sns.barplot(
    x=focal_by_feeling.index,
    y=focal_by_feeling.values,
    ax=axes[1, 1],
    palette="magma",
    hue=focal_by_feeling.index,
    legend=False
)
axes[1, 1].set_title("Avg. Fujifilm Focal Length (mm) by Atmosphere", fontweight="bold", pad=10)
axes[1, 1].set_xlabel("")
axes[1, 1].set_ylabel("Mean Focal Length (mm)")
axes[1, 1].bar_label(axes[1, 1].containers[0], fmt="%.1f mm", padding=4)
axes[1, 1].set_ylim(0, focal_by_feeling.max() + 12)
axes[1, 1].tick_params(axis="x", rotation=20)

# Extra spacing between subplots so no titles or labels collide
plt.subplots_adjust(left=0.16, right=0.96, top=0.90, bottom=0.08, wspace=0.35, hspace=0.38)

# Automatically create the 'output' folder if it doesn't exist yet
images_dir = os.path.join(BASE_DIR, "images")
os.makedirs(images_dir, exist_ok=True)

output_img = os.path.join(images_dir, "japan_architecture_portfolio.png")
plt.savefig(output_img, dpi=300)
print(f"Saved clean dashboard to: {output_img}")
plt.show()