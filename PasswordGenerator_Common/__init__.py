MIN_LENGTH, MAX_LENGTH, DEFAULT_LENGTH = 8, 128, 16
SYMBOLS = "!@#$%^&*()-_=+[]{};:,.?"


class ValidationError(ValueError):
    """Parametra të pavlefshëm."""
