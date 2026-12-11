
import streamlit as st

st.title("💪 BMI Calculator")
st.write("Find out your Body Mass Index in seconds.")
name = st.text_input("Your name")
col1, col2 = st.columns(2)
height_cm = col1.number_input

