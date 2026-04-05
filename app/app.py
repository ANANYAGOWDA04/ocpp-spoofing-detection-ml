import streamlit as st
import pandas as pd
import json
import time
import seaborn as sns
import matplotlib.pyplot as plt
from streamlit_agraph import agraph, Node, Edge, Config
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

st.set_page_config(page_title="OCPP Spoofing Detection", layout="wide")

st.title("⚡ OCPP Spoofing Detection Dashboard")

log_file = "attack_logs.json"


def load_logs():
    try:
        data = []
        with open(log_file, "r") as f:
            for line in f:
                data.append(json.loads(line))
        return pd.DataFrame(data)
    except:
        return pd.DataFrame()


while True:

    df = load_logs()
    if not df.empty:

        st.subheader("Live Charging Packets")
        st.dataframe(df)

        # -------------------------
        # Attack Detection Metrics
        # -------------------------

        attacks = df[df["status"] == "Attack Detected"]
        normal = df[df["status"] == "Normal"]

        if not attacks.empty:
            st.error("🚨 SPOOFING ATTACK DETECTED!")

        col1, col2 = st.columns(2)

        col1.metric("Normal Packets", len(normal))
        col2.metric("Detected Attacks", len(attacks))

        # -------------------------
        # Attack Activity Chart
        # -------------------------

        st.subheader("Attack Activity")
        st.bar_chart(df["status"].value_counts())

        # -------------------------
        # Attack Type Distribution
        # -------------------------

        st.subheader("Attack Type Distribution")

        if "log_type" in df.columns:
            st.bar_chart(df["log_type"].value_counts())
        else:
            st.info("Attack type data not available yet")

        # -------------------------
        # Packet Activity Timeline
        # -------------------------

        st.subheader("Packet Activity Over Time")

        chart_data = df.groupby("time").size()
        st.line_chart(chart_data)

        # -------------------------
        # Suspicious Stations
        # -------------------------

        st.subheader("Stations with Detected Attacks")

        attack_stations = attacks["station_id"].value_counts()

        if not attack_stations.empty:
            st.bar_chart(attack_stations)
        else:
            st.info("No suspicious stations detected yet")

        # -------------------------
        # Attack Heatmap
        # -------------------------

        st.subheader("Attack Heatmap")

        pivot = df.pivot_table(
            index="station_id",
            values="status",
            aggfunc=lambda x: (x == "Attack Detected").sum()
        )

        fig, ax = plt.subplots()

        sns.heatmap(pivot, annot=True, cmap="Reds", ax=ax)

        st.pyplot(fig)

        # -------------------------
        # AI ATTACK PREDICTION
        # -------------------------

        st.subheader("🔎 AI Attack Prediction")

        top_station = None

        if len(df) > 5:

            df["attack_flag"] = df["status"].apply(
                lambda x: 1 if x == "Attack Detected" else 0
            )

            X = df[["station_id", "packet_size", "meter_value", "response_time"]]
            y = df["attack_flag"]

            try:

                X_train, X_test, y_train, y_test = train_test_split(
                    X, y, test_size=0.2
                )

                model = LogisticRegression()

                model.fit(X_train, y_train)

                df["attack_probability"] = model.predict_proba(X)[:, 1]

                prediction = (
                    df.groupby("station_id")["attack_probability"]
                    .mean()
                    .sort_values(ascending=False)
                )

                top_station = prediction.index[0]

                st.warning(
                    f"⚠ Station {top_station} is most likely to be attacked next"
                )

            except:
                st.info("Prediction model initializing...")

        else:
            st.info("Collecting data for AI prediction...")

        # -------------------------
        # EV Charging Network Graph
        # -------------------------

        st.subheader("EV Charging Network Activity")

        nodes = []
        edges = []

        stations = df["station_id"].unique()

        for station in stations:

            station_data = df[df["station_id"] == station]

            attack_count = len(
                station_data[station_data["status"] == "Attack Detected"]
            )

            color = "green"
            size = 25

            # attacked stations
            if attack_count > 0:
                color = "red"

            # predicted station
            if top_station is not None and station == top_station:
                color = "orange"
                size = 40

            nodes.append(
                Node(
                    id=str(station),
                    label=f"Station {station}",
                    size=size,
                    color=color
                )
            )

            edges.append(
                Edge(
                    source=str(station),
                    target="Central Server"
                )
            )

        # central server
        nodes.append(
            Node(
                id="Central Server",
                label="Central Server",
                size=45,
                color="blue"
            )
        )

        config = Config(
            width=900,
            height=500,
            directed=True,
            physics=True,
            hierarchical=False
        )

        agraph(nodes=nodes, edges=edges, config=config)

    else:
        st.info("Waiting for packets...")

    time.sleep(2)
    st.rerun()