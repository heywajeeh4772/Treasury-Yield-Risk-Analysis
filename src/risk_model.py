def calculate_dv01(market_value, modified_duration):
    """
    Calculate dollar value of a 1 basis point yield change.
    """
    if market_value < 0:
        raise ValueError("Market value cannot be negative")

    if modified_duration < 0:
        raise ValueError("Modified duration cannot be negative")

    return market_value * modified_duration * 0.0001