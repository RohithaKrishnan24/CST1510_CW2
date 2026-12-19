# 01_displaying_data.py
import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby", "Router-B" , "Router-J" , "Switch-9" , "Server-10" , "Router-3" , "Server-98" , "Server-61"],
    "type": ["router", "switch", "access point", "router" , "router" , "switch" , "server" , "router" , "server" , "server"],
    "open_issues": [12, 3, 0, 45 , 54 , 14 , 87 , 55 , 88 , 32],
})

st.dataframe(df)
st.table(df.head(2))
st.metric("Devices online", 10, delta=-1)

flagged_count = int((df["open_issues"] >= 50).sum())
st.metric ("Flagged Rows" , flagged_count)
if flagged_count == 0:
    st.success("All devices are normal")
elif flagged_count == 1:
    st.warning("Warning - 1 device needs attention")
else: 
    st.error("High Alert! Multiple devices need immediate attention")



# 02_input_widgets_and_filtering.py

options = ["all"] + sorted(df["type"].unique())
chosen_type = st.selectbox("Type", options)

if chosen_type != "all":
    filtered = df[df["type"] == chosen_type]
else:
    filtered = df

st.dataframe(filtered)
st.metric("Showing", len(filtered))

threshold = st.slider("Minimum open issues", 0, 50, 0)
above_threshold = df[df["open_issues"] >= threshold]
st.write(f"{len(above_threshold)} device(s) with {threshold}+ open issues")

show_only_flagged = st.checkbox("Show only devices with issues")
if show_only_flagged:
    st.dataframe(df[df["open_issues"] > 0])
else:
    st.dataframe(df)

survey_df = pd.DataFrame({"category": ["bug", "feature", "bug"], "score": [2, 5, 3]})
chosen_category = st.selectbox("Category", ["all"] + sorted(survey_df["category"].unique()))
category_filtered = survey_df if chosen_category == "all" else survey_df[survey_df["category"] == chosen_category]
st.metric("Average score", category_filtered["score"].mean())              # AI / Data Science

incidents_df = pd.DataFrame({"ip": ["10.0.0.5", "10.0.0.9"], "severity": ["high", "low"]})
chosen_severity = st.selectbox("Severity", ["all"] + sorted(incidents_df["severity"].unique()))
severity_filtered = incidents_df if chosen_severity == "all" else incidents_df[incidents_df["severity"] == chosen_severity]
st.dataframe(severity_filtered)

# 03_more_widgets_and_charts.py

import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "day": pd.date_range("2026-10-01", periods=10),
    "city": ["Abu Dhabi", "Dubai"] * 5,
    "sales": [12, 99, 15, 41, 18, 14, 20, 93, 22, 57],
})

st.title("Sales in Market")


cities = sorted(df["city"].unique())
chosen = st.multiselect("Cities", cities, default=cities)
maximum = st.number_input("Maximum sales", max_value=200, value=200, step=1)

filtered = df[df["city"].isin(chosen) & (df["sales"] <= maximum)]
st.metric("Rows shown", len(filtered))

if filtered.empty:
    st.warning("No rows match these filters.")
else:
    st.line_chart(filtered.set_index("day")["sales"])
    st.dataframe(filtered, hide_index=True)