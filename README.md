# SL Premium Calculator (Streamlit)

Convert the chart's **trailing SL index value** to the **option SL premium**.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Inputs
- **Current Index/Spot** – CMP of NIFTY/BANKNIFTY/stock future
- **Market Premium** – CE/PE premium
- **SL Index** – trailing SL (yellow dotted line) from your chart

## Formula
```
SL Premium = Premium * (1 - |Index - SL_Index| / Index)
```

The app also includes optional calculators for trailing by **%** and by **points**.
