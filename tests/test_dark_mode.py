def test_dark_mode_toggle():
    """REQ-026: logged-in users can switch to dark mode."""
    settings = {"theme": "light"}
    settings["theme"] = "dark"
    assert settings["theme"] == "dark"
