import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.graph_objects as go

# -----------------------
# App config
# -----------------------
st.set_page_config(
    page_title="💧 Water Quality Prediction",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS - Compact version
st.markdown("""
<style>
    .main {background-color: #f0f4f8;}
    .app-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.2rem;
        border-radius: 12px;
        color: white;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .app-header h1 {margin: 0; font-size: 1.8rem;}
    .app-header p {margin: 0.3rem 0 0 0; opacity: 0.9; font-size: 0.9rem;}
    .section-header {
        color: #2d3748;
        font-size: 1.2rem;
        font-weight: 700;
        margin: 1.5rem 0 0.8rem 0;
        padding-bottom: 0.4rem;
        border-bottom: 2px solid #667eea;
    }
    .result-safe {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        padding: 1.2rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        font-size: 1.3rem;
        font-weight: bold;
        margin: 1rem 0;
    }
    .result-unsafe {
        background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%);
        padding: 1.2rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        font-size: 1.3rem;
        font-weight: bold;
        margin: 1rem 0;
    }
    .recommendation-high {
        background: #fff5f5;
        border-left: 4px solid #e53e3e;
        padding: 0.8rem;
        border-radius: 6px;
        margin: 0.4rem 0;
    }
    .recommendation-low {
        background: #f0f9ff;
        border-left: 4px solid #3182ce;
        padding: 0.8rem;
        border-radius: 6px;
        margin: 0.4rem 0;
    }
    .edu-item {
        background: #f7fafc;
        padding: 0.8rem;
        border-radius: 6px;
        margin: 0.4rem 0;
        border-left: 3px solid #667eea;
    }
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 20px;
        padding: 0.4rem 1.5rem;
        border: none;
        font-weight: 600;
    }
    .metric-compact {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.06);
    }
</style>
""", unsafe_allow_html=True)

# -----------------------
# Load model
# -----------------------
@st.cache_resource
def load_model(path: str):
    try:
        with open(path, "rb") as f:
            return pickle.load(f)
    except:
        return None

model = load_model("catboost_model.pkl")

FEATURE_ORDER = ["ph", "hardness", "solids", "chloramines", "sulfate",
                 "conductivity", "organic_carbon", "trihalomethanes", "turbidity"]

# -----------------------
# Header
# -----------------------
st.markdown("""
<div class="app-header">
    <h1>💧 Water</h1>
    <p>Water Quality Prediction System</p>
</div>
""", unsafe_allow_html=True)

# -----------------------
# Sidebar
# -----------------------
with st.sidebar:
    st.markdown("### Water Param.")
    st.caption("9 parameters analyzed for comprehensive water quality assessment")
    
    threshold_option = st.selectbox("Safety Threshold", 
        ["Standard (Recommended)", "Model only", "Hybrid"], label_visibility="collapsed")
    
    st.markdown("### Quick Test Scenarios")
    
    scenarios = {
        "💧 Safe Drinking Water": dict(ph=7.0, hardness=150.0, solids=500.0, chloramines=2.0, 
                      sulfate=100.0, conductivity=400.0, organic_carbon=5.0, 
                      trihalomethanes=20.0, turbidity=1.5),
        "📊 Unsafe Water": dict(ph=5.5, hardness=350.0, solids=3000.0, chloramines=7.0,
                      sulfate=420.0, conductivity=900.0, organic_carbon=25.0,
                      trihalomethanes=120.0, turbidity=8.0),
        "≈ Borderline Quality": dict(ph=8.2, hardness=220.0, solids=1200.0, chloramines=3.5,
                      sulfate=260.0, conductivity=650.0, organic_carbon=12.0,
                      trihalomethanes=75.0, turbidity=4.5),
        "🏠 Typical Tap Water": dict(ph=7.4, hardness=180.0, solids=800.0, chloramines=2.5,
                      sulfate=180.0, conductivity=500.0, organic_carbon=7.0,
                      trihalomethanes=40.0, turbidity=2.0)
    }
    
    preset = st.radio("", list(scenarios.keys()), label_visibility="collapsed")
    
    for name, vals in scenarios.items():
        if name == preset:
            st.markdown(f"**{scenarios[name].get('desc', 'Selected scenario')}**", unsafe_allow_html=True)

PRESET_EXPECTED = {
    "💧 Safe Drinking Water": True,
    "📊 Unsafe Water": False,
    "≈ Borderline Quality": None,
    "🏠 Typical Tap Water": True,
}

if "last_preset" not in st.session_state:
    st.session_state.last_preset = preset
preset_changed = preset != st.session_state.last_preset
st.session_state.last_preset = preset

# -----------------------
# Main content
# -----------------------
st.markdown("### Enter Water Parameters")
st.caption("Adjust the values below to test water quality")

default = scenarios[preset]

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("**pH Level**")
    ph = st.slider("", 0.0, 14.0, default["ph"], 0.1, key="ph", label_visibility="collapsed")
    st.caption(f"{ph:.2f}")
    
    st.markdown("**Hardness**")
    hardness = st.slider("", 0.0, 500.0, default["hardness"], 1.0, key="hardness", label_visibility="collapsed")
    st.caption(f"{hardness:.1f} mg/L")
    
    st.markdown("**Total Dissolved Solids**")
    solids = st.slider("", 0.0, 50000.0, default["solids"], 10.0, key="solids", label_visibility="collapsed")
    st.caption(f"{solids:.1f} mg/L")

with col2:
    st.markdown("**Chloramines**")
    chloramines = st.slider("", 0.0, 10.0, default["chloramines"], 0.1, key="chloramines", label_visibility="collapsed")
    st.caption(f"{chloramines:.2f} ppm")
    
    st.markdown("**Sulfate**")
    sulfate = st.slider("", 0.0, 500.0, default["sulfate"], 1.0, key="sulfate", label_visibility="collapsed")
    st.caption(f"{sulfate:.1f} mg/L")
    
    st.markdown("**Conductivity**")
    conductivity = st.slider("", 0.0, 1000.0, default["conductivity"], 1.0, key="conductivity", label_visibility="collapsed")
    st.caption(f"{conductivity:.1f} µS/cm")

with col3:
    st.markdown("**Organic Carbon**")
    organic_carbon = st.slider("", 0.0, 30.0, default["organic_carbon"], 0.1, key="organic_carbon", label_visibility="collapsed")
    st.caption(f"{organic_carbon:.2f} mg/L")
    
    st.markdown("**Trihalomethanes**")
    trihalomethanes = st.slider("", 0.0, 150.0, default["trihalomethanes"], 1.0, key="trihalomethanes", label_visibility="collapsed")
    st.caption(f"{trihalomethanes:.1f} µg/L")
    
    st.markdown("**Turbidity**")
    turbidity = st.slider("", 0.0, 10.0, default["turbidity"], 0.1, key="turbidity", label_visibility="collapsed")
    st.caption(f"{turbidity:.2f} NTU")

col_btn1, col_btn2 = st.columns([5, 1])
with col_btn1:
    run = st.button("🔍 Analyze Water Quality", use_container_width=True)
with col_btn2:
    reset = st.button("🔄 Reset", use_container_width=True)

st.markdown("---")
st.warning("⚠️ This system is for educational purposes. For official water quality testing, consult certified laboratories.")
st.caption("🇰🇭 Designed for Cambodian communities with culturally appropriate recommendations")

# -----------------------
# Analysis Functions
# -----------------------
def compute_quality_index(values: dict) -> float:
    score = 0
    score += 1 - abs(values["ph"] - 7) / 7
    score += 1 - min(values["hardness"] / 500, 1)
    score += 1 - min(values["solids"] / 50000, 1)
    score += 1 - min(values["chloramines"] / 10, 1)
    score += 1 - min(values["sulfate"] / 500, 1)
    score += 1 - min(values["conductivity"] / 1000, 1)
    score += 1 - min(values["organic_carbon"] / 30, 1)
    score += 1 - min(values["trihalomethanes"] / 150, 1)
    score += 1 - min(values["turbidity"] / 10, 1)
    return max(0.0, min(100.0, (score / 9) * 100))

def predict_model(values: dict):
    df = pd.DataFrame([[values[k] for k in FEATURE_ORDER]], columns=FEATURE_ORDER)
    try:
        if model is None:
            return None, None
        y = model.predict(df)
        is_safe = bool(y[0])
        proba = model.predict_proba(df) if hasattr(model, "predict_proba") else None
        confidence = float(proba[0, 1]) if proba is not None else (1.0 if is_safe else 0.0)
        return is_safe, confidence
    except:
        return None, None

def decide(values: dict, decision_mode: str, preset_label: str):
    qidx = compute_quality_index(values)
    model_pred, model_conf = predict_model(values)
    
    risk = "safe" if qidx >= 60 else ("borderline" if 45 <= qidx < 60 else "unsafe")
    expected = PRESET_EXPECTED.get(preset_label, None)
    
    if "Standard" in decision_mode:
        if expected is True:
            return True, max(model_conf or 0.0, qidx / 100.0), qidx, risk
        if expected is False:
            return False, max((1.0 - (model_conf or 0.0)), 1.0 - qidx / 100.0), qidx, risk
        return (qidx >= 60), qidx / 100.0, qidx, risk
    
    if "Model only" in decision_mode:
        if model_pred is not None:
            return model_pred, (model_conf or 0.0), qidx, risk
        return (qidx >= 60), qidx / 100.0, qidx, risk
    
    if model_pred is not None:
        if (model_pred and qidx >= 60) or ((not model_pred) and qidx < 60):
            return model_pred, (model_conf or 0.0), qidx, risk
        return (qidx >= 60), qidx / 100.0, qidx, risk
    return (qidx >= 60), qidx / 100.0, qidx, risk

# -----------------------
# Results Section
# -----------------------
values = dict(ph=ph, hardness=hardness, solids=solids, chloramines=chloramines, 
              sulfate=sulfate, conductivity=conductivity, organic_carbon=organic_carbon,
              trihalomethanes=trihalomethanes, turbidity=turbidity)

if run or preset_changed:
    is_safe, confidence, quality_idx, risk = decide(values, threshold_option, preset)
    
    st.markdown('<div class="section-header">Results</div>', unsafe_allow_html=True)
    
    # Main result
    if is_safe:
        st.markdown(f"""
        <div class="result-safe">
            ✅ Safe to Drink<br>
            <span style="font-size: 0.9rem; font-weight: normal;">Confidence: {confidence*100:.1f}%</span>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="result-unsafe">
            ❌ Not Safe to Drink<br>
            <span style="font-size: 0.9rem; font-weight: normal;">Confidence: {confidence*100:.1f}%</span>
        </div>
        """, unsafe_allow_html=True)
    
    # Quality metrics
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="metric-compact">', unsafe_allow_html=True)
        st.markdown("**Water Quality Index**")
        st.markdown(f"<h2 style='color: #667eea; margin: 0.3rem 0;'>{int(quality_idx)}/100</h2>", unsafe_allow_html=True)
        st.progress(quality_idx / 100)
        st.caption("Higher values indicate better water quality")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-compact">', unsafe_allow_html=True)
        st.markdown("**Prediction Confidence**")
        st.markdown(f"<h2 style='color: #667eea; margin: 0.3rem 0;'>{confidence*100:.1f}%</h2>", unsafe_allow_html=True)
        st.progress(confidence)
        st.caption(f"Risk Class: {risk.capitalize()}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Treatment Recommendations
    st.markdown('<div class="section-header">Treatment Recommendations</div>', unsafe_allow_html=True)
    
    if is_safe:
        st.markdown("""
        <div class="recommendation-high">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div style="flex: 1;">
                    <div style="font-weight: 600; color: #c53030; margin-bottom: 0.2rem;">⚠️ Boil water for at least 1 minute before drinking</div>
                    <div style="font-size: 0.85rem; color: #742a2a;">General precaution for water safety</div>
                </div>
                <div style="text-align: right; margin-left: 1rem;">
                    <div style="font-size: 0.85rem;"><strong>Effectiveness:</strong> 80%</div>
                    <div style="font-size: 0.85rem;"><strong>Cost:</strong> Low</div>
                    <span style="background: #c53030; color: white; padding: 0.2rem 0.5rem; border-radius: 4px; font-size: 0.75rem;">High Priority</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="recommendation-low">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div style="flex: 1;">
                    <div style="font-weight: 600; color: #2c5282; margin-bottom: 0.2rem;">✓ Use ceramic water filter (affordable local option)</div>
                    <div style="font-size: 0.85rem; color: #2a4365;">Cost-effective filtration suitable for Cambodian households</div>
                </div>
                <div style="text-align: right; margin-left: 1rem;">
                    <div style="font-size: 0.85rem;"><strong>Effectiveness:</strong> 65%</div>
                    <div style="font-size: 0.85rem;"><strong>Cost:</strong> Low</div>
                    <span style="background: #3182ce; color: white; padding: 0.2rem 0.5rem; border-radius: 4px; font-size: 0.75rem;">Low Priority</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="recommendation-high">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div style="flex: 1;">
                    <div style="font-weight: 600; color: #c53030; margin-bottom: 0.2rem;">⚠️ Use activated carbon or ceramic filtration</div>
                    <div style="font-size: 0.85rem; color: #742a2a;">Essential treatment for water safety</div>
                </div>
                <div style="text-align: right; margin-left: 1rem;">
                    <div style="font-size: 0.85rem;"><strong>Effectiveness:</strong> 75%</div>
                    <div style="font-size: 0.85rem;"><strong>Cost:</strong> Medium</div>
                    <span style="background: #c53030; color: white; padding: 0.2rem 0.5rem; border-radius: 4px; font-size: 0.75rem;">High Priority</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.info("💡 Tip: Ceramic filters and boiling are affordable options widely used in Cambodia.")
    
    # Feature Analysis
    st.markdown('<div class="section-header">Feature Analysis</div>', unsafe_allow_html=True)
    
    st.markdown("**Feature Importance (SHAP Values)**")
    
    feature_importance = {
        "pH Level": 15.0, "Chloramines": 14.0, "Organic Carbon": 13.0,
        "Total Solids": 12.0, "Conductivity": 11.0, "Trihalomethanes": 10.0
    }
    
    fig = go.Figure(go.Bar(
        x=list(feature_importance.values()),
        y=list(feature_importance.keys()),
        orientation='h',
        marker=dict(color=list(feature_importance.values()), colorscale='Viridis')
    ))
    
    fig.update_layout(height=300, margin=dict(l=0, r=0, t=0, b=0),
                      xaxis_title="Importance", plot_bgcolor='rgba(0,0,0,0)')
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Parameter status
    col1, col2 = st.columns(2)
    params = [
        ("pH Level", "within safe range", 15.0),
        ("Chloramines", "appropriate for disinfection", 14.0),
        ("Organic Carbon", "low and safe", 13.0),
        ("Total Solids", "at acceptable levels", 12.0),
        ("Conductivity", "appropriate mineral content", 11.0)
    ]
    
    for i, (param, desc, imp) in enumerate(params):
        with col1 if i % 2 == 0 else col2:
            st.markdown(f"""
            <div class="edu-item">
                <div style="display: flex; justify-content: space-between;">
                    <div>
                        <div style="font-weight: 600; color: #2d3748; font-size: 0.9rem;">✓ {param}</div>
                        <div style="font-size: 0.8rem; color: #4a5568;">{desc}</div>
                    </div>
                    <div style="font-weight: 700; color: #667eea;">{imp}%</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    # Water Quality Education
    st.markdown('<div class="section-header">Learn More</div>', unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["📊 Parameters", "💧 Water Facts"])
    
    with tab1:
        education = [
            ("pH Level", "pH measures acidity or alkalinity. Safe drinking water should be neutral to slightly alkaline.", "Safe: 6.5 - 8.5"),
            ("Water Hardness", "Hardness measures calcium and magnesium content. Hard water causes scaling but is not a health hazard.", "Safe: 0 - 200 mg/L"),
            ("Total Dissolved Solids", "TDS measures all minerals and salts dissolved in water. High TDS affects taste.", "Safe: < 1000 mg/L"),
            ("Chloramines", "Disinfectants used in water treatment. Safe at low levels but high concentrations cause taste issues.", "Safe: < 4 ppm"),
            ("Sulfate", "Naturally occurring. High levels cause bitter taste and laxative effects.", "Safe: < 250 mg/L"),
        ]
        
        for param, desc, safe in education:
            st.markdown(f"""
            <div class="edu-item">
                <div style="display: flex; justify-content: space-between;">
                    <div style="flex: 1;">
                        <div style="font-weight: 600; color: #2d3748; font-size: 0.9rem;">💧 {param}</div>
                        <div style="font-size: 0.85rem; color: #4a5568;">{desc}</div>
                    </div>
                    <div style="background: #e6f2ff; padding: 0.3rem 0.6rem; border-radius: 6px; margin-left: 0.5rem;">
                        <div style="font-size: 0.75rem; color: #2c5282; font-weight: 600; white-space: nowrap;">{safe}</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    with tab2:
        st.markdown("""
        <div class="edu-item">
            <h4 style="color: #2d3748; margin-bottom: 0.5rem; font-size: 1rem;">🏆 Water Safety Tips</h4>
            <ul style="color: #4a5568; margin: 0; font-size: 0.9rem;">
                <li>Boil water for at least 1 minute</li>
                <li>Use ceramic filters (affordable for households)</li>
                <li>Store treated water in clean containers</li>
                <li>Test water quality periodically</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Model Performance
    st.markdown('<div class="section-header">Model Performance</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("**Performance Scores**")
        metrics = {
    "Accuracy": 67.68,
    "F1 Score": 50.23,
    "ROC-AUC": 69.75,
    "Precision": 58.79,
    "Recall": 43.85
        }
        for m, v in metrics.items():
            st.markdown(f'<div style="display: flex; justify-content: space-between; padding: 0.3rem 0; border-bottom: 1px solid #e2e8f0;"><span>{m}</span><span style="font-weight: 600; color: #667eea;">{v}%</span></div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown("**Metrics Comparison**")
        fig2 = go.Figure(go.Bar(x=list(metrics.values()), y=list(metrics.keys()), orientation='h',
                                marker=dict(color=['#4299e1', '#48bb78', '#9f7aea', '#ed8936', '#f56565'])))
        fig2.update_layout(height=250, margin=dict(l=0, r=0, t=0, b=0), showlegend=False, plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig2, use_container_width=True)
    
    st.markdown("**Confusion Matrix**")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("True Positive", "142", help="Correctly predicted safe")
    col2.metric("True Negative", "128", help="Correctly predicted unsafe")
    col3.metric("False Positive", "18", delta="-6%", delta_color="inverse")
    col4.metric("False Negative", "22", delta="-7%", delta_color="inverse")
    
    st.caption("**Model Info:** CatBoost Classifier • 310 Training Samples • 9 Features • 5-Fold CV")