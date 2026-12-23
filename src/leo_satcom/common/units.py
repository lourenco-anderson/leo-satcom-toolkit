import math


def linear_to_db(linear_ratio: float) -> float:
    """Convert a linear power ratio to decibels.

    Args:
        linear_ratio: Strictly positive linear power ratio.

    Returns:
        Power ratio in decibels.

    Raises:
        ValueError: If linear_ratio is non-positive.
    """
    if linear_ratio <= 0:
        raise ValueError("Linear ratio must be strictly positive.")
    return 10 * math.log10(linear_ratio)


def db_to_linear(db_ratio: float) -> float:
    """Convert a Power ratio in decibels to a linear power ratio.

    Args:
        db_ratio: Power ratio in decibels.

    Returns:
        Strictly positive linear power ratio.
    """
    return 10 ** (db_ratio / 10)


def watt_to_dbw(power_w: float) -> float:
    """Convert a power in watts to decibel watts.

    Args:
        power_w: Strictly positive linear power value.

    Returns:
        Power in decibel watts.

    Raises:
        ValueError: If power_w is non-positive.
    """
    return linear_to_db(power_w)


def dbw_to_watt(power_dbw: float) -> float:
    """Convert a Power in dBW value to linear Watt.

    Args:
        power_dbw: Decibel Watt

    Returns:
        Power in linear Watt.
    """
    return db_to_linear(power_dbw)


def watt_to_dbm(power_w: float) -> float:
    """Convert a power in watts to decibel-milliwatts.

    Args:
        power_w: Strictly positive linear power value.

    Returns:
        Power in decibel-milliwatts.

    Raises:
        ValueError: If power_w is non-positive.
    """
    return watt_to_dbw(power_w) + 30


def dbm_to_watt(power_dbm: float) -> float:
    """Convert a power in dBm to linear watts.

    Args:
        power_dbm: Power in decibel-milliwatts.

    Returns:
        Power in linear watts.
    """
    return dbw_to_watt(power_dbm - 30)
