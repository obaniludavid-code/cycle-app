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

date_str = next_period.strftime("%Y%m%d")
    cal_url = f"https://calendar.google.com/calendar/render?action=TEMPLATE&text=Next Period - My Cycle Calculator&dates={date_str}/{date_str}&details=Your next period is expected today."
    st.link_button("Add Next Period to Google Calendar", cal_url)

    ovulation = last + timedelta(days=cycle-14)
    ovu_str = ovulation.strftime("%Y%m%d")
    ovu_url = f"https://calendar.google.com/calendar/render?action=TEMPLATE&text=Ovulation Day&dates={ovu_str}/{ovu_str}&details=Ovulation day."
    st.link_button("Add Ovulation to Google Calendar", ovu_url)
