"""
Workshop Service for SmartCampus AI.
Provides CRUD operations, seat tracking, and enrollment handling for technical workshops.
"""

from typing import List, Dict, Any, Optional, Tuple
from services.database import JSONDatabase

DEFAULT_WORKSHOPS = [
    {
        "id": "ws-001",
        "name": "Generative AI & LLM Fine-Tuning Workshop",
        "trainer": "Dr. Aris Thorne (Ex-OpenAI Researcher)",
        "venue": "Auditorium Hall B & Virtual Stream",
        "date": "2026-05-25",
        "time": "10:00 AM - 04:00 PM",
        "total_seats": 150,
        "enrolled": 118,
        "description": "Hands-on masterclass on building RAG applications, parameter-efficient fine-tuning (LoRA), and model evaluation.",
        "registration_link": "https://campus.edu/workshops/genai",
        "status": "Upcoming"
    },
    {
        "id": "ws-002",
        "name": "Full Stack System Architecture & Microservices",
        "trainer": "Prof. Marcus Vance",
        "venue": "Lab 4, Science & Tech Building",
        "date": "2026-06-02",
        "time": "02:00 PM - 05:00 PM",
        "total_seats": 80,
        "enrolled": 45,
        "description": "Designing high-concurrency systems, dockerization, CI/CD deployment on Render & Kubernetes.",
        "registration_link": "https://campus.edu/workshops/system-design",
        "status": "Upcoming"
    },
    {
        "id": "ws-003",
        "name": "Cybersecurity & Ethically Hacking Web APIs",
        "trainer": "CyberSec Guild",
        "venue": "Main Seminar Hall",
        "date": "2026-04-18",
        "time": "09:30 AM - 01:00 PM",
        "total_seats": 200,
        "enrolled": 200,
        "description": "Understanding web security vulnerabilities, OWASP Top 10, penetration testing, and secure coding practices.",
        "registration_link": "https://campus.edu/workshops/cybersec",
        "status": "Completed"
    }
]

class WorkshopService:
    """Manages technical workshops and seminars."""

    def __init__(self):
        self.db = JSONDatabase("workshops.json", default_data=DEFAULT_WORKSHOPS)

    def add_workshop(
        self,
        name: str,
        trainer: str,
        venue: str,
        date: str,
        time: str,
        total_seats: int,
        description: str,
        registration_link: str,
        status: str = "Upcoming"
    ) -> Tuple[bool, str]:
        """Creates a new workshop event."""
        if not name or not trainer:
            return False, "Workshop name and trainer details are required."

        new_ws = {
            "name": name.strip(),
            "trainer": trainer.strip(),
            "venue": venue.strip(),
            "date": date,
            "time": time.strip(),
            "total_seats": int(total_seats),
            "enrolled": 0,
            "description": description.strip(),
            "registration_link": registration_link.strip(),
            "status": status
        }

        self.db.insert(new_ws)
        return True, f"Workshop '{name}' scheduled successfully!"

    def get_all_workshops(
        self, 
        status: Optional[str] = None, 
        search_query: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Retrieves and filters workshops."""
        workshops = self.db.load()

        if status and status != "All":
            workshops = [w for w in workshops if w.get("status", "").lower() == status.lower()]

        if search_query and search_query.strip():
            q = search_query.strip().lower()
            workshops = [
                w for w in workshops
                if q in w.get("name", "").lower() or q in w.get("trainer", "").lower() or q in w.get("venue", "").lower()
            ]

        return sorted(workshops, key=lambda x: str(x.get("date", "")), reverse=False)

    def enroll_student(self, workshop_id: str) -> Tuple[bool, str]:
        """Increments seat count for a workshop."""
        ws = self.db.find_by_id(workshop_id)
        if not ws:
            return False, "Workshop not found."

        enrolled = ws.get("enrolled", 0)
        total_seats = ws.get("total_seats", 100)

        if enrolled >= total_seats:
            return False, "Sorry, this workshop is fully booked!"

        updated = self.db.update(workshop_id, {"enrolled": enrolled + 1})
        if updated:
            return True, "Seat registered successfully!"
        return False, "Failed to register seat."

    def update_workshop(self, workshop_id: str, updates: Dict[str, Any]) -> Tuple[bool, str]:
        """Updates workshop record."""
        updated = self.db.update(workshop_id, updates)
        if updated:
            return True, "Workshop updated successfully."
        return False, "Workshop record not found."

    def delete_workshop(self, workshop_id: str) -> Tuple[bool, str]:
        """Deletes workshop listing."""
        if self.db.delete(workshop_id):
            return True, "Workshop deleted successfully."
        return False, "Failed to delete workshop."
