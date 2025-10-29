import pandas as pd
import streamlit as st

st.title("🧠 System Monitor Dashboard")

df = pd.read_csv("system_monitor_log.csv")
df["Timestamp"] = pd.to_datetime(df["Timestamp"])

# CPU Usage Line Chart
st.subheader("⚙️ CPU Usage Over Time")
st.line_chart(df.set_index("Timestamp")["CPU%"])

# Port Activity
st.subheader("🔌 Port Activity")
selected_port = st.selectbox("Filter by Port", sorted(df["Port"].unique()))
filtered = df[df["Port"] == selected_port]
st.area_chart(filtered.set_index("Timestamp")["CPU%"])

# Process Table
st.subheader("📋 Active Processes")
st.dataframe(df.groupby(["Process", "Port"]).size().reset_index(name="Occurrences"))