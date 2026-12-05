import secrets
import string

ALPHABET = string.ascii_letters + string.digits


def generate_short_code(length: int = 6) -> str:
    # secrets instead of random: codes can't be predicted from previous ones
    return "".join(secrets.choice(ALPHABET) for _ in range(length))
