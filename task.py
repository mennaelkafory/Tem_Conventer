import streamlit as st
st.title("Welcome 😊")
st.subheader("🌡 Temperature Converter")

# -----------------------------
# Input temperature
# -----------------------------
temp = st.number_input("Enter Temperature:", value=0.0)

# -----------------------------
# Select conversion type
# -----------------------------
option = st.selectbox("Choose Conversion Type:", [
    "Celsius (°C) → Fahrenheit (°F)",
    "Fahrenheit (°F) → Celsius (°C)",
    "Celsius (°C) → Kelvin (K)",
    "Kelvin (K) → Celsius (°C)",
    "Fahrenheit (°F) → Kelvin (K)",
    "Kelvin (K) → Fahrenheit (°F)"
])

# -----------------------------
# Convert Button
# -----------------------------
if st.button("Convert"):
    if option == "Celsius (°C) → Fahrenheit (°F)":
        result = (temp * 9/5) + 32
        st.success(f"Result: {result:.2f} °F")

    elif option == "Fahrenheit (°F) → Celsius (°C)":
        result = (temp - 32) * 5/9
        st.success(f"Result: {result:.2f} °C")

    elif option == "Celsius (°C) → Kelvin (K)":
        result = temp + 273.15
        st.success(f"Result: {result:.2f} K")

    elif option == "Kelvin (K) → Celsius (°C)":
        result = temp - 273.15
        st.success(f"Result: {result:.2f} °C")

    elif option == "Fahrenheit (°F) → Kelvin (K)":
        result = (temp - 32) * 5/9 + 273.15
        st.success(f"Result: {result:.2f} K")

    elif option == "Kelvin (K) → Fahrenheit (°F)":
        result = (temp - 273.15) * 9/5 + 32
        st.success(f"Result: {result:.2f} °F")