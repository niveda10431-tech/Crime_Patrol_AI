import streamlit as st
import numpy as np
import pandas as pd
import joblib

# ── Page Config ─────────────────────────────────────────────
st.set_page_config(
    page_title="PatrolIQ – Crime Predictor",
    page_icon="🚔",
    layout="wide"
)

# ── Load Models ─────────────────────────────────────────────
@st.cache_resource
def load_models():
    kmeans_geo  = joblib.load("models/kmeans_geo.pkl")
    kmeans_temp = joblib.load("models/kmeans_temporal.pkl")
    return kmeans_geo, kmeans_temp

# ── Load Models or Fallback ─────────────────────────────────
try:
    kmeans_geo, kmeans_temp = load_models()
    models_loaded = True
except:
    models_loaded = False

# ── UI ─────────────────────────────────────────────────────
st.title("🔮 Crime Risk Predictor")
st.markdown("Enter location and time details to predict crime risk cluster.")

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    lat = st.number_input("Latitude", value=41.85, format="%.6f")
    lon = st.number_input("Longitude", value=-87.65, format="%.6f")

with col2:
    hour = st.slider("Hour of Day", 0, 23, 12)
    month = st.slider("Month", 1, 12, 6)

with col3:
    dow_map = {
        "Monday":0,"Tuesday":1,"Wednesday":2,
        "Thursday":3,"Friday":4,"Saturday":5,"Sunday":6
    }

    day = st.selectbox("Day of Week", list(dow_map.keys()))
    season = st.selectbox("Season", ["Winter","Spring","Summer","Fall"])

    weekend = 1 if day in ["Saturday","Sunday"] else 0

season_enc = {"Winter":0,"Spring":1,"Summer":2,"Fall":3}[season]

# ── Prediction ─────────────────────────────────────────────
if st.button("🔍 Predict Crime Risk", use_container_width=True):

    if models_loaded:
        try:
            # Geographic Prediction
            geo_input = np.array([[lat, lon]])
            geo_cluster = kmeans_geo.predict(geo_input)[0]

            # Temporal Prediction
            temp_input = np.array([[hour, dow_map[day], month, season_enc, weekend]])
            temp_cluster = kmeans_temp.predict(temp_input)[0]

            # Risk Mapping
            risk_map = {
                0:"🟢 Low",
                1:"🟡 Moderate",
                2:"🟡 Moderate",
                3:"🔴 High",
                4:"🔴 High",
                5:"🟠 Elevated",
                6:"🟠 Elevated"
            }

            risk = risk_map.get(geo_cluster, "Unknown")

            st.success("Prediction Successful")

            c1, c2, c3 = st.columns(3)

            c1.metric("Geographic Cluster", geo_cluster)
            c2.metric("Temporal Cluster", temp_cluster)
            c3.metric("Risk Level", risk)

        except Exception as e:
            st.error(f"Prediction Error: {e}")

    else:
        # Demo mode
        geo_cluster = int(np.random.randint(0, 7))
        temp_cluster = int(np.random.randint(0, 4))

        risk_map = {
            0:"🟢 Low",
            1:"🟡 Moderate",
            2:"🟡 Moderate",
            3:"🔴 High",
            4:"🔴 High",
            5:"🟠 Elevated",
            6:"🟠 Elevated"
        }

        risk = risk_map.get(geo_cluster, "Unknown")

        st.warning("Demo Mode (Models not loaded)")

        c1, c2, c3 = st.columns(3)
        c1.metric("Geographic Cluster", geo_cluster)
        c2.metric("Temporal Cluster", temp_cluster)
        c3.metric("Risk Level", risk)

# ── Map Display ────────────────────────────────────────────
st.markdown("---")
st.subheader("📍 Selected Location")

map_df = pd.DataFrame({"lat":[lat], "lon":[lon]})
st.map(map_df, zoom=13)

# ── Advice Section ─────────────────────────────────────────
st.markdown("---")
st.subheader("📋 Patrol Recommendations")

advice = {
    "0 – 1": "Low density · Routine patrol",
    "2 – 3": "Moderate · Increase visibility",
    "4 – 5": "High · Deploy additional units",
    "6":     "Critical · 24/7 monitoring required",
}

for k, v in advice.items():
    st.markdown(f"- **Cluster {k}:** {v}")