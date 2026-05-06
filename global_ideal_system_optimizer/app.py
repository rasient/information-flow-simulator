import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(
    page_title="Global Ideal System Optimizer",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Global Ideal System Optimizer")
st.caption("A systems-thinking prototype for comparing ideal futures, default futures, and coordination risks.")

st.markdown("""
Most systems do not fail because the model looks bad on paper.

They fail because reality is noisy, incentives are misaligned, trust is weak, and adaptation is slower than disruption.

This tool helps explore one question:

**What system conditions make better futures easier, rewarded, and repeated?**
""")

with st.sidebar:
    st.header("System Design Inputs")

    incentive_alignment = st.slider("Incentive alignment", 0, 100, 45)
    verifiable_trust = st.slider("Verifiable trust", 0, 100, 40)
    shared_reality = st.slider("Shared reality", 0, 100, 35)
    adaptation_speed = st.slider("Adaptation speed", 0, 100, 40)
    infrastructure_resilience = st.slider("Infrastructure resilience", 0, 100, 50)
    reinforcement_design = st.slider("Reinforcement design", 0, 100, 35)
    local_global_balance = st.slider("Local-global balance", 0, 100, 45)
    complexity_management = st.slider("Complexity management", 0, 100, 40)

    st.divider()
    st.header("Scenario pressure")
    ai_disruption = st.slider("AI disruption speed", 0, 100, 75)
    geopolitical_pressure = st.slider("Geopolitical pressure", 0, 100, 65)
    resource_pressure = st.slider("Energy / water / food pressure", 0, 100, 60)

inputs = {
    "Incentive alignment": incentive_alignment,
    "Verifiable trust": verifiable_trust,
    "Shared reality": shared_reality,
    "Adaptation speed": adaptation_speed,
    "Infrastructure resilience": infrastructure_resilience,
    "Reinforcement design": reinforcement_design,
    "Local-global balance": local_global_balance,
    "Complexity management": complexity_management,
}

pressure = {
    "AI disruption": ai_disruption,
    "Geopolitical pressure": geopolitical_pressure,
    "Resource pressure": resource_pressure,
}

def weighted_score(values):
    weights = {
        "Incentive alignment": 1.25,
        "Verifiable trust": 1.15,
        "Shared reality": 1.20,
        "Adaptation speed": 1.10,
        "Infrastructure resilience": 1.05,
        "Reinforcement design": 1.15,
        "Local-global balance": 1.00,
        "Complexity management": 1.10,
    }
    return sum(values[k] * weights[k] for k in values) / sum(weights.values())

system_health = weighted_score(inputs)
pressure_score = np.mean(list(pressure.values()))
fragility = max(0, pressure_score - system_health)

def classify_future(score, fragility):
    if score >= 75 and fragility < 20:
        return "Coordinated Stability", "High trust, fast adaptation, strong reinforcement of better patterns."
    if score >= 60:
        return "Managed Transition", "Progress is possible, but weak points need active governance."
    if fragility >= 35:
        return "Fragmented Adaptation", "Default incentives dominate and groups adapt unevenly."
    if score < 45:
        return "Loop Trap", "Short-term survival loops dominate long-term system building."
    return "Unstable Optimization", "Parts improve locally, but the whole system remains fragile."

trajectory, trajectory_text = classify_future(system_health, fragility)

classes = pd.DataFrame({
    "Social group": [
        "Low-income / vulnerable",
        "Working class",
        "Middle class",
        "High-skill professionals",
        "Capital owners / institutions"
    ],
    "Outcome score": [
        system_health * 0.45 + adaptation_speed * 0.20 + infrastructure_resilience * 0.20 + reinforcement_design * 0.15 - fragility * 0.35,
        system_health * 0.55 + adaptation_speed * 0.20 + incentive_alignment * 0.15 + shared_reality * 0.10 - fragility * 0.25,
        system_health * 0.65 + adaptation_speed * 0.15 + verifiable_trust * 0.10 + complexity_management * 0.10 - fragility * 0.15,
        system_health * 0.70 + adaptation_speed * 0.20 + complexity_management * 0.10 - fragility * 0.08,
        system_health * 0.60 + infrastructure_resilience * 0.15 + verifiable_trust * 0.15 + incentive_alignment * 0.10 - fragility * 0.05,
    ]
})

classes["Outcome score"] = classes["Outcome score"].clip(0, 100)

col1, col2, col3, col4 = st.columns(4)
col1.metric("System health", f"{system_health:.1f}/100")
col2.metric("Pressure", f"{pressure_score:.1f}/100")
col3.metric("Fragility gap", f"{fragility:.1f}")
col4.metric("Trajectory", trajectory)

st.info(trajectory_text)

tab1, tab2, tab3, tab4 = st.tabs([
    "System map",
    "Social outcomes",
    "Risks",
    "Interventions"
])

with tab1:
    st.subheader("System design dimensions")

    dim_df = pd.DataFrame({
        "Dimension": list(inputs.keys()),
        "Score": list(inputs.values())
    })

    fig = px.bar(dim_df, x="Dimension", y="Score", range_y=[0, 100])
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    **Interpretation**

    A system becomes more stable when better behavior is not only understood, but reinforced.

    Awareness helps.  
    But reinforcement changes behavior.
    """)

with tab2:
    st.subheader("Estimated outcomes by social group")
    fig2 = px.bar(classes, x="Social group", y="Outcome score", range_y=[0, 100])
    st.plotly_chart(fig2, use_container_width=True)

    st.dataframe(classes, use_container_width=True)

    st.markdown("""
    **Key idea**

    The ideal future is usually not the most likely future.

    The most likely future is the one that follows default incentives unless the system is redesigned.
    """)

with tab3:
    st.subheader("Risk profile")

    risk_df = pd.DataFrame({
        "Risk": [
            "AI-job synchronization failure",
            "Infrastructure fragility",
            "Narrative fragmentation",
            "Coordination collapse",
            "Short-term loop trap",
            "Geopolitical escalation pressure"
        ],
        "Risk score": [
            max(0, ai_disruption - adaptation_speed),
            max(0, resource_pressure - infrastructure_resilience),
            max(0, 100 - shared_reality),
            max(0, 100 - ((incentive_alignment + verifiable_trust) / 2)),
            max(0, 100 - reinforcement_design),
            max(0, geopolitical_pressure - local_global_balance)
        ]
    })

    fig3 = px.bar(risk_df, x="Risk", y="Risk score", range_y=[0, 100])
    st.plotly_chart(fig3, use_container_width=True)
    st.dataframe(risk_df, use_container_width=True)

with tab4:
    st.subheader("Recommended interventions")

    interventions = []

    if incentive_alignment < 60:
        interventions.append(("Incentive alignment", "Reward coordination, not only individual optimization."))
    if verifiable_trust < 60:
        interventions.append(("Verifiable trust", "Create transparent proof systems, audits, shared dashboards, or trusted intermediaries."))
    if shared_reality < 60:
        interventions.append(("Shared reality", "Build common data layers and reduce narrative fragmentation."))
    if adaptation_speed < ai_disruption:
        interventions.append(("Adaptation speed", "Accelerate reskilling, bridge roles, and policy feedback cycles."))
    if infrastructure_resilience < resource_pressure:
        interventions.append(("Infrastructure resilience", "Invest in redundancy, distributed energy, water resilience, and transport flexibility."))
    if reinforcement_design < 60:
        interventions.append(("Reinforcement design", "Make better behaviors easier, visible, rewarded, and repeated."))
    if local_global_balance < 60:
        interventions.append(("Local-global balance", "Design global goals with local adoption incentives."))
    if complexity_management < 60:
        interventions.append(("Complexity management", "Govern interfaces between systems, not only the systems themselves."))

    if not interventions:
        st.success("The system is strong across most dimensions. Focus on maintenance and monitoring.")
    else:
        for area, action in interventions:
            st.markdown(f"**{area}** → {action}")

    st.divider()

    st.subheader("Prototype thesis")
    st.markdown("""
    The future will not be decided only by better technology.

    It will be decided by whoever can turn coordination into infrastructure.
    """)

st.divider()

with st.expander("About this model"):
    st.markdown("""
    This is not a scientific prediction model.

    It is a strategic systems-thinking prototype.

    It helps visualize how incentives, trust, adaptation, infrastructure, and reinforcement loops interact.
    """)
