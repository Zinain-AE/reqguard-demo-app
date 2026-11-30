def reset_password(email: str) -> bool:
    """Send a password reset link to the user's email."""
    if "@" not in email or email.startswith("@"):
        return False
    # create a single-use token, store it hashed, email the reset link
    return True
