
import streamlit as st
import pandas as pd
import plotly.express as px
import random
from datetime import datetime
from pathlib import Path

# Page settings
st.set_page_config(
    page_title="Predictive Maintenance System",
    layout="wide"
)

# CSV file location: same folder as app.py
DATA_FILE = Path(__file__).parent / "machine_sensor_data.csv"

st.title("AI-Based Predictive Maintenance System")
st.write("Automatic Industrial Machine Monitoring Dashboard")

st.info("New simulated sensor readings are collected every 5 seconds.")

# Create CSV file if it does not exist
if not DATA_FILE.exists():
    pd.DataFrame(
        columns=["Time", "Temperature", "Vibration", "Status"]
    ).to_csv(DATA_FILE, index=False)


@st.fragment(run_every="5s")
def live_dashboard():

    # Generate automatic sample readings
    temperature = round(random.uniform(55, 75), 1)
    vibration = round(random.uniform(5, 12), 1)

    # Occasionally generate an abnormal reading for demonstration
    if random.random() < 0.12:
        if random.choice([True, False]):
            temperature = round(random.uniform(82, 95), 1)
        else:
            vibration = round(random.uniform(16, 21), 1)

    # Check machine condition
    if temperature > 80 or vibration > 15:
        status = "Warning"
        recommendation = "Inspect the machine and schedule maintenance."
    else:
        status = "Normal"
        recommendation = "Continue normal monitoring."

    # Create a new reading
    new_reading = pd.DataFrame([{
        "Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Temperature": temperature,
        "Vibration": vibration,
        "Status": status
    }])

    # Automatically save reading to CSV
    new_reading.to_csv(
        DATA_FILE,
        mode="a",
        header=False,
        index=False
    )

    # Load complete history
    history = pd.read_csv(DATA_FILE)

    # Current machine status
    st.subheader("Live Machine Status")

    if status == "Warning":
        st.error("WARNING: Maintenance Required!")
        st.warning(recommendation)
    else:
        st.success("Machine Status: Normal")
        st.write(recommendation)

    # Current sensor readings
    col1, col2, col3 = st.columns(3)

    col1.metric("Temperature", f"{temperature} °C")
    col2.metric("Vibration", vibration)
    col3.metric("Total Readings", len(history))

    st.caption(
        "Last updated: " +
        datetime.now().strftime("%H:%M:%S")
    )

    # Sensor history
    st.subheader("Automatic Sensor Reading History")

    st.dataframe(
        history.tail(20),
        use_container_width=True,
        hide_index=True
    )

    # Temperature chart
    st.subheader("Temperature History")

    temperature_chart = px.line(
        history.tail(50),
        x="Time",
        y="Temperature",
        markers=True,
        title="Machine Temperature Over Time"
    )

    st.plotly_chart(
        temperature_chart,
        use_container_width=True
    )

    # Vibration chart
    st.subheader("Vibration History")

    vibration_chart = px.line(
        history.tail(50),
        x="Time",
        y="Vibration",
        markers=True,
        title="Machine Vibration Over Time"
    )

    st.plotly_chart(
        vibration_chart,
        use_container_width=True
    )

    # Health summary
    st.subheader("Machine Health Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Highest Temperature",
        f"{history['Temperature'].max()} °C"
    )

    col2.metric(
        "Highest Vibration",
        history["Vibration"].max()
    )

    warning_count = (history["Status"] == "Warning").sum()

    col3.metric(
        "Warning Readings",
        int(warning_count)
    )

    # Download complete CSV history
    st.subheader("Download Machine Data")

    csv_data = DATA_FILE.read_bytes()

    st.download_button(
        label="Download Complete Sensor History",
        data=csv_data,
        file_name="machine_sensor_data.csv",
        mime="text/csv"
    )


# Run live dashboard
live_dashboard()

st.caption(
    "Student demonstration prototype using simulated sensor data. "
    "It does not use a trained AI model or real machine sensors. "
    "Temperature and vibration thresholds are illustrative."
)
