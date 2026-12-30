import math

import pytest

from leo_satcom.linkbudget import (
    metrics,
    noise,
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


def test_leo_link_snr():
    # Scenario configuration
    distance_m = 600e3
    frequency_hz = 2e9

    tx_power_w = 10
    tx_antenna_gain_dbi = 30
    tx_loss_db = 2

    rx_antenna_gain_dbi = 20
    rx_loss_db = 2

    temperature_k = 290
    bandwidth_hz = 20e6

    expected_snr_db = 32.9335

    # Calculate EIRP
    eirp_dbw = transmitter.eirp_dbw(tx_power_w, tx_antenna_gain_dbi, tx_loss_db)

    # Calculate free-space path loss
    path_loss_db = propagation.free_space_path_loss_db(distance_m, frequency_hz)

    # Calculate received power
    received_power_dbw = receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    )

    # Calculate noise power
    noise_power_dbw = noise.thermal_noise_dbw(temperature_k, bandwidth_hz)

    # Calculate SNR
    snr_db = metrics.snr_db(received_power_dbw, noise_power_dbw)

    # Verify the SNR
    assert snr_db == pytest.approx(expected_snr_db, abs=1e-4)


def test_leo_link_snr_distance_property():
    initial_distance_m = 600e3
    new_distance_m = 2 * initial_distance_m
    frequency_hz = 2e9

    tx_power_w = 10
    tx_antenna_gain_dbi = 30
    tx_loss_db = 2

    rx_antenna_gain_dbi = 20
    rx_loss_db = 2

    temperature_k = 290
    bandwidth_hz = 20e6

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

    # Calculate noise power
    noise_power_dbw = noise.thermal_noise_dbw(temperature_k, bandwidth_hz)

    # Calculate SNR
    initial_snr_db = metrics.snr_db(initial_received_power_dbw, noise_power_dbw)
    new_snr_db = metrics.snr_db(new_received_power_dbw, noise_power_dbw)

    # Verify the SNR
    assert new_snr_db - initial_snr_db == pytest.approx(-6.0206, abs=1e-4)


def test_leo_link_snr_bandwidth_property():
    # Scenario configuration
    distance_m = 600e3
    frequency_hz = 2e9

    tx_power_w = 10
    tx_antenna_gain_dbi = 30
    tx_loss_db = 2

    rx_antenna_gain_dbi = 20
    rx_loss_db = 2

    temperature_k = 290
    initial_bandwidth_hz = 20e6
    new_bandwidth_hz = 2 * initial_bandwidth_hz

    # Calculate EIRP
    eirp_dbw = transmitter.eirp_dbw(tx_power_w, tx_antenna_gain_dbi, tx_loss_db)

    # Calculate free-space path loss
    path_loss_db = propagation.free_space_path_loss_db(distance_m, frequency_hz)

    # Calculate received power
    received_power_dbw = receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    )

    # Calculate noise power
    initial_noise_power_dbw = noise.thermal_noise_dbw(
        temperature_k, initial_bandwidth_hz
    )
    new_noise_power_dbw = noise.thermal_noise_dbw(temperature_k, new_bandwidth_hz)

    # Calculate SNR
    initial_snr_db = metrics.snr_db(received_power_dbw, initial_noise_power_dbw)
    new_snr_db = metrics.snr_db(received_power_dbw, new_noise_power_dbw)

    # Verify the SNR
    assert new_snr_db - initial_snr_db == pytest.approx(-3.0103, abs=1e-4)


def test_leo_link_carrier_to_noise_sensity():
    # Scenario configuration
    distance_m = 600e3
    frequency_hz = 2e9

    tx_power_w = 10
    tx_antenna_gain_dbi = 30
    tx_loss_db = 2

    rx_antenna_gain_dbi = 20
    rx_loss_db = 2

    temperature_k = 290

    expected_cn0_dbhz = 105.9438

    # Calculate EIRP
    eirp_dbw = transmitter.eirp_dbw(tx_power_w, tx_antenna_gain_dbi, tx_loss_db)

    # Calculate free-space path loss
    path_loss_db = propagation.free_space_path_loss_db(distance_m, frequency_hz)

    # Calculate received carrier power
    received_carrier_power_dbw = receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    )

    # Calculate noise spectral density
    noise_spectral_density_dbw_per_hz = noise.noise_spectral_density_dbw_per_hz(
        temperature_k
    )

    # Calculate C/N0
    cn0_dbhz = metrics.c_over_n0_dbhz(
        received_carrier_power_dbw, noise_spectral_density_dbw_per_hz
    )
    # Verify C/N0
    assert cn0_dbhz == pytest.approx(expected_cn0_dbhz, abs=1e-4)


