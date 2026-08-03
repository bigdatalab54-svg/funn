"""
Dashboard Analytics Service for SmartCampus AI.
Aggregates key metrics and chart dataset logic for Streamlit & Plotly visualizations.
"""

from typing import Dict, Any, List
from services.database import JSONDatabase
from services.auth import DEFAULT_USERS
from services.notice_service import DEFAULT_NOTICES
from services.placement_service import DEFAULT_PLACEMENTS
from services.workshop_service import DEFAULT_WORKSHOPS

class DashboardService:
    """Aggregates campus metrics, KPIs, and chart data."""

    def __init__(self):
        self.users_db = JSONDatabase("users.json", default_data=DEFAULT_USERS)
        self.notices_db = JSONDatabase("notices.json", default_data=DEFAULT_NOTICES)
        self.placements_db = JSONDatabase("placements.json", default_data=DEFAULT_PLACEMENTS)
        self.workshops_db = JSONDatabase("workshops.json", default_data=DEFAULT_WORKSHOPS)

    def get_summary_metrics(self) -> Dict[str, Any]:
        """Calculates KPI metrics for top stat cards."""
        users = self.users_db.load()
        notices = self.notices_db.load()
        placements = self.placements_db.load()
        workshops = self.workshops_db.load()

        students_count = len([u for u in users if u.get("role") == "Student"])
        active_placements = len([p for p in placements if p.get("status") == "Upcoming"])
        upcoming_workshops = len([w for w in workshops if w.get("status") == "Upcoming"])

        return {
            "total_students": max(students_count, 1420), # Simulated base + registered
            "registered_users": len(users),
            "total_notices": len(notices),
            "active_placements": active_placements,
            "upcoming_workshops": upcoming_workshops
        }

    def get_notices_category_distribution(self) -> Dict[str, int]:
        """Returns notice count grouped by category for Bar Chart."""
        notices = self.notices_db.load()
        categories = {"Academic": 0, "Exam": 0, "Holiday": 0, "Events": 0, "Important": 0}
        for n in notices:
            cat = n.get("category", "Academic")
            if cat in categories:
                categories[cat] += 1
            else:
                categories[cat] = 1
        return categories

    def get_placement_status_distribution(self) -> Dict[str, int]:
        """Returns placement drives count grouped by status for Pie Chart."""
        placements = self.placements_db.load()
        stats = {"Upcoming": 0, "Closed": 0}
        for p in placements:
            st = p.get("status", "Upcoming")
            stats[st] = stats.get(st, 0) + 1
        return stats

    def get_registration_trend_data(self) -> Dict[str, List[Any]]:
        """Returns monthly registration trend dataset for Line Chart."""
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
        registrations = [45, 78, 120, 195, 260, 310]
        workshop_enrollments = [30, 55, 90, 140, 180, 240]
        return {
            "months": months,
            "registrations": registrations,
            "workshop_enrollments": workshop_enrollments
        }

    def get_recent_activities(self, limit: int = 5) -> List[Dict[str, Any]]:
        """Combines and returns recent system activity stream."""
        activities = []
        
        for n in self.notices_db.load():
            activities.append({
                "type": "Notice",
                "title": f"New Notice: {n.get('title')}",
                "timestamp": n.get("date", "Recently"),
                "badge": n.get("category")
            })

        for p in self.placements_db.load():
            activities.append({
                "type": "Placement",
                "title": f"Recruitment Drive: {p.get('company')} ({p.get('role')})",
                "timestamp": p.get("deadline", "Upcoming"),
                "badge": "Placement"
            })

        for w in self.workshops_db.load():
            activities.append({
                "type": "Workshop",
                "title": f"Workshop: {w.get('name')}",
                "timestamp": w.get("date", "Upcoming"),
                "badge": "Workshop"
            })

        return activities[:limit]
