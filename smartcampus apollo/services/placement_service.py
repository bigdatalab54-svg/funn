"""
Placement Service for SmartCampus AI.
Provides CRUD, filter, and eligibility tracking for campus placement drives.
"""

from typing import List, Dict, Any, Optional, Tuple
from services.database import JSONDatabase

DEFAULT_PLACEMENTS = [
    {
        "id": "placement-001",
        "company": "Google DeepMind",
        "role": "AI Research Engineer",
        "package": "$180,000 / yr",
        "eligibility": "B.Tech / M.Tech Computer Science & AI (GPA >= 3.5 / 8.5 CGPA)",
        "deadline": "2026-06-15",
        "description": "Join DeepMind's Advanced Agentic Coding team working on frontier AI models and autonomous systems.",
        "apply_link": "https://careers.google.com",
        "status": "Upcoming",
        "location": "Mountain View, CA / Remote"
    },
    {
        "id": "placement-002",
        "company": "Microsoft Azure",
        "role": "Cloud Solutions Software Engineer",
        "package": "$155,000 / yr",
        "eligibility": "Computer Science, Electrical Eng, Data Science (3rd & 4th Year)",
        "deadline": "2026-05-30",
        "description": "Building scalable cloud computing architecture and microservices for Global Fortune 500 customers.",
        "apply_link": "https://careers.microsoft.com",
        "status": "Upcoming",
        "location": "Redmond, WA"
    },
    {
        "id": "placement-003",
        "company": "NVIDIA",
        "role": "CUDA & GPU Optimization Developer",
        "package": "$165,000 / yr",
        "eligibility": "B.Tech/M.Tech CS, ECE with strong C++ and Parallel Programming skills",
        "deadline": "2026-05-01",
        "description": "Accelerating LLM inference algorithms and next-generation Blackwell architecture software pipelines.",
        "apply_link": "https://nvidia.wd5.myworkdayjobs.com",
        "status": "Closed",
        "location": "Santa Clara, CA"
    }
]

class PlacementService:
    """Manages placement drives and recruitment listings."""

    def __init__(self):
        self.db = JSONDatabase("placements.json", default_data=DEFAULT_PLACEMENTS)

    def add_placement(
        self,
        company: str,
        role: str,
        package: str,
        eligibility: str,
        deadline: str,
        description: str,
        apply_link: str,
        status: str = "Upcoming",
        location: str = "On-Campus"
    ) -> Tuple[bool, str]:
        """Adds a new placement drive listing."""
        if not company or not role:
            return False, "Company name and job role are required."
        if not apply_link or not apply_link.startswith("http"):
            apply_link = "https://" + apply_link if apply_link else "https://campus.edu/placements"

        new_drive = {
            "company": company.strip(),
            "role": role.strip(),
            "package": package.strip(),
            "eligibility": eligibility.strip(),
            "deadline": deadline,
            "description": description.strip(),
            "apply_link": apply_link.strip(),
            "status": status,
            "location": location.strip()
        }

        self.db.insert(new_drive)
        return True, f"Placement drive for '{company}' added successfully!"

    def get_all_placements(
        self, 
        status: Optional[str] = None, 
        search_query: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Retrieves and filters placement drives."""
        placements = self.db.load()

        if status and status != "All":
            placements = [p for p in placements if p.get("status", "").lower() == status.lower()]

        if search_query and search_query.strip():
            q = search_query.strip().lower()
            placements = [
                p for p in placements
                if q in p.get("company", "").lower() or q in p.get("role", "").lower() or q in p.get("description", "").lower()
            ]

        return sorted(placements, key=lambda x: str(x.get("deadline", "")), reverse=False)

    def update_placement(self, placement_id: str, updates: Dict[str, Any]) -> Tuple[bool, str]:
        """Updates placement record."""
        updated = self.db.update(placement_id, updates)
        if updated:
            return True, "Placement drive updated successfully."
        return False, "Placement record not found."

    def delete_placement(self, placement_id: str) -> Tuple[bool, str]:
        """Deletes placement listing."""
        if self.db.delete(placement_id):
            return True, "Placement drive deleted successfully."
        return False, "Failed to delete placement drive."
