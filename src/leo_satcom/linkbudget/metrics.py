import math


def snr_linear(signal_power_w: float, noise_power_w: float) -> float:
    """Calculate the signal-to-noise ratio in linear scale.

    Args:
        signal_power_w: Strictly positive signal power in watts.
        noise_power_w: Strictly positive noise power in watts.

    Returns:
        Signal-to-noise ratio in linear scale.

    Raises:
        ValueError: If the signal power or noise power is non-positive.
    """
    if signal_power_w <= 0:
        raise ValueError("Signal Power must be strictly positive.")
    if noise_power_w <= 0:
        raise ValueError("Noise Power must be strictly positive.")
    return signal_power_w / noise_power_w


def snr_db(signal_power_dbw: float, noise_power_dbw: float) -> float:
    """Calculate the signal-to-noise ratio in decibels.

    Args:
        signal_power_dbw: Signal power in decibel watts.
        noise_power_dbw: Noise power in decibel watts.

    Returns:
        Signal-to-noise ratio in decibels.
    """
    return signal_power_dbw - noise_power_dbw


def c_over_n0_linear(
    carrier_power_w: float,
    noise_spectral_density_watt_per_hz: float,
) -> float:
    """Calculate the carrier-to-noise density ratio in linear scale.

    Args:
        carrier_power_w: Strictly positive carrier power in watts.
        noise_spectral_density_watt_per_hz: Strictly positive noise spectral density in watts per hertz.

    Returns:
        Carrier-to-noise density ratio in hertz (Hz).

    Raises:
        ValueError: If the carrier power or noise spectral density is non-positive.
    """
    if carrier_power_w <= 0:
        raise ValueError("Carrier power must be strictly positive.")
    if noise_spectral_density_watt_per_hz <= 0:
        raise ValueError("Noise spectral density must be strictly positive.")
    return carrier_power_w / noise_spectral_density_watt_per_hz


def c_over_n0_dbhz(
    carrier_power_dbw: float,
    noise_spectral_density_dbw_per_hz: float,
) -> float:
    """Calculate the carrier-to-noise density ratio in decibels hertz.

    Args:
        carrier_power_dbw: Signal power in decibel watts.
        noise_spectral_density_dbw_per_hz: Noise spectral density in decibel watts per hertz.

    Returns:
        Carrier-to-noise density ratio in db-Hz.
    """
    return carrier_power_dbw - noise_spectral_density_dbw_per_hz


def eb_over_n0_linear(
    c_over_n0_hz: float,
    bit_rate_bps: float,
) -> float:
    """Calculate the energy per bit to noise density ratio in linear scale.

    Args:
        c_over_n0_hz: Strictly positive carrier-to-noise density ratio in hertz.
        bit_rate_bps: Strictly positive bit rate in bits per second.

    Returns:
        Energy-per-bit-to-noise density ratio in linear scale.
    """
    if c_over_n0_hz <= 0:
        raise ValueError("Carrier-to-noise density ratio must be strictly positive.")
    if bit_rate_bps <= 0:
        raise ValueError("Bit rate must be strictly positive.")
    return c_over_n0_hz / bit_rate_bps


def eb_over_n0_db(
    c_over_n0_dbhz: float,
    bit_rate_bps: float,
) -> float:
    """Calculate the energy per bit to noise density ratio in decibels.

    Args:
        c_over_n0_dbhz: Carrier-to-noise density ratio in decibel hertz.
        bit_rate_bps: Strictly positive bit rate in bits per second.

    Returns:
        Energy-per-bit-to-noise density ratio in decibels.
    """
    if bit_rate_bps <= 0:
        raise ValueError("Bit rate must be strictly positive.")
    return c_over_n0_dbhz - 10 * math.log10(bit_rate_bps)


def link_margin_db(
    available_metric_db: float,
    required_metric_db: float,
) -> float:
    """Calculate the link margin in decibels.

    Args:
        available_metric_db: Available metric in decibels.
        required_metric_db: Required metric in decibels.

    Returns:
        Link margin in decibels.
    """
    return available_metric_db - required_metric_db


def meets_link_requirements(
    available_metric_db: float,
    required_metric_db: float,
    minimum_margin_db: float = 0.0,
) -> bool:
    """Determine if the link meets the requirements.

    Args:
        available_metric_db: Available metric in decibels.
        required_metric_db: Required metric in decibels.
        minimum_margin_db: Non-negative minimum required link margin in decibels.

    Returns:
        True if the link meets the requirements, False otherwise.

    Raises:
        ValueError: If the minimum margin is negative.
    """
    if minimum_margin_db < 0:
        raise ValueError("Minimum margin must be non-negative.")
    return link_margin_db(available_metric_db, required_metric_db) >= minimum_margin_db
