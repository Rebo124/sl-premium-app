
import streamlit as st

st.set_page_config(page_title="SL Premium Calculator", page_icon="📉", layout="centered")

st.title("📉 SL Premium Calculator")
st.write(
    "Convert the **trailing SL index value** (from your chart's yellow line) to the **Stop-Loss Premium**, "
    "by entering current **Index/Spot** and **Option Premium**."
)

with st.expander("How it works", expanded=False):
    st.markdown(r"""
**Formula**  
\(
\text{SL Premium} = Premium \times \left(1 - \frac{|Index - SL\_Index|}{Index}\right)
\)

- `Index` = current spot/futures price  
- `SL_Index` = trailing SL index from the chart (yellow line)  
- `Premium` = current CE/PE market premium  
- Uses absolute distance so it works for both long/short contexts.
""")

st.subheader("Inputs")

col1, col2 = st.columns(2)
with col1:
    index_price = st.number_input("Current Index/Spot", min_value=0.0, step=1.0, value=24712.0, format="%.2f")
    sl_index = st.number_input("SL Index (from yellow line)", min_value=0.0, step=1.0, value=24816.10, format="%.2f")
with col2:
    premium = st.number_input("Market Premium (CE/PE)", min_value=0.0, step=0.05, value=120.0, format="%.2f")
    rounding = st.selectbox("Round to", options=["No rounding","0.01","0.05","0.10","0.25","1.0"], index=2)

# Calculate
distance = abs(index_price - sl_index)
distance_pct = (distance / index_price) if index_price > 0 else 0.0
sl_premium = max(0.0, premium * (1 - distance_pct))

def round_to_tick(x, tick):
    if tick <= 0:
        return x
    return round(round(x / tick) * tick, 10)

rounded_value = sl_premium
tick_map = {"No rounding": 0.0, "0.01": 0.01, "0.05": 0.05, "0.10": 0.10, "0.25": 0.25, "1.0": 1.0}
tick = tick_map.get(rounding, 0.0)
if tick > 0:
    rounded_value = round_to_tick(sl_premium, tick)

st.subheader("Result")
st.metric(label="SL Premium", value=f"{rounded_value:.2f}")
st.caption(f"Raw calc: {sl_premium:.6f}  |  Distance: {distance:.2f} ({distance_pct*100:.3f}%)")

st.divider()

with st.expander("Extras: Trail by % or Points (optional)"):
    tcol1, tcol2, tcol3 = st.columns(3)
    with tcol1:
        trail_pct = st.number_input("Trail % (e.g., 10 for 10%)", min_value=0.0, max_value=100.0, value=10.0, step=0.5)
    with tcol2:
        trail_pts = st.number_input("Trail Points", min_value=0.0, value=15.0, step=0.5)
    with tcol3:
        premium_for_trail = st.number_input("Premium for trail calc", min_value=0.0, value=premium, step=0.05)
    ce_sl_pct = premium_for_trail * (1 - trail_pct/100.0)
    ce_sl_pts = max(0.0, premium_for_trail - trail_pts)
    st.write(f"SL by %: **{ce_sl_pct:.2f}**  |  SL by Points: **{ce_sl_pts:.2f}**")

st.caption("Tip: For strict directional assumptions (long/short), switch to signed distance by removing the absolute value in the formula.")
