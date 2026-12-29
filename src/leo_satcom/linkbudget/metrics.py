def snr_linear(signal_power_w: float, noise_power_w: float) -> float:
    """Calculate the signal-to-noise ration in linear scale.

    Args:
        signal_power_w: Strictly positive signal power in watts.
        noise_power_w: Strictly positive noise power in watts.

    Returns:
        Signal-to-noise ration in linear scale.

    Raises:
        ValueError: If the signal power or noise power is non-positive.
    """
    if signal_power_w <= 0:
        raise ValueError("Signal Power must be strictly positive.")
    if noise_power_w <= 0:
        raise ValueError("Noise Power must be strictly positive.")
    return signal_power_w / noise_power_w


def snr_db(signal_power_dbw: float, noise_power_dbw: float) -> float:
    """Calculate the signal-to-noise ration in decibels.

    Args:
        signal_power_dbw: Signal power in decibel watts.
        noise_power_dbw: Noise power in decibel watts.

    Returns:
        Signal-to-noise ration in decibels.
    """
    return signal_power_dbw - noise_power_dbw
