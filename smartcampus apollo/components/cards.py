"""
UI Card Component Library for SmartCampus AI.
Provides reusable HTML/Streamlit card components for metrics, notices, placements, workshops, and AI.
"""

import streamlit as st
from typing import Dict, Any
from utils.helpers import get_category_badge_html, get_status_badge_html, format_date

def render_stat_card(title: str, value: Any, icon: str, theme_class: str = "primary"):
    """Renders a styled metric card."""
    html = f"""
    <div class="stat-card">
        <div>
            <div class="stat-title">{title}</div>
            <div class="stat-val">{value}</div>
        </div>
        <div class="stat-icon {theme_class}">
            {icon}
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def render_notice_card(notice: Dict[str, Any]):
    """Renders a single notice card."""
    category = notice.get("category", "Academic")
    badge_html = get_category_badge_html(category)
    formatted_dt = format_date(notice.get("date", ""))

    html = f"""
    <div class="custom-card">
        <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 12px;">
            <div style="font-size: 1.15rem; font-weight: 700; color: var(--text-main); flex: 1;">
                {notice.get('title')}
            </div>
            <div>{badge_html}</div>
        </div>
        <p style="color: var(--text-muted); font-size: 0.95rem; line-height: 1.5; margin-bottom: 15px;">
            {notice.get('content')}
        </p>
        <div style="display: flex; justify-content: space-between; font-size: 0.82rem; color: var(--text-muted); border-top: 1px solid var(--border-color); padding-top: 10px;">
            <span>✍️ Posted by <strong>{notice.get('author', 'Admin')}</strong></span>
            <span>📅 {formatted_dt}</span>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def render_placement_card(placement: Dict[str, Any]):
    """Renders a placement opportunity card."""
    badge_html = get_status_badge_html(placement.get("status", "Upcoming"))

    html = f"""
    <div class="custom-card">
        <div style="display: flex; justify-content: space-between; align-items: flex-start;">
            <div>
                <h3 style="margin: 0; font-size: 1.25rem; font-weight: 800; color: var(--text-main);">
                    🏢 {placement.get('company')}
                </h3>
                <div style="font-size: 0.95rem; font-weight: 600; color: #4f46e5; margin-top: 4px;">
                    {placement.get('role')}
                </div>
            </div>
            <div>{badge_html}</div>
        </div>
        <div style="margin: 15px 0; background: rgba(79,70,229,0.05); padding: 10px 14px; border-radius: 10px; border-left: 4px solid #4f46e5;">
            <div style="font-size: 1.1rem; font-weight: 800; color: #10b981;">
                💰 Package: {placement.get('package')}
            </div>
            <div style="font-size: 0.85rem; color: var(--text-muted); margin-top: 4px;">
                🎓 Eligibility: {placement.get('eligibility')}
            </div>
        </div>
        <p style="font-size: 0.9rem; color: var(--text-muted); line-height: 1.4;">
            {placement.get('description')}
        </p>
        <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 15px; pt: 10px; border-top: 1px solid var(--border-color);">
            <span style="font-size: 0.82rem; color: #ef4444; font-weight: 600;">
                ⏰ Deadline: {placement.get('deadline')}
            </span>
            <a href="{placement.get('apply_link', '#')}" target="_blank" style="background: #4f46e5; color: white; text-decoration: none; padding: 6px 16px; border-radius: 8px; font-weight: 600; font-size: 0.85rem;">
                Apply Now 🚀
            </a>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def render_workshop_card(workshop: Dict[str, Any]):
    """Renders a workshop card with seat progress bar."""
    total = workshop.get("total_seats", 100)
    enrolled = workshop.get("enrolled", 0)
    percent = int((enrolled / max(total, 1)) * 100)

    html = f"""
    <div class="custom-card">
        <div style="display: flex; justify-content: space-between; align-items: flex-start;">
            <h3 style="margin: 0; font-size: 1.2rem; font-weight: 700; color: var(--text-main);">
                🎓 {workshop.get('name')}
            </h3>
            <span class="badge badge-upcoming">{workshop.get('status')}</span>
        </div>
        <div style="font-size: 0.9rem; color: var(--text-muted); margin-top: 6px;">
            👨‍🏫 Trainer: <strong>{workshop.get('trainer')}</strong>
        </div>
        <div style="font-size: 0.85rem; color: var(--text-muted); margin-top: 4px;">
            📍 Venue: {workshop.get('venue')} | 📅 Date: {workshop.get('date')} ({workshop.get('time', '')})
        </div>
        <p style="font-size: 0.9rem; color: var(--text-main); margin: 12px 0;">
            {workshop.get('description')}
        </p>
        <div style="margin-top: 12px;">
            <div style="display: flex; justify-content: space-between; font-size: 0.8rem; font-weight: 600; color: var(--text-muted); margin-bottom: 4px;">
                <span>Seats Filled</span>
                <span>{enrolled} / {total} ({percent}%)</span>
            </div>
            <div style="background: var(--border-color); height: 8px; border-radius: 4px; overflow: hidden;">
                <div style="background: #10b981; width: {percent}%; height: 100%;"></div>
            </div>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)
