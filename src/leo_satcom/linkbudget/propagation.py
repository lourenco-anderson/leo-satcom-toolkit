import math

from leo_satcom.common import constants, units


def free_space_path_loss(
    distance_m: float,
    frequency_hz: float,
) -> float:
    """Calculate the free-space path loss in linear scale.

    Args:
        distance_m: Strictly positive distance.
        frequency_hz: Strictly positive frequency

    Returns:
        Linear free-space path loss.

    Raises:
        ValueError: If distance_m or frequency_hz is non-positive.
    """
    if distance_m <= 0:
        raise ValueError("Distance must be strictly positive.")
    if frequency_hz <= 0:
        raise ValueError("Frequency must be strictly positive.")
    return (4 * math.pi * distance_m * frequency_hz / constants.SPEED_OF_LIGHT_M_S) ** 2


def free_space_path_loss_db(
    distance_m: float,
    frequency_hz: float,
) -> float:
    """Calculate the free-space path loss in decibels.

    Args:
        distance_m: Strictly positive distance.
        frequency_hz: Strictly positive frequency

    Returns:
        Decibel free-space path loss.

    Raises:
            ValueError: If distance_m or frequency_hz is non-positive.
    """
    return units.linear_to_db(free_space_path_loss(distance_m, frequency_hz))
