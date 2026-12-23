import streamlit as st

# ‼️TO RUN --> python -m streamlit run c:/Users/sahas/OneDrive/Desktop/sahasra_code/celsius_to_farenhite_streamlit.py‼️
st.html("<h1 style='color: white; font-family: Bradley Hand ITC;'>Celsius to Fahrenheit converter🔥 ❄️</h1>")

col1,col2 = st.columns(2)


with col2:
    st.subheader("Celsius ➡️ Fahrenheit")
    user_c = st.text_input("CELSIUS👇:", placeholder="OR type your celsius")
    convert_result_f = st.button("CONVERT Celsius ➡️ Fahrenheit")
    if convert_result_f == True:
        if user_c:
            result_f = (float(user_c) * 9/5) + 32
            st.subheader(f"{user_c}°F is equal to {result_f:.2f}°C")
        else:
            st.warning("Please enter a Celsius value first!")

with col1:
    st.subheader("Fahrenheit ➡️ Celsius")
    user_f = st.text_input("FAHRENHEIT👇:", placeholder="type your fahrenheit...")
    convert_result_c = st.button("CONVERT Fahrenheit ➡️ Celsius")
    if convert_result_c == True:
        if user_f:
            result_c = (float(user_f) - 32) * 5/9
            st.subheader(f"{user_f}°F is equal to {result_c:.2f}°C")
        else:
            st.warning("Please enter a Fahrenheit value first!")
