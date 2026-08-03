"""
Security module for SmartCampus AI.
Handles password hashing with bcrypt and session token security.
"""

import bcrypt
import hashlib
import secrets

class SecurityManager:
    """Provides password hashing and verification services."""

    @staticmethod
    def hash_password(password: str) -> str:
        """
        Hashes a plain text password using bcrypt.
        
        Args:
            password: Plain text password string.
            
        Returns:
            Hashed password string.
        """
        if not password:
            raise ValueError("Password cannot be empty")
        
        # Convert password to bytes and generate salt
        password_bytes = password.encode('utf-8')
        salt = bcrypt.gensalt(rounds=12)
        hashed = bcrypt.hashpw(password_bytes, salt)
        return hashed.decode('utf-8')

    @staticmethod
    def verify_password(password: str, hashed_password: str) -> bool:
        """
        Verifies a plain text password against a bcrypt hashed password.
        
        Args:
            password: Plain text password string.
            hashed_password: Hashed password stored in database.
            
        Returns:
            True if password matches hash, False otherwise.
        """
        if not password or not hashed_password:
            return False
        
        try:
            password_bytes = password.encode('utf-8')
            hashed_bytes = hashed_password.encode('utf-8')
            return bcrypt.checkpw(password_bytes, hashed_bytes)
        except Exception:
            # Fallback check if plain SHA-256 legacy hash was used
            legacy_hash = hashlib.sha256(password.encode('utf-8')).hexdigest()
            return legacy_hash == hashed_password

    @staticmethod
    def generate_token(length: int = 32) -> str:
        """Generates a cryptographically secure random token string."""
        return secrets.token_hex(length)
