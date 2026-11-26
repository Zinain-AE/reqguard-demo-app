import secrets

def send_verification_email(email: str) -> str:
    """Send a verification code to the user's email after login."""
    return secrets.token_hex(3)

def verify_email(code: str, expected: str) -> bool:
    return code == expected
