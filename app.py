from datetime import date
import pandas as pd
import requests
import streamlit as st

API = "http://127.0.0.1:8000/predict"

def predict(data):
    return requests.post(API, json=data).json()

st.title("Maintenance Copilot")
check, fleet, work = st.tabs(["Check machine", "Priority", "Work order"])

with check:
    data = {
        "air_temp": st.slider("Air temperature (K)", 290, 310, 300),
        "process_temp": st.slider("Process temperature (K)", 300, 320, 310),
        "speed": st.slider("Speed (rpm)", 1000, 3000, 1500),
        "torque": st.slider("Torque (Nm)", 0, 80, 40),
        "tool_wear": st.slider("Tool wear (min)", 0, 260, 50),
    }
    if st.button("Check machine"):
        result = predict(data)
        st.metric("Failure risk score", f"{result['risk']:.0%}")
        if result["risk"] >= 0.5:
            st.error("High risk: inspect this machine.")
        else:
            st.success("Low risk: keep monitoring.")
        for col, drop in result["reasons"].items():
            st.write(f"**{col}**: a normal value lowers risk by {drop*100:.0f} points")

with fleet:
    machines = st.data_editor(pd.DataFrame(
        [["Lathe 1", 300, 310, 1500, 40, 30, 20000],
         ["Mill 2", 300, 310, 1350, 62, 210, 50000],
         ["Drill 3", 302, 310, 1320, 45, 90, 15000]],
        columns=["name", "air_temp", "process_temp", "speed",
                 "torque", "tool_wear", "downtime_cost"]))
    if st.button("Rank machines"):
        rows = []
        for m in machines.to_dict("records"):
            risk = predict(m)["risk"]
            rows.append({"name": m["name"], "risk": risk,
                         "expected_loss": round(risk * m["downtime_cost"])})
        st.dataframe(pd.DataFrame(rows).sort_values("expected_loss", ascending=False))

with work:
    name = st.selectbox("Machine", machines["name"])
    if st.button("Create work order"):
        m = machines[machines["name"] == name].to_dict("records")[0]
        result = predict(m)
        reasons = ", ".join(result["reasons"]) or "no single reading stands out"
        high = result["risk"] >= 0.5
        order = f"""WORK ORDER - {date.today()}
Machine: {name}
Priority: {"HIGH" if high else "ROUTINE"}
Failure risk score: {result['risk']:.0%}
Main factors: {reasons}
Action: {"Inspect before the next shift." if high else "Continue normal monitoring."}"""
        st.text(order)
        st.download_button("Download", order, f"{name}_workorder.txt")