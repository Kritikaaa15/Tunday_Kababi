import streamlit as st
import subprocess
import sys
import os

st.set_page_config(
    page_title="Tunday Kababi Restaurant Analytics",
    page_icon="🍽️",
    layout="wide"
)

st.title("🍽️ Tunday Kababi Restaurant Analytics Dashboard")
st.markdown("---")

st.sidebar.title("Navigation")

analysis = st.sidebar.radio(
    "Select Analysis",
    (
        "EDA",
        "Sales Analysis",
        "Menu Analysis",
        "Customer Analysis",
        "Rating Analysis",
        "Revenue Analysis",
        "Waiting Time Analysis",
        "Time Analysis",
        "Sweetviz Report"
    )
)

st.header(analysis)

def run_script(script):
    if os.path.exists(script):
        result = subprocess.run(
            [sys.executable, script],
            capture_output=True,
            text=True
        )

        if result.stdout:
            st.text(result.stdout)

        if result.stderr:
            st.error(result.stderr)

    else:
        st.warning(f"{script} not found.")

if analysis == "EDA":
    run_script("1EDA.py")

elif analysis == "Sales Analysis":
    run_script("2Sales_Analysis.py")

elif analysis == "Menu Analysis":
    run_script("3menu_analysis.py")

elif analysis == "Customer Analysis":
    run_script("4customer_analysis.py")

elif analysis == "Rating Analysis":
    run_script("5Rating_Analysis.py")

elif analysis == "Revenue Analysis":
    run_script("6revenue_analysis.py")

elif analysis == "Waiting Time Analysis":
    run_script("7Watingtime_Analysis.py")

elif analysis == "Time Analysis":
    run_script("8Time_Analysis.py")

elif analysis == "Sweetviz Report":
    if os.path.exists("Sweetviz_Report.html"):
        with open("Sweetviz_Report.html", "r", encoding="utf-8") as f:
            html = f.read()

        st.components.v1.html(html, height=900, scrolling=True)
    else:
        st.warning("Sweetviz report not found.")