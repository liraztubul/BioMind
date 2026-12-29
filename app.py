import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# Streamlit dashboard for spatial stress and synthetic model outputs
st.set_page_config(page_title="BioMind PepperGrowth", layout="wide")
st.title("PepperGrowth - Spatial Simulation Dashboard (SYNTHETIC)")

scenario = st.sidebar.selectbox(
    "Scenario",
    ["base_synthetic", "heatwave_synthetic", "recovery_synthetic"]
)

hist = np.load(f"results/ca_{scenario}.npy")
series_df = pd.read_csv(f"results/series_{scenario}.csv")
week_idx = st.sidebar.slider("Week", 0, len(hist) - 1, len(hist) - 1)

col1, col2 = st.columns(2)
with col1:
    st.subheader(f"Spatial Stress Map - Week {week_idx}")
    fig, ax = plt.subplots(figsize=(4.5, 4))
    im = ax.imshow(hist[week_idx], vmin=0, vmax=1, cmap="YlOrRd")
    plt.colorbar(im, ax=ax, label="Stress (0-1)")
    st.pyplot(fig)

with col2:
    st.subheader("Mean Stress & Proxy Yield Over Time")
    st.line_chart(series_df.set_index("step")[["mean_stress", "proxy_yield_kg_m2"]])

st.subheader("Results Tables (SYNTHETIC)")
st.dataframe(pd.read_csv("results/mixedlm_results_synthetic.csv"))
st.dataframe(pd.read_csv("results/morans_i_synthetic.csv"))
