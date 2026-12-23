import pytest

from leo_satcom.linkbudget import transmitter


TX_SCENARIOS = [
    (1, 0, 0),
    (10, 20, 0),
    (10, 30, 2),
    (100, 30, 5),
    (1, -3, 0),
    (1, 0, 10),
]


# Reference-value testing


@pytest.mark.parametrize(
    "tx_power_w, antenna_gain_dbi, tx_loss_db, expected_eirp_dbw",
    [
        (1, 0, 0, 0),
        (10, 20, 0, 30),
        (10, 30, 2, 38),
        (100, 30, 5, 45),
        (1, -3, 0, -3),
        (1, 0, 10, -10),
    ],
)
def test_eirp_dbw(tx_power_w, antenna_gain_dbi, tx_loss_db, expected_eirp_dbw):
    assert transmitter.eirp_dbw(
        tx_power_w, antenna_gain_dbi, tx_loss_db
    ) == pytest.approx(expected_eirp_dbw, abs=1e-4)


@pytest.mark.parametrize(
    "tx_power_w, antenna_gain_dbi, tx_loss_db, expected_eirp_watt",
    [
        (1, 0, 0, 1),
        (10, 20, 0, 1000),
        (10, 30, 2, 6309.5734),
        (100, 30, 5, 31622.7766),
        (1, -3, 0, 0.501187),
        (1, 0, 10, 0.1),
    ],
)
def test_eirp_watt(tx_power_w, antenna_gain_dbi, tx_loss_db, expected_eirp_watt):
    assert transmitter.eirp_watt(
        tx_power_w, antenna_gain_dbi, tx_loss_db
    ) == pytest.approx(expected_eirp_watt, rel=1e-4)


# Invalid-input testing


@pytest.mark.parametrize(
    "tx_power_w, antenna_gain_dbi, tx_loss_db",
    [
        (0, 30, 2),
        (-1, 30, 2),
        (10, 30, -1),
    ],
)
@pytest.mark.parametrize(
    "eirp_function",
    [
        transmitter.eirp_dbw,
        transmitter.eirp_watt,
    ],
)
def test_eirp_invalid_input(eirp_function, tx_power_w, antenna_gain_dbi, tx_loss_db):
    with pytest.raises(ValueError):
        eirp_function(tx_power_w, antenna_gain_dbi, tx_loss_db)


# Mathematical property testing


@pytest.mark.parametrize(
    "tx_power_w, antenna_gain_dbi, tx_loss_db",
    TX_SCENARIOS,
)
def test_eirp_double_tx_power_property(tx_power_w, antenna_gain_dbi, tx_loss_db):
    initial_eirp = transmitter.eirp_dbw(tx_power_w, antenna_gain_dbi, tx_loss_db)

    new_eirp = transmitter.eirp_dbw(2 * tx_power_w, antenna_gain_dbi, tx_loss_db)

    assert new_eirp - initial_eirp == pytest.approx(3.0103, abs=1e-4)


@pytest.mark.parametrize(
    "tx_power_w, antenna_gain_dbi, tx_loss_db",
    TX_SCENARIOS,
)
def test_eirp_antenna_gain_property(tx_power_w, antenna_gain_dbi, tx_loss_db):
    initial_eirp = transmitter.eirp_dbw(tx_power_w, antenna_gain_dbi, tx_loss_db)

    new_eirp = transmitter.eirp_dbw(tx_power_w, antenna_gain_dbi + 5, tx_loss_db)

    assert new_eirp - initial_eirp == pytest.approx(5.0, abs=1e-4)


@pytest.mark.parametrize(
    "tx_power_w, antenna_gain_dbi, tx_loss_db",
    TX_SCENARIOS,
)
def test_eirp_loss_property(tx_power_w, antenna_gain_dbi, tx_loss_db):
    initial_eirp = transmitter.eirp_dbw(tx_power_w, antenna_gain_dbi, tx_loss_db)

    new_eirp = transmitter.eirp_dbw(tx_power_w, antenna_gain_dbi, tx_loss_db + 5)

    assert new_eirp - initial_eirp == pytest.approx(-5.0, abs=1e-4)


@pytest.mark.parametrize(
    "tx_power_w",
    [1, 10, 100],
)
def test_eirp_ideal_tx_property(tx_power_w):
    assert transmitter.eirp_watt(tx_power_w, 0, 0) == pytest.approx(
        tx_power_w, rel=1e-4
    )


# Default-argument testing


@pytest.mark.parametrize(
    "tx_power_w, antenna_gain_dbi",
    [
        (1, 0),
        (10, 20),
        (10, 30),
        (100, 30),
        (1, -3),
        (10, 0),
    ],
)
def test_eirp_default_argument_property(tx_power_w, antenna_gain_dbi):
    implicit_loss = transmitter.eirp_dbw(tx_power_w, antenna_gain_dbi)

    explicit_loss = transmitter.eirp_dbw(tx_power_w, antenna_gain_dbi, 0.0)

    assert implicit_loss == explicit_loss
