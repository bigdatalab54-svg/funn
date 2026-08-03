"""
JSON Database Manager for SmartCampus AI.
Provides file-locked, thread-safe CRUD, search, filter, and sorting operations.
Auto-creates database files and seeds initial mock data.
"""

import json
import os
import uuid
from datetime import datetime
from typing import List, Dict, Any, Optional, Callable
from filelock import FileLock

class JSONDatabase:
    """Thread-safe JSON Database manager with file locking."""

    def __init__(self, filename: str, default_data: Optional[List[Dict[str, Any]]] = None):
        """
        Initializes JSON database instance.
        
        Args:
            filename: Name of the json file (e.g. 'users.json').
            default_data: Initial seed data if file is missing.
        """
        self.db_dir = "database"
        os.makedirs(self.db_dir, exist_ok=True)
        
        self.file_path = os.path.join(self.db_dir, filename)
        self.lock_path = os.path.join(self.db_dir, f"{filename}.lock")
        self.lock = FileLock(self.lock_path, timeout=10)
        self.default_data = default_data or []
        
        self.create_database()

    def create_database(self):
        """Creates the JSON database file with default seed if it doesn't exist."""
        with self.lock:
            if not os.path.exists(self.file_path):
                with open(self.file_path, "w", encoding="utf-8") as f:
                    json.dump(self.default_data, f, indent=4)

    def load(self) -> List[Dict[str, Any]]:
        """Loads and returns all records from JSON database."""
        with self.lock:
            try:
                with open(self.file_path, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return self.default_data

    def save(self, data: List[Dict[str, Any]]) -> bool:
        """Saves data array to JSON file atomically."""
        with self.lock:
            try:
                temp_path = f"{self.file_path}.tmp"
                with open(temp_path, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=4)
                os.replace(temp_path, self.file_path)
                return True
            except Exception as e:
                print(f"[DB Error] Failed to save {self.file_path}: {e}")
                return False

    def insert(self, record: Dict[str, Any]) -> Dict[str, Any]:
        """
        Inserts a new record into database. Auto-assigns id, created_at, updated_at.
        """
        data = self.load()
        if "id" not in record or not record["id"]:
            record["id"] = str(uuid.uuid4())
        
        now = datetime.now().isoformat()
        record["created_at"] = record.get("created_at", now)
        record["updated_at"] = now
        
        data.append(record)
        self.save(data)
        return record

    def update(self, doc_id: str, updates: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Updates a record matching doc_id with updates dictionary."""
        data = self.load()
        updated_doc = None
        for i, item in enumerate(data):
            if item.get("id") == doc_id:
                data[i].update(updates)
                data[i]["updated_at"] = datetime.now().isoformat()
                updated_doc = data[i]
                break
        if updated_doc:
            self.save(data)
        return updated_doc

    def delete(self, doc_id: str) -> bool:
        """Deletes a record matching doc_id."""
        data = self.load()
        initial_len = len(data)
        data = [item for item in data if item.get("id") != doc_id]
        if len(data) < initial_len:
            self.save(data)
            return True
        return False

    def find_by_id(self, doc_id: str) -> Optional[Dict[str, Any]]:
        """Finds a single record by id."""
        data = self.load()
        for item in data:
            if item.get("id") == doc_id:
                return item
        return None

    def find(self, query: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Finds first record matching query key-value pairs."""
        data = self.load()
        for item in data:
            match = all(item.get(k) == v for k, v in query.items())
            if match:
                return item
        return None

    def find_all(self, query: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Finds all records matching query dict (or all if query is None)."""
        data = self.load()
        if not query:
            return data
        results = []
        for item in data:
            match = all(item.get(k) == v for k, v in query.items())
            if match:
                results.append(item)
        return results

    def search(self, query_str: str, fields: List[str]) -> List[Dict[str, Any]]:
        """Searches for substring match across specified text fields."""
        data = self.load()
        if not query_str or not query_str.strip():
            return data
        
        q = query_str.strip().lower()
        results = []
        for item in data:
            for field in fields:
                val = str(item.get(field, "")).lower()
                if q in val:
                    results.append(item)
                    break
        return results

    def filter(self, predicate: Callable[[Dict[str, Any]], bool]) -> List[Dict[str, Any]]:
        """Filters records using a custom predicate function."""
        data = self.load()
        return [item for item in data if predicate(item)]

    def sort(self, data: List[Dict[str, Any]], key: str, reverse: bool = False) -> List[Dict[str, Any]]:
        """Sorts a list of records by key."""
        return sorted(data, key=lambda x: str(x.get(key, "")), reverse=reverse)

    def count(self) -> int:
        """Returns total record count."""
        return len(self.load())
