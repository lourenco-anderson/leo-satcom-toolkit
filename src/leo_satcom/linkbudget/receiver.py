from leo_satcom.common import units


def received_power_dbw(
    eirp_dbw: float,
    path_loss_db: float,
    rx_antenna_gain_dbi: float,
    rx_loss_db: float = 0.0,
) -> float:
    """Calculate the received signal power in dBW.

    Args:
        eirp_dbw: EIRP in dBW.
        path_loss_db: Non-negative path loss in dB.
        rx_antenna_gain_dbi: Receiver antenna gain in dBi.
        rx_loss_db: Non-negative receiver loss in dB.

    Returns:
        Received signal power in dBW.

    Raises:
        ValueError: If path_loss_db or rx_loss_db is negative.
    """
    if path_loss_db < 0:
        raise ValueError("Path loss must be non-negative.")

    if rx_loss_db < 0:
        raise ValueError("Receiver loss must be non-negative.")

    return eirp_dbw - path_loss_db + rx_antenna_gain_dbi - rx_loss_db


def received_power_watt(
    eirp_dbw: float,
    path_loss_db: float,
    rx_antenna_gain_dbi: float,
    rx_loss_db: float = 0.0,
) -> float:
    """Calculate the received signal power in watts.

    Args:
        eirp_dbw: EIRP in dBW.
        path_loss_db: Non-negative path loss in dB.
        rx_antenna_gain_dbi: Receiver antenna gain in dBi.
        rx_loss_db: Non-negative receiver loss in dB.

    Returns:
        Received signal power in watts.

    Raises:
        ValueError: If path_loss_db or rx_loss_db is negative.
    """
    return units.dbw_to_watt(
        received_power_dbw(
            eirp_dbw,
            path_loss_db,
            rx_antenna_gain_dbi,
            rx_loss_db,
        )
    )
