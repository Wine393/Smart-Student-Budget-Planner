def parse_amount(text, name, must_be_positive=False):
    """Validate input and convert it to a number."""

    raw = str(text).strip().replace(",", "").replace("฿", "")

    if not raw:
        return None, f"<b>{name}</b> is required."

    try:
        value = float(raw)
    except ValueError:
        return None, f"<b>{name}</b> must be a valid number."

    if not np.isfinite(value):
        return None, f"<b>{name}</b> must be a finite number."

    if value < 0:
        return None, f"<b>{name}</b> cannot be negative."

    if must_be_positive and value == 0:
        return None, f"<b>{name}</b> must be greater than zero."

    if value > MAX_AMOUNT:
        return None, f"<b>{name}</b> cannot exceed {MAX_AMOUNT:,} THB."

    return value, None
