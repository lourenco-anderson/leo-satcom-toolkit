from leo_satcom.common import units


def eirp_dbw(
    tx_power_w: float,
    antenna_gain_dbi: float,
    tx_loss_db: float = 0.0,
) -> float:
    """Calculate the effective isotropic radiated power in dBW.

    Args:
        tx_power_w: Strictly positive transmit power in watts.
        antenna_gain_dbi: Antenna gain in dBi.
        tx_loss_db: Non-negative transmission loss in dB.

    Returns:
        EIRP in dBW.

    Raises:
        ValueError: If tx_power_w is non-positive or tx_loss_db
            is negative.
    """
    if tx_power_w <= 0:
        raise ValueError("Transmit power must be strictly positive.")

    if tx_loss_db < 0:
        raise ValueError("Transmission loss must be non-negative.")

    return units.watt_to_dbw(tx_power_w) + antenna_gain_dbi - tx_loss_db


def eirp_watt(
    tx_power_w: float,
    antenna_gain_dbi: float,
    tx_loss_db: float = 0.0,
) -> float:
    """Calculate the effective isotropic radiated power in watts.

    Args:
        tx_power_w: Strictly positive transmit power in watts.
        antenna_gain_dbi: Antenna gain in dBi.
        tx_loss_db: Non-negative transmission loss in dB.

    Returns:
        EIRP in watts.

    Raises:
        ValueError: If tx_power_w is non-positive or tx_loss_db
            is negative.
    """
    return units.dbw_to_watt(eirp_dbw(tx_power_w, antenna_gain_dbi, tx_loss_db))
