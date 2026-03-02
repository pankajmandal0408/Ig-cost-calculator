import streamlit as st

st.set_page_config(page_title="Immunoglobulin Cost Calculator")

st.title("Immunoglobulin (IVIG/SCIG) Cost Calculator")

st.markdown("Calculate monthly treatment cost based on weight, dosing, and product rate.")

# --- Default Assumptions ---
DEFAULT_DOSE = 2.0       # g/kg/month (common IVIG regimen)
DEFAULT_RATE = 120.0     # $ per gram (typical US market estimate)

# --- Inputs ---
weight = st.number_input(
    "Patient Weight (kg)",
    min_value=1.0,
    value=70.0,
    step=1.0
)

dose = st.number_input(
    "Dose (g/kg/month)",
    min_value=0.1,
    value=DEFAULT_DOSE,
    step=0.1
)

rate = st.number_input(
    "Product Rate ($ per gram)",
    min_value=1.0,
    value=DEFAULT_RATE,
    step=1.0
)

# --- Calculation ---
total_grams = weight * dose
total_cost = total_grams * rate

# --- Output ---
st.subheader("Results")

st.write(f"**Total Immunoglobulin Required (Monthly):** {total_grams:.2f} grams")
st.write(f"**Estimated Monthly Cost:** ${total_cost:,.2f}")

# Annual projection
annual_cost = total_cost * 12
st.write(f"**Estimated Annual Cost:** ${annual_cost:,.2f}")

st.markdown("---")
st.caption("Note: Pricing varies by brand, indication, site of care, and payer contracts.")