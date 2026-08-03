"""
Dashboard Page for SmartCampus AI.
Interactive analytics center with metric cards, Plotly charts, progress bars, and recent activity log.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from services.dashboard_service import DashboardService
from components.navbar import render_navbar
from components.cards import render_stat_card
from utils.helpers import load_css

def show():
    """Renders the Analytics Dashboard view."""
    load_css()
    render_navbar()

    dashboard_service = DashboardService()
    metrics = dashboard_service.get_summary_metrics()

    st.markdown("## 📊 **Campus Analytics & Intelligence Dashboard**")
    st.caption("Real-time operational metrics, placement distribution, and student enrollment trends.")

    # Metric KPI Cards
    m1, m2, m3, m4, m5 = st.columns(5)
    with m1:
        render_stat_card("Total Students", f"{metrics['total_students']:,}", "👥", "primary")
    with m2:
        render_stat_card("Registered Users", f"{metrics['registered_users']}", "🔑", "success")
    with m3:
        render_stat_card("Active Notices", f"{metrics['total_notices']}", "📢", "warning")
    with m4:
        render_stat_card("Placements", f"{metrics['active_placements']}", "💼", "accent")
    with m5:
        render_stat_card("Workshops", f"{metrics['upcoming_workshops']}", "🎓", "primary")

    st.markdown("<br>", unsafe_allow_html=True)

    # Top Charts Row: Bar Chart + Pie Chart
    col_bar, col_pie = st.columns([6, 5])

    with col_bar:
        st.markdown("#### 📢 Notices Breakdown by Category")
        cat_data = dashboard_service.get_notices_category_distribution()
        df_cat = pd.DataFrame({
            "Category": list(cat_data.keys()),
            "Count": list(cat_data.values())
        })
        
        fig_bar = px.bar(
            df_cat, 
            x="Category", 
            y="Count", 
            color="Category",
            text="Count",
            color_discrete_sequence=["#4f46e5", "#ef4444", "#f59e0b", "#8b5cf6", "#10b981"]
        )
        fig_bar.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            showlegend=False,
            margin=dict(l=20, r=20, t=20, b=20),
            height=320
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    with col_pie:
        st.markdown("#### 💼 Placement Status Distribution")
        placement_data = dashboard_service.get_placement_status_distribution()
        df_pie = pd.DataFrame({
            "Status": list(placement_data.keys()),
            "Drives": list(placement_data.values())
        })

        fig_pie = px.pie(
            df_pie, 
            values="Drives", 
            names="Status", 
            hole=0.45,
            color_discrete_sequence=["#10b981", "#64748b"]
        )
        fig_pie.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=20, r=20, t=20, b=20),
            height=320
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Bottom Row: Line Chart + Progress & Activity Feed
    col_line, col_activity = st.columns([7, 5])

    with col_line:
        st.markdown("#### 📈 Registration & Workshop Growth Trends (2026)")
        trend_data = dashboard_service.get_registration_trend_data()
        df_trend = pd.DataFrame({
            "Month": trend_data["months"],
            "Student Signups": trend_data["registrations"],
            "Workshop Enrollments": trend_data["workshop_enrollments"]
        })

        fig_line = go.Figure()
        fig_line.add_trace(go.Scatter(
            x=df_trend["Month"], y=df_trend["Student Signups"], 
            mode='lines+markers', name='Student Signups',
            line=dict(color='#4f46e5', width=3)
        ))
        fig_line.add_trace(go.Scatter(
            x=df_trend["Month"], y=df_trend["Workshop Enrollments"], 
            mode='lines+markers', name='Workshop Enrollments',
            line=dict(color='#10b981', width=3, dash='dash')
        ))

        fig_line.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=20, r=20, t=20, b=20),
            height=320,
            xaxis_title="Month",
            yaxis_title="Count"
        )
        st.plotly_chart(fig_line, use_container_width=True)

    with col_activity:
        st.markdown("#### ⚡ Recent Activity Log")
        activities = dashboard_service.get_recent_activities()

        for act in activities:
            st.markdown(
                f"""
                <div style="background: var(--bg-card); border: 1px solid var(--border-color); padding: 12px 16px; border-radius: 12px; margin-bottom: 10px; display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <div style="font-weight: 700; font-size: 0.9rem; color: var(--text-main);">{act['title']}</div>
                        <div style="font-size: 0.8rem; color: var(--text-muted); margin-top: 2px;">{act['timestamp']}</div>
                    </div>
                    <span class="badge badge-academic">{act['badge']}</span>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("#### 🎯 Target Progress Metrics")
        st.caption("Annual Placement Goal (85% Target)")
        st.progress(0.94)
        st.caption("AI Workshop Attendance Goal (500 Students)")
        st.progress(0.78)

if __name__ == "__main__":
    show()
