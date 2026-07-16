from datetime import datetime, timedelta, timezone
import uuid


def generate_token(purpose: str, user_id: int, expires_minutes: int) -> dict:
    """Generates a secure, time-limited token for email verification or password reset."""
    # Generate a unique UUID4 string
    token_str = str(uuid.uuid4())

    # Calculate the future expiry timestamp in UTC
    expiry_time = datetime.now(timezone.utc) + timedelta(
        minutes=expires_minutes
    )

    # Format the expiry time to ISO 8601 string format
    expiry_iso = expiry_time.isoformat()

    return {"token": token_str, "expires": expiry_iso, "purpose": purpose}


def is_token_expired(expiry_iso: str) -> bool:
    """Checks if the current time has past the given ISO expiry timestamp."""
    # Parse the ISO timestamp back into a timezone-aware datetime object
    expiry_time = datetime.fromisoformat(expiry_iso)

    # Compare with the current time in UTC
    return datetime.now(timezone.utc) > expiry_time