def test_leo_link_energy_per_bit():
    # Scenario configuration
    distance_m = 600e3
    frequency_hz = 2e9

    tx_power_w = 10
    tx_antenna_gain_dbi = 30
    tx_loss_db = 2

    rx_antenna_gain_dbi = 20
    rx_loss_db = 2

    temperature_k = 290
    bit_rate_bps = 40e6

    expected_eb_over_n0_db = 29.9232

    # Calculate EIRP
    eirp_dbw = transmitter.eirp_dbw(tx_power_w, tx_antenna_gain_dbi, tx_loss_db)

    # Calculate free-space path loss
    path_loss_db = propagation.free_space_path_loss_db(distance_m, frequency_hz)

    # Calculate received power
    received_power_dbw = receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    )

    # Calculate noise spectral density
    noise_spectral_density_dbw_per_hz = noise.noise_spectral_density_dbw_per_hz(
        temperature_k
    )
    # Calculate C/N0
    cn0_dbhz = metrics.c_over_n0_dbhz(
        received_power_dbw, noise_spectral_density_dbw_per_hz
    )

    # Calculate Eb/N0
    eb_over_n0_db = metrics.eb_over_n0_db(cn0_dbhz, bit_rate_bps)

    # Verify Eb/N0
    assert eb_over_n0_db == pytest.approx(expected_eb_over_n0_db, abs=1e-4)


def test_leo_link_SNR_energy_per_bit_consistency():
    # Scenario configuration
    distance_m = 600e3
    frequency_hz = 2e9

    tx_power_w = 10
    tx_antenna_gain_dbi = 30
    tx_loss_db = 2

    rx_antenna_gain_dbi = 20
    rx_loss_db = 2

    temperature_k = 290
    bit_rate_bps = 40e6

    bandwidth_hz = 20e6

    # Calculate EIRP
    eirp_dbw = transmitter.eirp_dbw(tx_power_w, tx_antenna_gain_dbi, tx_loss_db)

    # Calculate free-space path loss
    path_loss_db = propagation.free_space_path_loss_db(distance_m, frequency_hz)

    # Calculate received power
    received_power_dbw = receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    )

    # Calculate noise power
    noise_power_dbw = noise.thermal_noise_dbw(temperature_k, bandwidth_hz)

    # Calculate SNR
    snr_db = metrics.snr_db(received_power_dbw, noise_power_dbw)

    # Calculate noise spectral density
    noise_spectral_density_dbw_per_hz = noise.noise_spectral_density_dbw_per_hz(
        temperature_k
    )

    # Calculate C/N0
    cn0_dbhz = metrics.c_over_n0_dbhz(
        received_power_dbw, noise_spectral_density_dbw_per_hz
    )

    # Calculate Eb/N0 from C/N0 and bit rate
    eb_over_n0_db = metrics.eb_over_n0_db(cn0_dbhz, bit_rate_bps)

    # Verify that SNR and Eb/N0 are consistent within a reasonable tolerance.
    assert eb_over_n0_db == pytest.approx(
        snr_db + 10 * math.log10(bandwidth_hz / bit_rate_bps),
        abs=1e-4,
    )


def test_leo_link_margin():
    # Scenario configuration
    distance_m = 600e3
    frequency_hz = 2e9

    tx_power_w = 10
    tx_antenna_gain_dbi = 30
    tx_loss_db = 2

    rx_antenna_gain_dbi = 20
    rx_loss_db = 2

    temperature_k = 290
    bit_rate_bps = 40e6

    required_eb_over_n0_db = 10
    minimum_margin_db = 3

    expected_link_margin_db = 19.9232

    # Calculate EIRP
    eirp_dbw = transmitter.eirp_dbw(tx_power_w, tx_antenna_gain_dbi, tx_loss_db)

    # Calculate free-space path loss
    path_loss_db = propagation.free_space_path_loss_db(distance_m, frequency_hz)

    # Calculate received power
    received_power_dbw = receiver.received_power_dbw(
        eirp_dbw, path_loss_db, rx_antenna_gain_dbi, rx_loss_db
    )

    # Calculate noise spectral density
    noise_spectral_density_dbw_per_hz = noise.noise_spectral_density_dbw_per_hz(
        temperature_k
    )

    # Calculate C/N0
    cn0_dbhz = metrics.c_over_n0_dbhz(
        received_power_dbw, noise_spectral_density_dbw_per_hz
    )

    # Calculate Eb/N0
    eb_over_n0_db = metrics.eb_over_n0_db(cn0_dbhz, bit_rate_bps)

    # Calculate link margin
    link_margin_db = metrics.link_margin_db(eb_over_n0_db, required_eb_over_n0_db)

    # Verify the link margin
    assert link_margin_db == pytest.approx(expected_link_margin_db, abs=1e-4)

    # Verify link feasibility
    assert metrics.meets_link_requirements(
        eb_over_n0_db, required_eb_over_n0_db, minimum_margin_db
    )
