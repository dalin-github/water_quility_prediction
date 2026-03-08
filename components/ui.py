import streamlit as st

def inject_theme():
    with open("styles/theme.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def page_header():
    st.markdown("""
    <div class="card" style="display:flex;align-items:center;gap:12px;">
      <div style="font-size:28px">💧</div>
      <div>
        <h2 style="margin:0;">Water Quality Prediction</h2>
        <p style="margin:2px 0 0 0;opacity:.75">កំណត់ប៉ារ៉ាម៉ែត្រ • ព្យាករណ៍ • ពន្យល់ • ផ្តល់អនុសាសន៍</p>
      </div>
    </div>
    """, unsafe_allow_html=True)

def banner_result(is_safe: bool, confidence: float):
    cls = "banner-safe" if is_safe else "banner-unsafe"
    icon = "✅" if is_safe else "⚠️"
    title_en = "Safe water" if is_safe else "Unsafe water"
    title_km = "ទឹកមានសុវត្ថិភាព" if is_safe else "ទឹកគ្មានសុវត្ថិភាព"
    st.markdown(f"""
    <div class="card {cls}">
      <h4 style="margin:0">{icon} {title_en} • {title_km}</h4>
      <p style="margin:6px 0 0 0">Confidence: {confidence:.2f}</p>
    </div>
    """, unsafe_allow_html=True)

def section(title_en: str, title_km: str = ""):
    subtitle = f" • {title_km}" if title_km else ""
    st.markdown(f"<h3 style='margin-top:8px'>{title_en}{subtitle}</h3>", unsafe_allow_html=True)

def predict_button():
    return st.button("🔍 Predict", type="primary")
