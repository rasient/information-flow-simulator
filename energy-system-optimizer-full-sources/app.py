
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Energy System Optimizer FULL", layout="wide")

st.title("⚡ Energy System Optimizer — FULL SOURCES")
st.caption("Including solar, wind, nuclear, gas, hydro, battery, fusion, geothermal, wave, tidal, biomass")

SOURCES = {
    "Solar": {"cost": 25, "emissions": 5, "reliability": 35, "flexibility": 40, "maturity": 95},
    "Wind": {"cost": 35, "emissions": 7, "reliability": 45, "flexibility": 45, "maturity": 90},
    "Nuclear": {"cost": 75, "emissions": 8, "reliability": 92, "flexibility": 35, "maturity": 85},
    "Gas": {"cost": 60, "emissions": 65, "reliability": 80, "flexibility": 88, "maturity": 95},
    "Hydro": {"cost": 45, "emissions": 6, "reliability": 78, "flexibility": 82, "maturity": 90},
    "Battery Storage": {"cost": 65, "emissions": 15, "reliability": 65, "flexibility": 95, "maturity": 75},
    "Fusion": {"cost": 90, "emissions": 4, "reliability": 88, "flexibility": 60, "maturity": 20},
    "Geothermal": {"cost": 55, "emissions": 10, "reliability": 85, "flexibility": 50, "maturity": 80},
    "Wave": {"cost": 85, "emissions": 6, "reliability": 40, "flexibility": 35, "maturity": 30},
    "Tidal": {"cost": 80, "emissions": 5, "reliability": 65, "flexibility": 45, "maturity": 50},
    "Biomass": {"cost": 60, "emissions": 30, "reliability": 75, "flexibility": 70, "maturity": 85},
}

st.sidebar.header("Energy mix")

mix = {}
for s in SOURCES:
    mix[s] = st.sidebar.slider(s, 0, 100, 5)

def normalize(m):
    total = sum(m.values())
    return {k: (v/total*100 if total>0 else 0) for k,v in m.items()}

mix = normalize(mix)

df = []
for s, share in mix.items():
    props = SOURCES[s]
    df.append({
        "Source": s,
        "Share": share,
        **props
    })

df = pd.DataFrame(df)

st.subheader("Portfolio mix")
st.plotly_chart(px.pie(df, names="Source", values="Share"), use_container_width=True)

st.subheader("System metrics")

cost = (df["Share"]*df["cost"]).sum()/100
emissions = (df["Share"]*df["emissions"]).sum()/100
reliability = (df["Share"]*df["reliability"]).sum()/100
flexibility = (df["Share"]*df["flexibility"]).sum()/100
maturity = (df["Share"]*df["maturity"]).sum()/100

c1,c2,c3,c4,c5 = st.columns(5)
c1.metric("Cost", f"{cost:.1f}")
c2.metric("Emissions", f"{emissions:.1f}")
c3.metric("Reliability", f"{reliability:.1f}")
c4.metric("Flexibility", f"{flexibility:.1f}")
c5.metric("Maturity", f"{maturity:.1f}")

st.subheader("Source comparison")
st.plotly_chart(px.bar(df, x="Source", y=["cost","emissions","reliability","flexibility","maturity"], barmode="group"), use_container_width=True)

st.subheader("Key insight")

st.markdown("""
No single source wins.

Solar + wind need storage  
Nuclear + fusion give stability  
Geothermal gives steady baseload  
Wave + tidal are niche but predictable  
Biomass adds flexibility  

👉 The system wins, not the source.
""")

st.caption("Prototype for system thinking — not engineering accuracy")
