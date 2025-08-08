import re
from datetime import datetime

def parse_year(value: str) -> int:
    """
    Accepts 'YYYY', 'YYYY-MM', or 'YYYY-MM-DD' and returns the year as int.
    Raises ValueError for invalid formats.
    """
    if value is None or str(value).strip() == "":
        raise ValueError("Missing year value")

    s = str(value).strip()

    # Full date first
    try:
        if len(s) >= 10 and s[4] == "-":
            return datetime.fromisoformat(s[:10]).year
    except Exception:
        pass

    # YYYY-MM
    if re.fullmatch(r"\d{4}-\d{2}", s):
        return int(s[:4])

    # YYYY
    if re.fullmatch(r"\d{4}", s):
        return int(s)

    raise ValueError("Use year formats: 'YYYY', 'YYYY-MM', or 'YYYY-MM-DD'.")
