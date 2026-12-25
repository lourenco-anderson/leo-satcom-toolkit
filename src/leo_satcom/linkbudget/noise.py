from leo_satcom.common import constants, units


def noise_spectral_density_watt_per_hz(
    temperature_k: float,
) -> float:
    """Calculate the thermal noise spectral density in W/Hz.

    Args:
        temperature_k: Strictly positive noise temperature in kelvin.

    Returns:
        Thermal noise spectral density in W/Hz.

    Raises:
        ValueError: If the temperature is non-positive.
    """
    if temperature_k <= 0:
        raise ValueError("Temperature must be strictly positive.")

    return constants.BOLTZMANN_CONSTANT_J_K * temperature_k


def noise_spectral_density_dbw_per_hz(
    temperature_k: float,
) -> float:
    """Calculate the thermal noise spectral density in dBW/Hz.

    Args:
        temperature_k: Strictly positive noise temperature in kelvin.

    Returns:
        Thermal noise spectral density in dBW/Hz.

    Raises:
        ValueError: If the temperature is non-positive.
    """
    return units.linear_to_db(noise_spectral_density_watt_per_hz(temperature_k))


def thermal_noise_watt(
    temperature_k: float,
    bandwidth_hz: float,
) -> float:
    """Calculate the thermal noise power in watts.

    Args:
        temperature_k: Strictly positive noise temperature in kelvin.
        bandwidth_hz: Strictly positive equivalent noise bandwidth in hertz.

    Returns:
        Thermal noise power in watts.

    Raises:
        ValueError: If the temperature or bandwidth is non-positive.
    """
    if bandwidth_hz <= 0:
        raise ValueError("Bandwidth must be strictly positive.")

    return noise_spectral_density_watt_per_hz(temperature_k) * bandwidth_hz


def thermal_noise_dbw(
    temperature_k: float,
    bandwidth_hz: float,
) -> float:
    """Calculate the thermal noise power in dBW.

    Args:
        temperature_k: Strictly positive noise temperature in kelvin.
        bandwidth_hz: Strictly positive equivalent noise bandwidth in hertz.

    Returns:
        Thermal noise power in dBW.

    Raises:
        ValueError: If the temperature or bandwidth is non-positive.
    """
    return units.watt_to_dbw(thermal_noise_watt(temperature_k, bandwidth_hz))
