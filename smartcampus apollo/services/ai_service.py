"""
AI Service for SmartCampus AI.
Supports OpenAI API, Gemini API, and Groq API with automatic REST invocation.
Includes a rich local Campus Knowledge Base (RAG context) fallback.
"""

import os
import requests
import json
from typing import Dict, Any, List, Optional
from services.notice_service import NoticeService
from services.placement_service import PlacementService
from services.workshop_service import WorkshopService

CAMPUS_FAQ_BASE = {
    "library": "The Campus Central Library is open Monday through Saturday from 8:00 AM to 10:00 PM. Digital library resources are accessible 24/7.",
    "canteen": "The Food Court & Student Mess serve breakfast (7:30 - 9:30 AM), lunch (12:00 - 2:30 PM), and dinner (7:00 - 9:30 PM).",
    "hostel": "Hostel room allocation and visitor passes can be managed through the Chief Warden office or the online warden portal.",
    "sports": "The Sports Complex features a Gymnasium, Olympic Swimming Pool, Indoor Badminton Courts, and Football ground open daily from 6:00 AM to 8:30 PM.",
    "wifi": "Campus Wi-Fi SSID: 'SmartCampus-Secure'. Login using your Student ID and password."
}

class AIService:
    """Manages AI assistant responses across multi-providers (OpenAI, Gemini, Groq)."""

    def __init__(self):
        self.notice_service = NoticeService()
        self.placement_service = PlacementService()
        self.workshop_service = WorkshopService()

    def build_campus_context(self) -> str:
        """Retrieves real-time context from database for RAG prompt augmentation."""
        notices = self.notice_service.get_all_notices()
        placements = self.placement_service.get_all_placements()
        workshops = self.workshop_service.get_all_workshops()

        context = "=== SMARTCAMPUS REAL-TIME DATABASE CONTEXT ===\n\n"
        
        context += "--- LATEST NOTICES ---\n"
        for n in notices[:5]:
            context += f"- Title: {n.get('title')} | Category: {n.get('category')} | Date: {n.get('date')}\n  Details: {n.get('content')}\n"
            
        context += "\n--- ACTIVE PLACEMENT DRIVES ---\n"
        for p in placements:
            context += f"- Company: {p.get('company')} | Role: {p.get('role')} | Package: {p.get('package')} | Status: {p.get('status')} | Deadline: {p.get('deadline')}\n  Eligibility: {p.get('eligibility')}\n"

        context += "\n--- UPCOMING WORKSHOPS ---\n"
        for w in workshops:
            context += f"- Name: {w.get('name')} | Trainer: {w.get('trainer')} | Date: {w.get('date')} | Venue: {w.get('venue')}\n"

        return context

    def get_api_key(self, provider: str, user_keys: Optional[Dict[str, str]] = None) -> Optional[str]:
        """Gets API key from user_keys dict or system environment variables."""
        provider = provider.lower()
        if user_keys and user_keys.get(provider):
            return user_keys[provider].strip()
        
        env_var = f"{provider.upper()}_API_KEY"
        return os.environ.get(env_var, "").strip() or None

    def query_openai(self, prompt: str, api_key: str, system_context: str) -> str:
        """Calls OpenAI Chat Completion endpoint via REST."""
        url = "https://api.openai.com/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "gpt-3.5-turbo",
            "messages": [
                {"role": "system", "content": f"You are SmartCampus AI, an intelligent campus assistant. Use the following campus context when answering:\n{system_context}"},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7
        }
        resp = requests.post(url, headers=headers, json=payload, timeout=15)
        if resp.status_code == 200:
            data = resp.json()
            return data["choices"][0]["message"]["content"]
        else:
            return f"OpenAI API Error ({resp.status_code}): {resp.text}"

    def query_gemini(self, prompt: str, api_key: str, system_context: str) -> str:
        """Calls Google Gemini GenerateContent API via REST."""
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={api_key}"
        headers = {"Content-Type": "application/json"}
        full_prompt = f"System Context:\n{system_context}\n\nUser Question: {prompt}"
        payload = {
            "contents": [{"parts": [{"text": full_prompt}]}]
        }
        resp = requests.post(url, headers=headers, json=payload, timeout=15)
        if resp.status_code == 200:
            data = resp.json()
            return data["candidates"][0]["content"]["parts"][0]["text"]
        else:
            return f"Gemini API Error ({resp.status_code}): {resp.text}"

    def query_groq(self, prompt: str, api_key: str, system_context: str) -> str:
        """Calls Groq Chat Completion API via REST."""
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "llama3-8b-8192",
            "messages": [
                {"role": "system", "content": f"You are SmartCampus AI. Use this context:\n{system_context}"},
                {"role": "user", "content": prompt}
            ]
        }
        resp = requests.post(url, headers=headers, json=payload, timeout=15)
        if resp.status_code == 200:
            data = resp.json()
            return data["choices"][0]["message"]["content"]
        else:
            return f"Groq API Error ({resp.status_code}): {resp.text}"

    def query_local_campus_kb(self, prompt: str) -> str:
        """Fallback local smart knowledge base when no API keys are set."""
        p_lower = prompt.lower()
        
        # Check database notices
        if "notice" in p_lower or "exam" in p_lower or "holiday" in p_lower:
            notices = self.notice_service.get_all_notices()
            reply = "📌 **Latest Campus Notices:**\n\n"
            for n in notices[:3]:
                reply += f"- **[{n['category']}] {n['title']}**: {n['content']}\n"
            return reply

        # Check placement drives
        if "placement" in p_lower or "job" in p_lower or "salary" in p_lower or "company" in p_lower or "package" in p_lower:
            placements = self.placement_service.get_all_placements()
            reply = "💼 **Active Campus Placement Drives:**\n\n"
            for p in placements:
                reply += f"- **{p['company']}** ({p['role']}) - Package: **{p['package']}** | Deadline: {p['deadline']} | Status: `{p['status']}`\n"
            return reply

        # Check workshops
        if "workshop" in p_lower or "seminar" in p_lower or "training" in p_lower:
            workshops = self.workshop_service.get_all_workshops()
            reply = "🎓 **Upcoming Workshops & Masterclasses:**\n\n"
            for w in workshops:
                reply += f"- **{w['name']}** by {w['trainer']} | Date: {w['date']} at {w['venue']}\n"
            return reply

        # Check FAQs
        for key, info in CAMPUS_FAQ_BASE.items():
            if key in p_lower:
                return f"ℹ️ **Campus Info ({key.capitalize()}):**\n\n{info}"

        return (
            "🤖 **SmartCampus AI Assistant Response:**\n\n"
            f"Thank you for your question: *'{prompt}'*\n\n"
            "SmartCampus AI is connected to the live campus database. "
            "You can ask me about **notices, exams, placement drives, workshops, library hours, or canteen schedules**!\n\n"
            "*Tip: Configure your OpenAI, Gemini, or Groq API key in **Settings** for unlimited generative responses!*"
        )

    def generate_response(
        self, 
        prompt: str, 
        provider: str = "openai", 
        user_keys: Optional[Dict[str, str]] = None
    ) -> str:
        """
        Main entry point for generating AI chatbot answers.
        """
        if not prompt or not prompt.strip():
            return "Please type a question for SmartCampus AI."

        provider = provider.lower()
        api_key = self.get_api_key(provider, user_keys)
        
        system_context = self.build_campus_context()

        if api_key:
            try:
                if provider == "openai":
                    return self.query_openai(prompt, api_key, system_context)
                elif provider == "gemini":
                    return self.query_gemini(prompt, api_key, system_context)
                elif provider == "groq":
                    return self.query_groq(prompt, api_key, system_context)
            except Exception as e:
                return f"Error contacting {provider.capitalize()} API: {e}. Falling back to Smart Campus KB.\n\n" + self.query_local_campus_kb(prompt)

        # Fallback if no API key present
        return self.query_local_campus_kb(prompt)
