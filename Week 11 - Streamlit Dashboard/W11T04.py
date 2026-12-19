import streamlit as st
import pandas as pd
import time



st.set_page_config(page_title="Books Titles")

left, right = st.columns(2)
left.metric("Books Read", 11)
right.metric("To Read", 1)
st.sidebar.title("Filters")
region = st.sidebar.selectbox("Edition Region", ["UK", "EU", "US"])

tab1, tab2 = st.tabs(["Overview", "Details"])
tab1.write("Book summary goes here.")
tab2.write("Detailed book info goes here.")

with st.expander("Advanced options"):
    st.write("Extra reading settings")
chart_data = pd.DataFrame({"pages": [240, 185, 320]}, index=["book-a", "book-b", "book-c"])
st.bar_chart(chart_data)

st.button("Click me", key="click_left")
st.button("Click me", key="click_right")

@st.cache_data
def slow_load(n):
    time.sleep(1)
    return pd.DataFrame({"book_num": range(n)})


df = slow_load(5)
st.dataframe(df)

st.sidebar.selectbox("Book genre", ["fiction", "non-fiction"])
tab_overview, tab_by_group = st.tabs(["Overview", "By author"])
tab_overview.write(
    f"Catalog overview ({region} editions): 12 total tracked books (11 read, 1 to read)")

sev_tab_high, sev_tab_low = st.tabs(["Overdue", "On time"])
sev_tab_high.write("Overdue books needing attention now.")
@st.cache_data
def refresh_feed():
    return pd.DataFrame({"Author": ["Xar"], "status": ["overdue"]})

st.dataframe(refresh_feed())
env_col1, env_col2 = st.columns(2)
env_col1.metric("Pages/hr", 42)
env_col2.metric("Read %", 87)