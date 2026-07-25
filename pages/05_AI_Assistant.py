from utils.auth import check_login
check_login()

import streamlit as st
from ai.gemini import generate_ai_response
from components.sidebar import show_sidebar
st.set_page_config(
    page_title="Campus AI Assistant",
    page_icon="🤖",
    layout="wide"
)
# =====================================================
# PROFESSIONAL COPILOT HERO
# =====================================================

# =====================================================
# PROFESSIONAL COPILOT HERO
# =====================================================

# =====================================================
# PROFESSIONAL COPILOT HERO
# =====================================================

st.markdown(
    """
    <div style="
        background:linear-gradient(135deg,#0F172A,#7C3AED,#2563EB);
        padding:30px;
        border-radius:24px;
        color:white;
        margin-bottom:25px;
        box-shadow:0 12px 30px rgba(0,0,0,0.25);
    ">
        <h1 style="margin-bottom:8px;font-size:42px;">🤖 CampusSense AI Copilot</h1>
        <p style="font-size:17px;opacity:.95;line-height:1.6;">
            Enterprise sustainability intelligence assistant for smart campuses.
        </p>
        <div style="display:flex;gap:18px;flex-wrap:wrap;font-size:14px;font-weight:600;margin-top:16px;">
            <span>🟢 Gemini Online</span>
            <span>📊 ESG Knowledge Base</span>
            <span>⚡ Real-Time AI</span>
            <span>🌍 Climate Ready</span>
        </div>

    </div>
    """,
    unsafe_allow_html=True
)
# =====================================================
# QUICK ACTIONS
# =====================================================

st.subheader("⚡ Quick Sustainability Actions")

a1, a2, a3, a4 = st.columns(4)

with a1:
    if st.button("♻ Waste Strategy", use_container_width=True):
        st.session_state.quick_prompt = "Suggest a waste overflow reduction strategy for a hostel campus."

with a2:
    if st.button("⚡ Energy Audit", use_container_width=True):
        st.session_state.quick_prompt = "Create an energy efficiency audit plan for classrooms and laboratories."

with a3:
    if st.button("💧 Water Safety", use_container_width=True):
        st.session_state.quick_prompt = "Explain how to improve campus water quality monitoring and leakage prevention."

with a4:
    if st.button("🌍 ESG Report", use_container_width=True):
        st.session_state.quick_prompt = "Generate a concise ESG sustainability summary for a smart campus."

st.divider()

# =====================================================
# COPILOT CHAT CONSOLE
# =====================================================

default_prompt = st.session_state.get("quick_prompt", "")

st.markdown(
    """
    <div style="
        background:#111827;
        border:1px solid #1F2937;
        padding:18px;
        border-radius:18px;
        margin-bottom:12px;
    ">
        <h3 style="color:white;margin-bottom:6px;">💬 Sustainability Command Console</h3>
        <p style="color:#9CA3AF;margin:0;">
            Ask the copilot about waste management, electricity optimization, water safety, ESG reporting, SDG alignment, carbon reduction or climate action.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

question = st.text_area(
    "Ask your question",
    value=default_prompt,
    height=190,
    placeholder="Example: How can we reduce waste overflow in the hostel and improve SDG 11 performance?"
)

# Clear quick prompt after loading
if "quick_prompt" in st.session_state:
    del st.session_state.quick_prompt

if st.button(
    "🧠 Generate AI Sustainability Response",
    use_container_width=True,
    type="primary"
):

    if question.strip() == "":
        st.warning("Please enter a question.")
        st.stop()

prompt = f"""
You are CampusSense AI Copilot, an enterprise Environmental Sustainability and ESG Intelligence Assistant.

Context:
- Smart campus operations
- Waste overflow prediction
- Electricity and carbon monitoring
- Water quality and leakage management
- SDG 6, SDG 7, SDG 11 and SDG 13 alignment
- Practical implementation for Indian colleges and universities

User Question:
{question}

Generate a professional response in this structure:

## 🎯 Executive Answer

## 📊 Root Cause Analysis

## 🛠 Practical Campus Actions
- Immediate actions
- 30-day actions
- Long-term actions

## 🌍 ESG & SDG Impact

## 📈 Expected Measurable Outcomes
Include realistic KPIs, percentages or operational metrics when appropriate.

Keep the answer concise, practical and presentation-ready.
"""

with st.spinner("Thinking..."):
    response = generate_ai_response(prompt)

    st.markdown(
    """
    <div style="
        background:linear-gradient(135deg,#052E16,#14532D);
        border:1px solid #22C55E;
        padding:18px;
        border-radius:18px;
        margin-top:16px;
        margin-bottom:18px;
    ">
        <h3 style="color:#86EFAC;margin:0 0 6px 0;">✅ AI Response Generated</h3>
        <p style="color:white;margin:0;">
            The copilot has generated an ESG-focused sustainability recommendation using the Gemini intelligence layer.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

    st.markdown(response)

    st.divider()



# =====================================================
# SUGGESTED PROMPTS
# =====================================================

st.subheader("🚀 Suggested Executive Prompts")

p1, p2 = st.columns(2)

with p1:

    st.markdown(
        """
        **🏫 Smart Campus Operations**

        - Reduce electricity waste in classrooms
        - Optimize hostel waste collection
        - Improve water safety compliance
        - Create a campus carbon reduction plan
        """
    )

with p2:

    st.markdown(
        """
        **📋 ESG & Reporting**

        - Generate an SDG 6 impact summary
        - Create an SDG 7 energy report
        - Prepare an ESG dashboard explanation
        - Write a climate action implementation roadmap
        """
    )

st.info(
    "The copilot is optimized for sustainability consulting, ESG reporting, SDG alignment, climate action planning and practical smart-campus implementation scenarios."
)

# ===============================
# LOGOUT BUTTON
# ===============================

st.sidebar.markdown("---")

if st.sidebar.button("🚪 Logout", use_container_width=True):

    st.session_state.clear()

    st.switch_page("pages/10_Login.py")