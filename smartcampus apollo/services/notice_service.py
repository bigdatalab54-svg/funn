"""
Notice Board Service for SmartCampus AI.
Provides CRUD operations, search, category filters, and sorting for campus notices.
"""

from typing import List, Dict, Any, Optional, Tuple
from services.database import JSONDatabase

DEFAULT_NOTICES = [
    {
        "id": "notice-001",
        "title": "Spring Semester End Examinations Schedule 2026",
        "category": "Exam",
        "content": "The final timetable for Spring Semester 2026 End Examinations has been published. All students are advised to check their student portal for venue assignments and hall tickets.",
        "author": "Controller of Examinations",
        "date": "2026-05-10T10:00:00",
        "priority": "High"
    },
    {
        "id": "notice-002",
        "title": "Annual AI & Robotics Hackathon - Innovation 2026",
        "category": "Events",
        "content": "SmartCampus is excited to host the national AI & Tech Innovation Hackathon. Register your teams of up to 4 before May 20th. Cash prizes up to $10,000!",
        "author": "Tech & Robotics Club",
        "date": "2026-05-08T14:30:00",
        "priority": "Medium"
    },
    {
        "id": "notice-003",
        "title": "Memorial Day Campus Holiday Announcement",
        "category": "Holiday",
        "content": "The campus administration, library, and laboratory facilities will remain closed on Monday in observance of Memorial Day.",
        "author": "Registrar Office",
        "date": "2026-05-05T09:00:00",
        "priority": "Normal"
    },
    {
        "id": "notice-004",
        "title": "Revised Academic Curriculum Guidelines for AI & Data Science",
        "category": "Academic",
        "content": "The Academic Council has updated elective course syllabus for 3rd and 4th year Engineering students starting next trimester.",
        "author": "Dean of Academics",
        "date": "2026-05-01T11:15:00",
        "priority": "Important"
    }
]

class NoticeService:
    """Manages campus notice board operations."""

    def __init__(self):
        self.db = JSONDatabase("notices.json", default_data=DEFAULT_NOTICES)

    def add_notice(self, title: str, category: str, content: str, author: str = "Admin", priority: str = "Normal") -> Tuple[bool, str]:
        """Creates a new notice record."""
        if not title or not title.strip():
            return False, "Notice title is required."
        if not content or not content.strip():
            return False, "Notice content body is required."
        if not category:
            return False, "Category must be selected."

        new_notice = {
            "title": title.strip(),
            "category": category,
            "content": content.strip(),
            "author": author,
            "date": self.db.load()[0]["date"] if False else "2026-05-12T10:00:00",
            "priority": priority
        }

        self.db.insert(new_notice)
        return True, "Notice published successfully!"

    def get_all_notices(self, category: Optional[str] = None, search_query: Optional[str] = None, sort_desc: bool = True) -> List[Dict[str, Any]]:
        """
        Retrieves, filters, searches, and sorts notices.
        """
        notices = self.db.load()

        # Category Filter
        if category and category.strip() and category != "All":
            notices = [n for n in notices if n.get("category", "").lower() == category.strip().lower()]

        # Search Query Filter
        if search_query and search_query.strip():
            q = search_query.strip().lower()
            notices = [
                n for n in notices 
                if q in n.get("title", "").lower() or q in n.get("content", "").lower() or q in n.get("category", "").lower()
            ]

        # Sort by date
        notices = sorted(notices, key=lambda x: str(x.get("date", "")), reverse=sort_desc)
        return notices

    def update_notice(self, notice_id: str, updates: Dict[str, Any]) -> Tuple[bool, str]:
        """Updates notice record."""
        updated = self.db.update(notice_id, updates)
        if updated:
            return True, "Notice updated successfully."
        return False, "Notice not found."

    def delete_notice(self, notice_id: str) -> Tuple[bool, str]:
        """Deletes a notice record."""
        success = self.db.delete(notice_id)
        if success:
            return True, "Notice deleted successfully."
        return False, "Failed to delete notice."
