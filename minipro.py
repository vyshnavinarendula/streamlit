import streamlit as st

st.title("🔄 Unit Converter (Integer Input)")

option = st.selectbox(
    "Choose conversion",
    ("Kilometers to Meters", "Meters to Kilometers",
     "Kilograms to Grams", "Grams to Kilograms",
     "Celsius to Fahrenheit", "Fahrenheit to Celsius")
)

# Integer input only
value = st.number_input("Enter value", step=1, format="%d")

if st.button("Convert"):
    if option == "Kilometers to Meters":
        result = value * 1000
    elif option == "Meters to Kilometers":
        result = value // 1000
    elif option == "Kilograms to Grams":
        result = value * 1000
    elif option == "Grams to Kilograms":
        result = value // 1000
    elif option == "Celsius to Fahrenheit":
        result = (value * 9 // 5) + 32
    elif option == "Fahrenheit to Celsius":
        result = (value - 32) * 5 // 9

    st.success(f"Converted Value: {result}")