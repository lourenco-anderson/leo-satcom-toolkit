import math

import pytest

from leo_satcom.linkbudget import receiver

RX_SCENARIO = [
    (0, 100, 0, 0),
    (30, 120, 20, 0),
    (38, 150, 20, 2),
    (40, 160, 30, 5),
    (-3, 100, -3, 4),
    (10, 0, 0, 0),
]

# Reference-value testing


@pytest.mark.parametrize(
    "eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db, expected_received_power_dbw",
    [
        (0, 100, 0, 0, -100),
        (30, 120, 20, 0, -70),
        (38, 150, 20, 2, -94),
        (40, 160, 30, 5, -95),
        (-3, 100, -3, 4, -110),
        (10, 0, 0, 0, 10),
    ],
)
def test_received_power_dbw(
    eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db, expected_received_power_dbw
):
    assert receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    ) == pytest.approx(expected_received_power_dbw, abs=1e-4)


@pytest.mark.parametrize(
    "eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db, expected_received_power_watt",
    [
        (0, 100, 0, 0, 1e-10),
        (30, 120, 20, 0, 1e-7),
        (38, 150, 20, 2, 3.98107e-10),
        (40, 160, 30, 5, 3.16228e-10),
        (-3, 100, -3, 4, 1e-11),
        (10, 0, 0, 0, 10),
    ],
)
def test_received_power_watt(
    eirp_dbw,
    path_loss_db,
    rx_antenna_gain_dbi,
    rx_loss_db,
    expected_received_power_watt,
):
    assert receiver.received_power_watt(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    ) == pytest.approx(expected_received_power_watt, rel=1e-5, abs=0.0)


# Invalid-input testing


@pytest.mark.parametrize(
    "eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db",
    [(30, -1, 20, 0), (30, 150, 20, -1)],
)
@pytest.mark.parametrize(
    "received_power_function",
    [receiver.received_power_dbw, receiver.received_power_watt],
)
def test_received_power_invalid_input(
    received_power_function, eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
):
    with pytest.raises(ValueError):
        received_power_function(eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db)


# Mathematical property testing


@pytest.mark.parametrize(
    "eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db",
    RX_SCENARIO,
)
def test_received_power_eirp_property(
    eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
):
    initial_received_power = receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    )
    new_received_power = receiver.received_power_dbw(
        eirp_dbw + 3, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    )
    assert new_received_power - initial_received_power == pytest.approx(3.0, abs=1e-4)


@pytest.mark.parametrize(
    "eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db",
    RX_SCENARIO,
)
def test_received_power_path_loss_property(
    eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
):
    initial_received_power = receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    )
    new_received_power = receiver.received_power_dbw(
        eirp_dbw, path_loss_db + 6, rx_antenna_gain_dbi, rx_loss_db
    )
    assert new_received_power - initial_received_power == pytest.approx(-6.0, abs=1e-4)


@pytest.mark.parametrize(
    "eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db",
    RX_SCENARIO,
)
def test_received_power_rx_gain_property(
    eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
):
    initial_received_power = receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    )
    new_received_power = receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi + 5, rx_loss_db
    )
    assert new_received_power - initial_received_power == pytest.approx(5.0, abs=1e-4)


@pytest.mark.parametrize(
    "eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db",
    RX_SCENARIO,
)
def test_received_power_rx_loss_property(
    eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
):
    initial_received_power = receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    )
    new_received_power = receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db + 5
    )
    assert new_received_power - initial_received_power == pytest.approx(-5.0, abs=1e-4)


@pytest.mark.parametrize(
    "eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db",
    RX_SCENARIO,
)
def test_received_power_linear_scale_property(
    eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
):
    initial_received_power = receiver.received_power_watt(
        eirp_dbw,
        path_loss_db,
        rx_antenna_gain_dbi,
        rx_loss_db,
    )

    new_received_power = receiver.received_power_watt(
        eirp_dbw + 10 * math.log10(2),
        path_loss_db,
        rx_antenna_gain_dbi,
        rx_loss_db,
    )

    assert new_received_power == pytest.approx(
        2 * initial_received_power,
        rel=1e-6,
        abs=0.0,
    )


# Default-argument testing


@pytest.mark.parametrize(
    "eirp_dbw, path_loss_db, rx_antenna_gain_dbi",
    [
        (0, 100, 0),
        (30, 120, 20),
        (38, 150, 20),
        (40, 160, 30),
        (-3, 100, -3),
        (10, 0, 0),
    ],
)
def test_received_power_default_argument(eirp_dbw, path_loss_db, rx_antenna_gain_dbi):
    implicit_received_power = receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi
    )

    explicit_received_power = receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi, 0.0
    )
    assert implicit_received_power == explicit_received_power
