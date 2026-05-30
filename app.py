import streamlit as st
import json
import pandas as pd

from scheduler.engine import SchedulerEngine

scenario_files = {
    "Scenario 1":"scenarios/scenario1.json",
    "Scenario 2":"scenarios/scenario2.json",
    "Scenario 3":"scenarios/scenario3.json",
    "Scenario 4":"scenarios/scenario4.json",
    "Scenario 5":"scenarios/scenario5.json"
}

st.title("Bus Charging Scheduler")

selected = st.selectbox(
    "Choose Scenario",
    list(scenario_files.keys())
)

with open(
    scenario_files[selected]
) as f:

    scenario=json.load(f)

st.subheader("Scenario Input")

st.dataframe(
    pd.DataFrame(
        scenario["buses"]
    )
)

st.sidebar.header(
    "Weights"
)

scenario["weights"]["individual"]=st.sidebar.slider(
    "Individual",
    0.0,
    5.0,
    float(
        scenario["weights"]["individual"]
    )
)

scenario["weights"]["operator"]=st.sidebar.slider(
    "Operator",
    0.0,
    5.0,
    float(
        scenario["weights"]["operator"]
    )
)

scenario["weights"]["overall"]=st.sidebar.slider(
    "Overall",
    0.0,
    5.0,
    float(
        scenario["weights"]["overall"]
    )
)

engine=SchedulerEngine(
    scenario
)

results,station_usage=engine.run()

rows=[]

for bus in results:

    rows.append({
        "Bus":bus.bus_id,
        "Operator":bus.operator,
        "Direction":bus.direction,
        "Plan":" → ".join(bus.plan),
        "Total Wait":bus.total_wait,
        "Arrival":bus.arrival_time
    })

st.subheader(
    "Per Bus Timetable"
)

st.dataframe(
    pd.DataFrame(rows)
)

st.subheader(
    "Per Station View"
)

for station,data in station_usage.items():

    st.write(f"### Station {station}")

    st.dataframe(
        pd.DataFrame(data)
    )