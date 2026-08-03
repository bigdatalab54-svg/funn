"""
Home Page for SmartCampus AI.
Landing Hub featuring Welcome Hero, Campus Highlights, Notices, Workshops, Placements, and AI Assistant.
"""

import streamlit as st
from services.dashboard_service import DashboardService
from services.notice_service import NoticeService
from services.placement_service import PlacementService
from services.workshop_service import WorkshopService
from services.ai_service import AIService
from components.navbar import render_navbar
from components.cards import (
    render_stat_card, 
    render_notice_card, 
    render_placement_card, 
    render_workshop_card
)
from utils.helpers import render_hero_banner, load_css

def show():
    """Renders the Home page view."""
    load_css()
    render_navbar()

    dashboard_service = DashboardService()
    notice_service = NoticeService()
    placement_service = PlacementService()
    workshop_service = WorkshopService()
    ai_service = AIService()

    # Welcome Banner
    render_hero_banner(
        title="🚀 Welcome to SmartCampus AI Platform",
        subtitle="Empowering higher education with real-time analytics, automated notices, placement tracking, and instant AI guidance."
    )

    # Quick Access Buttons Bar
    st.markdown("### ⚡ **Quick Access Shortcuts**")
    q1, q2, q3, q4, q5 = st.columns(5)
    with q1:
        if st.button("📢 Notices", use_container_width=True):
            st.session_state.current_page = "NoticeBoard"
            st.rerun()
    with q2:
        if st.button("💼 Placements", use_container_width=True):
            st.session_state.current_page = "Placements"
            st.rerun()
    with q3:
        if st.button("🎓 Workshops", use_container_width=True):
            st.session_state.current_page = "Workshops"
            st.rerun()
    with q4:
        if st.button("📊 Analytics", use_container_width=True):
            st.session_state.current_page = "Dashboard"
            st.rerun()
    with q5:
        if st.button("⚙️ Settings", use_container_width=True):
            st.session_state.current_page = "Settings"
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # Campus Key Performance Metrics
    metrics = dashboard_service.get_summary_metrics()
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_stat_card("Total Campus Students", f"{metrics['total_students']:,}", "👥", "primary")
    with c2:
        render_stat_card("Registered Users", f"{metrics['registered_users']}", "🔑", "success")
    with c3:
        render_stat_card("Active Notices", f"{metrics['total_notices']}", "📢", "warning")
    with c4:
        render_stat_card("Placement Drives", f"{metrics['active_placements']}", "💼", "accent")

    st.markdown("<br>", unsafe_allow_html=True)

    # Split View: Main Content + AI Assistant Sidebar
    left_col, right_col = st.columns([7, 5])

    with left_col:
        # Latest Notices Ticker
        st.markdown("### 📢 **Latest Campus Announcements**")
        notices = notice_service.get_all_notices()[:2]
        for n in notices:
            render_notice_card(n)

        # Featured Placement Drives
        st.markdown("### 💼 **Featured Recruitment Drives**")
        placements = placement_service.get_all_placements()[:2]
        for p in placements:
            render_placement_card(p)

        # Upcoming Workshops Preview
        st.markdown("### 🎓 **Upcoming Technical Workshops**")
        workshops = workshop_service.get_all_workshops()[:2]
        for w in workshops:
            render_workshop_card(w)

    with right_col:
        # AI Assistant Floating Widget Card
        st.markdown(
            """
            <div style="background: var(--bg-card); border: 1px solid var(--border-color); border-radius: 16px; padding: 24px; box-shadow: var(--card-shadow);">
                <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 15px;">
                    <div style="font-size: 1.8rem;">🤖</div>
                    <div>
                        <div style="font-weight: 800; font-size: 1.25rem; color: var(--text-main);">SmartCampus AI Assistant</div>
                        <div style="font-size: 0.82rem; color: var(--text-muted);">Ask about notices, placements, exam dates, or campus rules</div>
                    </div>
                </div>
            """,
            unsafe_allow_html=True
        )

        user_input = st.text_input("Ask AI a question...", placeholder="e.g. When is the placement deadline for Google?", key="home_ai_input")
        if st.button("Ask Assistant 💬", key="home_ai_submit_btn", use_container_width=True, type="primary"):
            if user_input:
                user_keys = st.session_state.get("api_keys", {})
                with st.spinner("AI thinking..."):
                    ai_reply = ai_service.generate_response(user_input, user_keys=user_keys)
                    st.markdown(f"<div style='background: rgba(79,70,229,0.06); padding: 15px; border-radius: 12px; border: 1px solid rgba(79,70,229,0.2); margin-top: 15px; font-size: 0.95rem;'>{ai_reply}</div>", unsafe_allow_html=True)
            else:
                st.warning("Please type a question first.")

        st.markdown("<br>", unsafe_allow_html=True)

        # Campus Highlights Carousel/Info
        st.markdown(
            """
            <div style="background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%); color: white; border-radius: 16px; padding: 20px; box-shadow: var(--card-shadow);">
                <h4 style="margin: 0 0 10px 0; color: #38bdf8;">🏛️ Campus Highlights 2026</h4>
                <ul style="margin: 0; padding-left: 20px; font-size: 0.9rem; line-height: 1.6; color: #cbd5e1;">
                    <li>Ranked Top 5 Technical Universities for AI & Data Engineering</li>
                    <li>94.8% Placement Record in Spring 2026</li>
                    <li>State-of-the-art Supercomputing & GPU Lab Launch</li>
                    <li>Global Industry Partnerships with Google, Microsoft & NVIDIA</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("</div>", unsafe_allow_html=True)

if __name__ == "__main__":
    show()
