from auth.verify_email import send_verification_email, verify_email

def test_verify_email_accepts_correct_code():
    """REQ-011: user verifies email with the code."""
    code = send_verification_email("user@example.com")
    assert verify_email(code, code)

def test_verify_email_rejects_wrong_code():
    assert not verify_email("000000", "123456")
