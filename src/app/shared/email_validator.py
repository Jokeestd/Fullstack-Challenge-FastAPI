## Email validator utility complete, with advanced validation and recognizing common email patterns, not accepting obviously invalid emails or invalid characters
import re

EMAIL_PATTERN = re.compile(
    r"^(?!\.)(?!.*\.\.)[a-zA-Z0-9._%+-]+(?<!\.)@"
    r"(?!-)[a-zA-Z0-9-]+(?<!-)(?:\.(?!-)[a-zA-Z0-9-]+(?<!-))*\.[a-zA-Z]{2,}$"
)


def validate_email(email: str) -> bool:
    if not isinstance(email, str) or len(email) > 254:
        return False
    return bool(EMAIL_PATTERN.fullmatch(email))
