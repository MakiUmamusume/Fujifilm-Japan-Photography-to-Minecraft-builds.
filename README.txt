# Japan Photography to Minecraft: Urban Atmosphere & Architecture Analysis

An end-to-end data science, photography metadata, and creative architecture project analyzing how Tokyo’s built environment and camera choices shape subjective urban atmosphere across **41 personal Fujifilm travel photos**, culminating in a data-driven **Minecraft architectural recreation**.

---

## Project Overview

During a trip to Japan, I organized 41 architectural and streetscape photographs into five feeling-based categories: **Busy**, **Forgotten Night**, **Memorable Night**, **Nostalgic**, and **Superior**. Using Python, I extracted hidden EXIF camera metadata, enriched the dataset with architectural attributes, uncovered spatial and photographic correlations, trained a machine learning classifier to predict urban mood, and translated a flagship reference photo into a scaled **Minecraft build blueprint**.

---

## Repository Structure

```text
japan-photography-to-minecraft/
├── data/
│   └── japan_feelings_dataset_2.csv.xlsx   # Enriched EXIF + architectural dataset (n = 41)
├── images/
│   └── japan_architecture_portfolio.png    # 4-panel exploratory visualization dashboard
├── scripts/
│   ├── phase1.py                           # EXIF camera metadata extraction & dataset setup
│   ├── phase2.py                           # Pandas GroupBy, crosstabs & descriptive statistics
│   ├── phase3.py                           # 300-DPI Matplotlib & Seaborn portfolio charts
│   ├── phase4.py                           # RGB-to-Minecraft-block matcher & build spec
│   └── phase5.py                           # Random Forest classifier & feature importance
├── requirements.txt                        # Python dependencies
└── README.md
```

---

## Methodology & Pipeline

1. **Phase 1 — Automated EXIF Extraction (`scripts/phase1.py`):** Traversed feeling-categorized image folders using `os` and `Pillow` to extract Fujifilm camera model, lens model, focal length, aperture, shutter speed, ISO, and timestamps, exporting a structured dataset for manual architectural tagging (`location`, `building_type`, `architectural_style`, and `approximate_size`).
2. **Phase 2 — Exploratory Data Analysis (`scripts/phase2.py`):** Used `Pandas` aggregations and frequency crosstabs to compare emotional categories across Tokyo wards, building types, architectural eras, and lens settings.
3. **Phase 3 — Portfolio Visualization (`scripts/phase3.py`):** Built a four-panel visual dashboard (`images/japan_architecture_portfolio.png`) illustrating top subjects, modern-vs.-vintage style ratios, ward-by-feeling density, and focal length habits.
4. **Phase 4 — Data-Driven Minecraft Blueprint (`scripts/phase4.py`):** Selected *Family Mart near Tokyo Skytree* (Sumida City, *Nostalgic*) as a flagship build, mapping dominant photo RGB values to Minecraft blocks and defining an `18 × 12 × 6` block scale guide.
5. **Phase 5 — Machine Learning Atmosphere Predictor (`scripts/phase5.py`):** Trained a `scikit-learn` Random Forest Classifier (80/20 train-test split) to predict a photo's atmospheric label from its location, style, and camera settings.

---

## Key Findings & Insights

### Visual Dashboard
![Japan Urban Atmosphere & Architecture Analysis](images/japan_architecture_portfolio.png)

### Statistical & Photography Discoveries
* **Distinct Ward Personalities:** **Shibuya** (`n = 16`) was dominated by high-energy atmospheres (*Superior*, *Busy*, and *Memorable Night*), whereas **Sumida City** (`n = 12`) contained **100% of *Forgotten Night* scenes** alongside *Nostalgic* streetscapes.
* **Architecture vs. Street-Level Scale:** Monumental towers and high-rises consistently drove *Superior* ratings, while small everyday objects (vending machines, telephone booths, dark alleyways) defined *Forgotten Night*.
* **Subconscious Camera Habits:** Longer focal lengths (`52.8 mm` avg.) were used to isolate towering *Superior* architecture, wider focal lengths (`28.4 mm` avg.) captured *Nostalgic* streetscapes, and wide apertures (`f/1.9` avg.) defined *Memorable Night*.

### Machine Learning Experiment (`scripts/phase5.py`)
* **Test Accuracy:** Achieved **33.3% accuracy** across five classes (outperforming the **20.0%** random-guessing baseline on a 41-sample dataset).
* **Top Predictive Features:** Camera settings accounted for **58.9%** of the model's decision-making—led by **ISO (`26.8%`)**, **Focal Length (`20.4%`)**, **Location: Sumida City (`12.1%`)**, and **Aperture (`11.7%`)**—confirming that exposure and framing choices strongly reflect perceived urban mood.

---

## How to Run

1. **Clone the repository and install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Run any phase script:**
   ```bash
   python scripts/phase2.py
   python scripts/phase3.py
   python scripts/phase4.py
   python scripts/phase5.py
   ```

---

## Phase 4 Showcase: Minecraft Recreation *(In Progress)*

* **Target Structure:** *Family Mart near Tokyo Skytree* (`Sumida City` — *Nostalgic*)
* **Planned Scale:** `18 × 12 × 6` blocks (`1m ≈ 1 block` scale)
* **Primary Palette:** Smooth Quartz / White Concrete, Light Gray Concrete, Lime & Light Blue Concrete signage, and warm Ochre Froglight interior lighting. (Possible change to the block choice to make in unique for the world build.)
* *(Final in-game build screenshots coming soon!)*
