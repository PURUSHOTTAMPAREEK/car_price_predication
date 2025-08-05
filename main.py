import streamlit as st
import pandas as pd

# Load dataset
df = pd.read_csv("all_cars_datset_final.csv")

# Clean Price
def convert_price(price):
    try:
        price = price.replace("Rs.", "").strip()
        if "Crore" in price:
            return float(price.replace("Crore", "").strip()) * 100
        elif "Lakh" in price:
            return float(price.replace("Lakh", "").strip())
    except:
        return None

df["Price"] = df["Price"].apply(convert_price)

# Clean Mileage
def clean_mileage(val):
    try:
        return float(val.replace("kmpl", "").strip())
    except:
        return None

df["Mileage"] = df["Mileage"].apply(clean_mileage)

# Drop missing values
df = df.dropna(subset=["Price", "Mileage"])

# ---------------------- Streamlit UI ---------------------- #

st.title("🚗 Car Recommender App")

# Brand dropdown
brand_list = sorted(df["Brand"].dropna().unique())
selected_brand = st.selectbox("Select Brand", brand_list)

# Budget slider
budget = st.slider("Select Your Budget (in Lakhs)", min_value=3, max_value=50, value=10)

# Mileage slider
min_mileage = st.slider("Minimum Mileage Required (kmpl)", min_value=5, max_value=35, value=15)

# Search Button
if st.button("🔍 Search Cars"):
    # Filter
    filtered = df[
        (df["Brand"] == selected_brand) &
        (df["Price"] <= budget) &
        (df["Mileage"] >= min_mileage)
    ].sort_values("Price")

    # Show results
    st.subheader("✅ Recommended Cars")
    if filtered.empty:
        st.warning("😕 No cars found. Try increasing budget or reducing mileage.")
        # Optional alternative suggestions
        alt = df[df["Brand"] == selected_brand].sort_values("Price").head(3)
        st.info("🔁 Some alternatives from same brand:")
        st.dataframe(alt[["Car Name", "Price", "Mileage"]])
    else:
        st.dataframe(filtered[["Car Name", "Price", "Mileage", "Power (BHP)", "FY2024(sales)"]].reset_index(drop=True))
