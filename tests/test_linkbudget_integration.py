import pytest

from leo_satcom.linkbudget import (
    propagation,
    receiver,
    transmitter,
)


def test_leo_link_received_power():
    # Scenario configuration
    distance_m = 600e3
    frequency_hz = 2e9

    tx_power_w = 10
    tx_antenna_gain_dbi = 30
    tx_loss_db = 2

    rx_antenna_gain_dbi = 20
    rx_loss_db = 2

    expected_received_power_dbw = -98.0314

    # Calculate EIRP
    eirp_dbw = transmitter.eirp_dbw(tx_power_w, tx_antenna_gain_dbi, tx_loss_db)

    # Calculate free-space path loss
    path_loss_db = propagation.free_space_path_loss_db(distance_m, frequency_hz)

    # Calculate received power
    received_power_dbw = receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    )

    # Verify the received power
    assert received_power_dbw == pytest.approx(expected_received_power_dbw, abs=1e-4)


def test_leo_link_distance_property():
    initial_distance_m = 600e3
    new_distance_m = 2 * initial_distance_m
    frequency_hz = 2e9

    tx_power_w = 10
    tx_antenna_gain_dbi = 30
    tx_loss_db = 2

    rx_antenna_gain_dbi = 20
    rx_loss_db = 2

    # Calculate EIRP
    eirp_dbw = transmitter.eirp_dbw(tx_power_w, tx_antenna_gain_dbi, tx_loss_db)

    # Calculate free-space path loss
    initial_path_loss_db = propagation.free_space_path_loss_db(
        initial_distance_m, frequency_hz
    )
    new_path_loss_db = propagation.free_space_path_loss_db(new_distance_m, frequency_hz)

    # Calculate received power
    initial_received_power_dbw = receiver.received_power_dbw(
        eirp_dbw, initial_path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    )
    new_received_power_dbw = receiver.received_power_dbw(
        eirp_dbw, new_path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    )

    # Verify the received power
    assert new_received_power_dbw - initial_received_power_dbw == pytest.approx(
        -6.0206, abs=1e-4
    )
