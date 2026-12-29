import math

import pytest

from leo_satcom.common import units
from leo_satcom.linkbudget import metrics

SNR_LINEAR_SCENARIOS = [
    (1, 1),
    (10, 1),
    (1, 10),
    (1e-10, 1e-13),
    (2e-12, 4e-12),
    (4e-15, 2e-15),
]

SNR_DB_SCENARIOS = [
    (0, 0),
    (10, 0),
    (0, 10),
    (-100, -130),
    (-120, -110),
    (-98.0314, -130.9649),
]
# Reference-value testing


@pytest.mark.parametrize(
    "signal_power_w, noise_power_w, expected_snr_linear",
    [
        (1, 1, 1),
        (10, 1, 10),
        (1, 10, 0.1),
        (1e-10, 1e-13, 1000),
        (2e-12, 4e-12, 0.5),
        (4e-15, 2e-15, 2),
    ],
)
def test_snr_linear(signal_power_w, noise_power_w, expected_snr_linear):
    assert metrics.snr_linear(signal_power_w, noise_power_w) == pytest.approx(
        expected_snr_linear, rel=1e-6, abs=0.0
    )


@pytest.mark.parametrize(
    "signal_power_dbw, noise_power_dbw, expected_snr_db",
    [
        (0, 0, 0),
        (10, 0, 10),
        (0, 10, -10),
        (-100, -130, 30),
        (-120, -110, -10),
        (-98.0314, -130.9649, 32.9335),
    ],
)
def test_snr_db(signal_power_dbw, noise_power_dbw, expected_snr_db):
    assert metrics.snr_db(signal_power_dbw, noise_power_dbw) == pytest.approx(
        expected_snr_db, abs=1e-4
    )


# Invalid input testing


@pytest.mark.parametrize(
    "signal_power_w, noise_power_w",
    [(0, 1), (-1, 1), (1, 0), (1, -1)],
)
def test_snr_linear_invalid_input(signal_power_w, noise_power_w):
    with pytest.raises(ValueError):
        metrics.snr_linear(signal_power_w, noise_power_w)


# Mathemmatical poroperty testing


@pytest.mark.parametrize("signal_power_w, noise_power_w", SNR_LINEAR_SCENARIOS)
def test_double_signal_power_linear(signal_power_w, noise_power_w):
    initial_snr_linear = metrics.snr_linear(signal_power_w, noise_power_w)

    new_snr_linear = metrics.snr_linear(2 * signal_power_w, noise_power_w)

    assert new_snr_linear == pytest.approx(2 * initial_snr_linear, rel=1e-6, abs=0.0)


@pytest.mark.parametrize(
    "signal_power_dbw, noise_power_dbw",
    SNR_DB_SCENARIOS,
)
def test_double_signal_power_db(signal_power_dbw, noise_power_dbw):
    initial_snr_db = metrics.snr_db(signal_power_dbw, noise_power_dbw)

    new_snr_db = metrics.snr_db(
        signal_power_dbw + 10 * math.log10(2),
        noise_power_dbw,
    )

    assert new_snr_db - initial_snr_db == pytest.approx(3.0103, abs=1e-4)


@pytest.mark.parametrize("signal_power_w, noise_power_w", SNR_LINEAR_SCENARIOS)
def test_double_noise_power_linear(signal_power_w, noise_power_w):
    initial_snr_linear = metrics.snr_linear(signal_power_w, noise_power_w)

    new_snr_linear = metrics.snr_linear(signal_power_w, 2 * noise_power_w)

    assert new_snr_linear == pytest.approx(0.5 * initial_snr_linear, rel=1e-6, abs=0.0)


@pytest.mark.parametrize(
    "signal_power_dbw, noise_power_dbw",
    SNR_DB_SCENARIOS,
)
def test_double_noise_power_db(signal_power_dbw, noise_power_dbw):
    initial_snr_db = metrics.snr_db(signal_power_dbw, noise_power_dbw)

    new_snr_db = metrics.snr_db(
        signal_power_dbw,
        noise_power_dbw + 10 * math.log10(2),
    )

    assert new_snr_db - initial_snr_db == pytest.approx(-3.0103, abs=1e-4)


@pytest.mark.parametrize("signal_power_w, noise_power_w", SNR_LINEAR_SCENARIOS)
@pytest.mark.parametrize(
    "factor",
    [0.1, 2, 10],
)
def test_scaling_property_linear(signal_power_w, noise_power_w, factor):
    initial_snr_linear = metrics.snr_linear(signal_power_w, noise_power_w)

    new_snr_linear = metrics.snr_linear(factor * signal_power_w, factor * noise_power_w)

    assert new_snr_linear == pytest.approx(initial_snr_linear, rel=1e-6, abs=0.0)


@pytest.mark.parametrize("signal_power_w, noise_power_w", SNR_LINEAR_SCENARIOS)
def test_consistency_between_linear_and_db(signal_power_w, noise_power_w):
    snr_linear = metrics.snr_linear(signal_power_w, noise_power_w)
    snr_db = metrics.snr_db(
        units.watt_to_dbw(signal_power_w), units.watt_to_dbw(noise_power_w)
    )

    assert snr_db == pytest.approx(units.linear_to_db(snr_linear), abs=1e-6)


@pytest.mark.parametrize("signal_power_dbw, noise_power_dbw", SNR_DB_SCENARIOS)
def test_consistency_between_db_and_linear(signal_power_dbw, noise_power_dbw):
    snr_db = metrics.snr_db(signal_power_dbw, noise_power_dbw)
    snr_linear = metrics.snr_linear(
        units.dbw_to_watt(signal_power_dbw), units.dbw_to_watt(noise_power_dbw)
    )

    assert snr_linear == pytest.approx(units.db_to_linear(snr_db), rel=1e-6, abs=0.0)


@pytest.mark.parametrize("signal_power_w, noise_power_w", SNR_LINEAR_SCENARIOS)
def test_signal_noise_equality_property_linear(signal_power_w, noise_power_w):
    snr_linear = metrics.snr_linear(signal_power_w, signal_power_w)

    assert snr_linear == pytest.approx(1.0, rel=1e-6, abs=0.0)


@pytest.mark.parametrize("signal_power_dbw, noise_power_dbw", SNR_DB_SCENARIOS)
def test_signal_noise_equality_property_db(signal_power_dbw, noise_power_dbw):
    snr_db = metrics.snr_db(signal_power_dbw, signal_power_dbw)

    assert snr_db == pytest.approx(0.0, abs=1e-4)
