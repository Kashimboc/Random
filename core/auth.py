"""
core/auth.py
Authentication layer for MatConCal.
Password hashing with bcrypt, JWT session tokens (8h), role-based access.
Roles: admin | engineer | viewer
"""

import bcrypt
import jwt
import datetime
from db.database import Database

SECRET_KEY = "matconcal-zamefa-secret-2024"
TOKEN_EXPIRY_HOURS = 8


class Auth:
    def __init__(self):
        self.db = Database()

    # ------------------------------------------------------------------
    # PASSWORD UTILITIES
    # ------------------------------------------------------------------

    @staticmethod
    def hash_password(plain: str) -> str:
        return bcrypt.hashpw(plain.encode(), bcrypt.gensalt()).decode()

    @staticmethod
    def verify_password(plain: str, hashed: str) -> bool:
        return bcrypt.checkpw(plain.encode(), hashed.encode())

    # ------------------------------------------------------------------
    # TOKEN UTILITIES
    # ------------------------------------------------------------------

    @staticmethod
    def generate_token(user_id: int, username: str, role: str) -> str:
        payload = {
            "user_id":  user_id,
            "username": username,
            "role":     role,
            "exp":      datetime.datetime.utcnow() + datetime.timedelta(hours=TOKEN_EXPIRY_HOURS),
        }
        return jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    @staticmethod
    def decode_token(token: str) -> dict | None:
        try:
            return jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
            return None

    # ------------------------------------------------------------------
    # AUTH ACTIONS
    # ------------------------------------------------------------------

    def login(self, username: str, password: str) -> dict:
        """
        Attempt login. Returns:
            success=True  → {success, token, user_id, username, role}
            success=False → {success, message}
        """
        user = self.db.get_user(username)
        if not user:
            return {"success": False, "message": "User not found."}
        if not self.verify_password(password, user["password"]):
            return {"success": False, "message": "Incorrect password."}

        token = self.generate_token(user["id"], user["username"], user["role"])
        return {
            "success":  True,
            "token":    token,
            "user_id":  user["id"],
            "username": user["username"],
            "role":     user["role"],
        }

    def register(self, username: str, password: str, role: str = "engineer") -> dict:
        """
        Register a new user. Returns {success, message}.
        """
        if self.db.get_user(username):
            return {"success": False, "message": f"Username '{username}' already exists."}
        hashed = self.hash_password(password)
        self.db.create_user(username, hashed, role)
        return {"success": True, "message": f"User '{username}' created with role '{role}'."}

    def setup_default_admin(self) -> None:
        """Create the default admin account if it doesn't already exist."""
        if not self.db.get_user("admin"):
            hashed = self.hash_password("admin123")
            self.db.create_user("admin", hashed, "admin")
            print("Default admin created: username=admin  password=admin123")
        else:
            print("Default admin already exists.")


# ---------------------------------------------------------------------------
# Smoke test
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    from db.schema import initialize_database
    initialize_database()

    auth = Auth()
    print("=== Auth smoke test ===")

    auth.setup_default_admin()

    result = auth.login("admin", "admin123")
    assert result["success"], f"Login failed: {result}"
    print(f"Login OK — role: {result['role']}")

    payload = auth.decode_token(result["token"])
    assert payload and payload["username"] == "admin"
    print(f"Token decode OK — expires in {TOKEN_EXPIRY_HOURS}h")

    reg = auth.register("testeng", "pass123", "engineer")
    print(f"Register: {reg['message']}")

    bad = auth.login("admin", "wrongpass")
    assert not bad["success"]
    print("Bad password correctly rejected.")

    print("core/auth.py OK")