
import streamlit as st
from core.ai_runtime_graph import generate_runtime_graph
from core.ui_labels import LABELS

st.title("Operational Coordination Intelligence Platform")

prompt = st.text_area(
    "Describe a system",
    "Model Hungary during an energy crisis affecting healthcare and logistics."
)

if st.button("Generate"):
    graph = generate_runtime_graph(prompt)

    st.subheader("Nodes")

    for node in graph["nodes"]:
        meta = LABELS.get(node["type"], {})
        st.markdown(
            f"{meta.get('icon','🔹')} **{node['name']}**"
        )

    st.subheader("Dependencies")

    for dep in graph["dependencies"]:
        st.write(f"{dep['from']} → {dep['to']} ({dep['weight']})")
