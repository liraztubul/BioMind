# BioMind - PepperGrowth (HW2)

Authors: Liraz Tubul (Systems Engineer), Matan Yuval.
Repository: https://github.com/liraztubul/BioMind
Colab Notebook: https://colab.research.google.com/drive/1qoxa2r8m0Zf4WbaiZeRBYF4n88hUVAn7

## Structure
- `data/raw/`: Raw NASA POWER CSV (unchanged).
- `data/processed/`: Cleaned daily and weekly climate tables with VPD, heat stress, and lags.
- `notebooks/`: Executed Colab notebook with saved outputs.
- `results/`: MixedLM coefficients, Moran's I, and scenario arrays/series.
- `images/`: Biplot and scenario CA GIF animations.
- `app.py`: Streamlit dashboard.

## NASA POWER Metadata
- Coordinates: (fill exact farm lat, lon)
- Date range: (fill start-end)
- Download date: (fill date)

## Run
1. Open the Colab notebook and run all cells top-to-bottom.
2. Section 12 launches the interactive **Gradio** dashboard directly inside Colab (and prints a shareable link).
