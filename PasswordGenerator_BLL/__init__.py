import math
import secrets
import string

from PasswordGenerator_Common import MAX_LENGTH, MIN_LENGTH, SYMBOLS, ValidationError

GROUPS = {
    "uppercase": string.ascii_uppercase,
    "lowercase": string.ascii_lowercase,
    "numbers": string.digits,
    "symbols": SYMBOLS,
}


def generate(length, types):
    """Kthen (fjalëkalimi, forca) me së paku një karakter nga çdo lloj."""
    if type(length) is not int or not MIN_LENGTH <= length <= MAX_LENGTH:
        raise ValidationError(f"Gjatësia duhet të jetë {MIN_LENGTH}–{MAX_LENGTH}.")
    if not isinstance(types, list) or not types or any(t not in list(GROUPS) for t in types):
        raise ValidationError("Zgjidh të paktën një lloj karakteri.")
    groups = [GROUPS[t] for t in dict.fromkeys(types)]
    pool = "".join(groups)
    chars = [secrets.choice(g) for g in groups]
    chars += [secrets.choice(pool) for _ in range(length - len(chars))]
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars), strength(length, len(pool))


def strength(length, pool_size):
    bits = length * math.log2(pool_size)
    if bits < 50:
        return "I dobët"
    return "Mesatar" if bits < 75 else "I fortë"
