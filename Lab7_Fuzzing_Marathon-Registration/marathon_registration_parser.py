import re

# Only plain ASCII digits are accepted. This rejects things int() would quietly
# allow, such as "1_0", "+5", "-5", " 5 " or non-ASCII digits.
_DIGITS = re.compile(r"[0-9]+")


def _to_whole_number(token, max_digits):
    """Return token as an int, or None if it is not a short run of ASCII digits."""
    if not isinstance(token, str):
        return None
    token = token.strip()
    if len(token) > max_digits or _DIGITS.fullmatch(token) is None:
        return None
    return int(token)


def format_bib_name(name):
    """
    Upper-cases a runner's name and cuts it to 12 characters for the bib.

    Returns None (instead of crashing) if name is not a string or is blank.
    """
    if not isinstance(name, str):
        return None
    name = name.strip()
    if not name:
        return None
    return name.upper()[:12].strip()


def parse_finish_time(text):
    """
    Converts a finish time written as H:MM:SS into seconds.

    Returns None (instead of crashing) if text is not a string, does not have
    exactly three parts, has non-numeric parts, or has minutes/seconds >= 60.
    """
    if not isinstance(text, str):
        return None
    parts = text.strip().split(':')
    if len(parts) != 3:
        return None
    hours = _to_whole_number(parts[0], 2)
    minutes = _to_whole_number(parts[1], 2)
    seconds = _to_whole_number(parts[2], 2)
    if hours is None or minutes is None or seconds is None:
        return None
    if minutes >= 60 or seconds >= 60:
        return None
    return hours * 3600 + minutes * 60 + seconds


def average_split(text):
    """
    Averages split times given in minutes, separated by spaces.

    Returns None (instead of crashing) if text is not a string, contains no
    splits, or any split is not a whole non-negative number.
    """
    if not isinstance(text, str):
        return None
    tokens = text.split()
    if not tokens:
        return None
    splits = []
    for token in tokens:
        value = _to_whole_number(token, 4)
        if value is None:
            return None
        splits.append(value)
    return sum(splits) / len(splits)


def main():
    print("==== Running format_bib_name ====")
    value = input("Enter the name to print on the bib: ")
    result = format_bib_name(value)
    print("Bib name:", result if result is not None else "Invalid name (cannot be blank)")

    print("\n==== Running parse_finish_time ====")
    value = input("Enter a finish time as H:MM:SS (e.g. 3:45:10): ")
    result = parse_finish_time(value)
    print("Finish time in seconds:",
          result if result is not None else "Invalid time (use H:MM:SS, e.g. 3:45:10)")

    print("\n==== Running average_split ====")
    value = input("Enter your 5 km split times in minutes separated by spaces (e.g. 25 26 24): ")
    result = average_split(value)
    print("Average split (minutes):",
          result if result is not None else "Invalid splits (use whole numbers, e.g. 25 26 24)")


if __name__ == "__main__":
    main()
