"""
Footer Component for SmartCampus AI.
"""

import streamlit as st
from datetime import datetime

def render_footer():
    """Renders application footer."""
    year = datetime.now().year
    st.markdown(
        f"""
        <div style="margin-top: 50px; padding: 20px 0 10px 0; border-top: 1px solid var(--border-color); text-align: center; font-size: 0.85rem; color: var(--text-muted);">
            <div>
                <strong>SmartCampus AI Platform</strong> &copy; {year} | Built for Excellence in Higher Education & AI Integration
            </div>
            <div style="margin-top: 6px;">
                <span>🔒 Encrypted JSON Storage</span> &bull; 
                <span>🤖 Multi-Provider AI (OpenAI / Gemini / Groq)</span> &bull; 
                <span>☁️ Render Ready</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
