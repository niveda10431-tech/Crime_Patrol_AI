# 🚔 PatrolIQ – Crime Risk Predictor

A Streamlit-based interactive web application that predicts crime risk levels using unsupervised machine learning (K-Means clustering) on geographic and temporal data.

---

## 🔍 Features

- **Geographic clustering** – predicts crime risk based on latitude and longitude
- **Temporal clustering** – factors in hour of day, day of week, month, and season
- **Risk level mapping** – classifies predictions into Low, Moderate, Elevated, and High risk
- **Interactive map** – displays the selected location on an embedded map
- **Patrol recommendations** – provides actionable patrol advice based on cluster output
- **Demo mode** – runs with randomly generated predictions when model files are not found

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [Streamlit](https://streamlit.io) | Web UI framework |
| scikit-learn | K-Means clustering models |
| Pandas / NumPy | Data handling |
| Plotly | Visualizations |
| Joblib | Model serialization |

---

## 📁 Project Structure

```
patroliq/
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
└── models/
    ├── kmeans_geo.pkl      # Pre-trained geographic K-Means model
    └── kmeans_temporal.pkl # Pre-trained temporal K-Means model
```

---

## ⚙️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/patroliq.git
   cd patroliq
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Add trained models**

   Place your pre-trained `.pkl` files in the `models/` directory:
   - `models/kmeans_geo.pkl`
   - `models/kmeans_temporal.pkl`

   > If models are not present, the app will run in **Demo Mode** with simulated predictions.

---

## 🚀 Running the App

```bash
streamlit run app.py
```

Then open your browser at `http://localhost:8501`.

---

## 🎯 How to Use

1. Enter the **Latitude** and **Longitude** of the location you want to assess.
2. Set the **Hour of Day** and **Month** using the sliders.
3. Select the **Day of Week** and **Season** from the dropdowns.
4. Click **🔍 Predict Crime Risk**.
5. View the **Geographic Cluster**, **Temporal Cluster**, **Risk Level**, and the pinned location on the map.
6. Review the **Patrol Recommendations** section for suggested action based on the cluster.

---

## 🗺️ Risk Level Reference

| Cluster | Risk Level |
|---------|------------|
| 0 | 🟢 Low |
| 1–2 | 🟡 Moderate |
| 3–4 | 🔴 High |
| 5–6 | 🟠 Elevated |

---

## 📋 Patrol Recommendations

| Cluster Range | Recommended Action |
|---------------|-------------------|
| 0 – 1 | Low density · Routine patrol |
| 2 – 3 | Moderate · Increase visibility |
| 4 – 5 | High · Deploy additional units |
| 6 | Critical · 24/7 monitoring required |

---

## 📦 Requirements

```
streamlit>=1.32.0
pandas>=2.0.0
numpy>=1.26.0
scikit-learn>=1.4.0
joblib>=1.3.0
plotly>=5.20.0
```