import streamlit as st
from datetime import date, timedelta
st.title("My Cycle Calculator 💖") 
st.markdown("<style>div.stButton > button{background-color:#ff69b4;color:white;border-radius:20px}</style>", unsafe_allow_html=True) 
st.markdown("### Know your body, soft life 💖")
last = st.date_input("Last period start date")
cycle = st.number_input("Cycle length (days)", 21, 35, 28) 
if st.button("Calculate 💖"):
    next_period = last + timedelta(days=cycle)
    st.success(f"Your next period: {next_period}")
    st.info(f"Ovulation around: {last + timedelta(days=cycle-14)}")
    st.warning(f"Fertile window: {last + timedelta(days=cycle - 19)} to {last + timedelta(days=cycle - 13)}")
    st.balloons() 