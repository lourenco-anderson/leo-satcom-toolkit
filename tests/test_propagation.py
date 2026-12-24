import pytest

from leo_satcom.linkbudget import propagation


@pytest.mark.parametrize(
    "distance_m, frequency_hz, expected_loss_db",
    [
        (1e3, 1e9, 92.4478),
        (6e5, 2e9, 154.0314),
        (12e5, 2e9, 160.0520),
        (6e5, 12e9, 169.5944),
        (6e5, 20e9, 174.0314),
    ],
)
def test_free_space_path_loss_db(distance_m, frequency_hz, expected_loss_db):
    assert propagation.free_space_path_loss_db(
        distance_m, frequency_hz
    ) == pytest.approx(expected_loss_db, abs=1e-4)


@pytest.mark.parametrize(
    "distance_m, frequency_hz",
    [(0, 2e9), (-1, 2e9), (6e5, 0), (6e5, -1)],
)
def test_free_space_path_loss_invalid_input(distance_m, frequency_hz):
    with pytest.raises(ValueError):
        propagation.free_space_path_loss(distance_m, frequency_hz)


@pytest.mark.parametrize(
    "distance_m, frequency_hz, expected_loss_db",
    [
        (1e3, 1e9, 6.0206),
        (6e5, 2e9, 6.0206),
        (12e5, 2e9, 6.0206),
        (6e5, 12e9, 6.0206),
        (6e5, 20e9, 6.0206),
    ],
)
def test_free_space_path_loss_db_distance_property(
    distance_m, frequency_hz, expected_loss_db
):
    double_distance_diff = propagation.free_space_path_loss_db(
        2 * distance_m, frequency_hz
    ) - propagation.free_space_path_loss_db(distance_m, frequency_hz)

    assert double_distance_diff == pytest.approx(expected_loss_db, abs=1e-6)


@pytest.mark.parametrize(
    "distance_m, frequency_hz, expected_loss_db",
    [
        (1e3, 1e9, 6.0206),
        (6e5, 2e9, 6.0206),
        (12e5, 2e9, 6.0206),
        (6e5, 12e9, 6.0206),
        (6e5, 20e9, 6.0206),
    ],
)
def test_free_space_path_loss_db_frequency_property(
    distance_m, frequency_hz, expected_loss_db
):

    double_frequency_diff = propagation.free_space_path_loss_db(
        distance_m, 2 * frequency_hz
    ) - propagation.free_space_path_loss_db(distance_m, frequency_hz)

    assert double_frequency_diff == pytest.approx(expected_loss_db, abs=1e-4)
