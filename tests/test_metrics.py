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

C_OVER_N0_LINEAR_SCENARIOS = [
    (1, 1),
    (10, 1),
    (1, 10),
    (1e-10, 1e-20),
    (2e-12, 4e-21),
    (4e-15, 2e-21),
]

C_OVER_N0_DBHZ_SCENARIOS = [
    (0, 0),
    (10, 0),
    (0, 10),
    (-100, -200),
    (-120, -200),
    (-98.0314, -203.9752),
]

EB_OVER_N0_LINEAR_SCENARIOS = [
    (1, 1),
    (10, 1),
    (1, 10),
    (1e10, 1e6),
    (5e8, 1e6),
    (2e6, 4e6),
    (1e9, 10e6),
]

EB_OVER_N0_DB_SCENARIOS = [
    (0, 1),
    (10, 1),
    (0, 10),
    (100, 1e6),
    (90, 10e6),
    (80, 100e6),
    (70, 100e6),
    (105.9438, 40e6),
]


LINK_MARGIN_DB_SCENARIOS = [
    (15, 10),
    (10, 10),
    (7, 10),
    (-5, -10),
    (-10, -5),
    (29.9232, 10),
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


@pytest.mark.parametrize(
    "carrier_power_w, noise_spectral_density_watt_per_hz, expected_c_over_n0_hz",
    [
        (1, 1, 1),
        (10, 1, 10),
        (1, 10, 0.1),
        (1e-10, 1e-20, 1e10),
        (2e-12, 4e-21, 5e8),
        (4e-15, 2e-21, 2e6),
    ],
)
def test_c_over_n0_linear(
    carrier_power_w, noise_spectral_density_watt_per_hz, expected_c_over_n0_hz
):
    assert metrics.c_over_n0_linear(
        carrier_power_w, noise_spectral_density_watt_per_hz
    ) == pytest.approx(expected_c_over_n0_hz, rel=1e-6, abs=0.0)


@pytest.mark.parametrize(
    "carrier_power_dbw, noise_spectral_density_dbw_per_hz, expected_c_over_n0_dbhz",
    [
        (0, 0, 0),
        (10, 0, 10),
        (0, 10, -10),
        (-100, -200, 100),
        (-120, -200, 80),
        (-98.0314, -203.9752, 105.9438),
    ],
)
def test_c_over_n0_db(
    carrier_power_dbw, noise_spectral_density_dbw_per_hz, expected_c_over_n0_dbhz
):
    assert metrics.c_over_n0_dbhz(
        carrier_power_dbw, noise_spectral_density_dbw_per_hz
    ) == pytest.approx(expected_c_over_n0_dbhz, abs=1e-4)


@pytest.mark.parametrize(
    "c_over_n0_hz, bit_rate_bps, expected_eb_over_n0_linear",
    [
        (1, 1, 1),
        (10, 1, 10),
        (1, 10, 0.1),
        (1e10, 1e6, 1e4),
        (5e8, 1e6, 500),
        (2e6, 4e6, 0.5),
        (1e9, 10e6, 100),
    ],
)
def test_eb_over_n0_linear(c_over_n0_hz, bit_rate_bps, expected_eb_over_n0_linear):
    assert metrics.eb_over_n0_linear(c_over_n0_hz, bit_rate_bps) == pytest.approx(
        expected_eb_over_n0_linear, rel=1e-6, abs=0.0
    )


@pytest.mark.parametrize(
    "c_over_n0_dbhz, bit_rate_bps, expected_eb_over_n0_db",
    [
        (0, 1, 0),
        (10, 1, 10),
        (0, 10, -10),
        (100, 1e6, 40),
        (90, 10e6, 20),
        (80, 100e6, 0),
        (70, 100e6, -10),
        (105.9438, 40e6, 29.9232),
    ],
)
def test_eb_over_n0_db(c_over_n0_dbhz, bit_rate_bps, expected_eb_over_n0_db):
    assert metrics.eb_over_n0_db(c_over_n0_dbhz, bit_rate_bps) == pytest.approx(
        expected_eb_over_n0_db, abs=1e-4
    )


@pytest.mark.parametrize(
    "available_metric_db, required_metric_db, expected_link_margin_db",
    [
        (15, 10, 5),
        (10, 10, 0),
        (8, 10, -2),
        (-3, -5, 2),
        (-5, -3, -2),
        (12.5, 10.2, 2.3),
    ],
)
def test_link_margin_db(
    available_metric_db, required_metric_db, expected_link_margin_db
):
    assert metrics.link_margin_db(
        available_metric_db, required_metric_db
    ) == pytest.approx(expected_link_margin_db, abs=1e-4)


@pytest.mark.parametrize(
    "available_metric_db, required_metric_db, minimum_margin_db, expected_result",
    [
        (15, 10, 0, True),
        (10, 10, 0, True),
        (8, 10, 0, False),
        (15, 10, 3, True),
        (15, 10, 5, True),
        (15, 10, 6, False),
        (-3, -5, 2, True),
    ],
)
def test_meets_link_requirements(
    available_metric_db, required_metric_db, minimum_margin_db, expected_result
):
    assert (
        metrics.meets_link_requirements(
            available_metric_db, required_metric_db, minimum_margin_db
        )
        is expected_result
    )


# Invalid input testing


@pytest.mark.parametrize(
    "signal_power_w, noise_power_w",
    [(0, 1), (-1, 1), (1, 0), (1, -1)],
)
def test_snr_linear_invalid_input(signal_power_w, noise_power_w):
    with pytest.raises(ValueError):
        metrics.snr_linear(signal_power_w, noise_power_w)


@pytest.mark.parametrize(
    "carrier_power_w, noise_spectral_density_watt_per_hz",
    [(0, 1e-21), (-1, 1e-21), (1e-10, 0), (1e-10, -1)],
)
def test_c_over_n0_linear_invalid_input(
    carrier_power_w, noise_spectral_density_watt_per_hz
):
    with pytest.raises(ValueError):
        metrics.c_over_n0_linear(carrier_power_w, noise_spectral_density_watt_per_hz)


@pytest.mark.parametrize(
    "c_over_n0_hz, bit_rate_bps",
    [(0, 1e6), (-1, 1e6), (1e10, 0), (1e10, -1)],
)
def test_eb_over_n0_linear_invalid_input(c_over_n0_hz, bit_rate_bps):
    with pytest.raises(ValueError):
        metrics.eb_over_n0_linear(c_over_n0_hz, bit_rate_bps)


@pytest.mark.parametrize(
    "c_over_n0_dbhz, bit_rate_bps",
    [(100, 0), (100, -1)],
)
def test_eb_over_n0_db_invalid_input(c_over_n0_dbhz, bit_rate_bps):
    with pytest.raises(ValueError):
        metrics.eb_over_n0_db(c_over_n0_dbhz, bit_rate_bps)


@pytest.mark.parametrize(
    "available_metric_db, required_metric_db, minimum_margin_db",
    [
        (15, 10, -1),
        (15, 10, -3),
        (-5, -10, -1),
    ],
)
def test_meets_link_requirements_invalid_input(
    available_metric_db,
    required_metric_db,
    minimum_margin_db,
):
    with pytest.raises(ValueError):
        metrics.meets_link_requirements(
            available_metric_db,
            required_metric_db,
            minimum_margin_db,
        )


# Mathemmatical property testing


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


@pytest.mark.parametrize(
    "carrier_power_w, noise_spectral_density_watt_per_hz", C_OVER_N0_LINEAR_SCENARIOS
)
def test_double_carrier_power_linear(
    carrier_power_w, noise_spectral_density_watt_per_hz
):
    initial_c_over_n0_linear = metrics.c_over_n0_linear(
        carrier_power_w, noise_spectral_density_watt_per_hz
    )

    new_c_over_n0_linear = metrics.c_over_n0_linear(
        2 * carrier_power_w, noise_spectral_density_watt_per_hz
    )

    assert new_c_over_n0_linear == pytest.approx(
        2 * initial_c_over_n0_linear, rel=1e-6, abs=0.0
    )


@pytest.mark.parametrize(
    "carrier_power_dbw, noise_spectral_density_dbw_per_hz", C_OVER_N0_DBHZ_SCENARIOS
)
def test_double_carrier_power_db(carrier_power_dbw, noise_spectral_density_dbw_per_hz):
    initial_c_over_n0_dbhz = metrics.c_over_n0_dbhz(
        carrier_power_dbw, noise_spectral_density_dbw_per_hz
    )

    new_c_over_n0_dbhz = metrics.c_over_n0_dbhz(
        carrier_power_dbw + 10 * math.log10(2),
        noise_spectral_density_dbw_per_hz,
    )

    assert new_c_over_n0_dbhz - initial_c_over_n0_dbhz == pytest.approx(
        3.0103, abs=1e-4
    )


@pytest.mark.parametrize(
    "carrier_power_w, noise_spectral_density_watt_per_hz", C_OVER_N0_LINEAR_SCENARIOS
)
def test_double_noise_spectral_density_linear(
    carrier_power_w, noise_spectral_density_watt_per_hz
):
    initial_c_over_n0_linear = metrics.c_over_n0_linear(
        carrier_power_w, noise_spectral_density_watt_per_hz
    )

    new_c_over_n0_linear = metrics.c_over_n0_linear(
        carrier_power_w, 2 * noise_spectral_density_watt_per_hz
    )

    assert new_c_over_n0_linear == pytest.approx(
        0.5 * initial_c_over_n0_linear, rel=1e-6, abs=0.0
    )


@pytest.mark.parametrize(
    "carrier_power_dbw, noise_spectral_density_dbw_per_hz", C_OVER_N0_DBHZ_SCENARIOS
)
def test_double_noise_spectral_density_db(
    carrier_power_dbw, noise_spectral_density_dbw_per_hz
):
    initial_c_over_n0_dbhz = metrics.c_over_n0_dbhz(
        carrier_power_dbw, noise_spectral_density_dbw_per_hz
    )

    new_c_over_n0_dbhz = metrics.c_over_n0_dbhz(
        carrier_power_dbw,
        noise_spectral_density_dbw_per_hz + 10 * math.log10(2),
    )

    assert new_c_over_n0_dbhz - initial_c_over_n0_dbhz == pytest.approx(
        -3.0103, abs=1e-4
    )


@pytest.mark.parametrize(
    "carrier_power_w, noise_spectral_density_watt_per_hz", C_OVER_N0_LINEAR_SCENARIOS
)
@pytest.mark.parametrize(
    "factor",
    [0.1, 2, 10],
)
def test_c_over_n0_scaling_property_linear(
    carrier_power_w, noise_spectral_density_watt_per_hz, factor
):
    initial_c_over_n0_linear = metrics.c_over_n0_linear(
        carrier_power_w, noise_spectral_density_watt_per_hz
    )

    new_c_over_n0_linear = metrics.c_over_n0_linear(
        factor * carrier_power_w, factor * noise_spectral_density_watt_per_hz
    )

    assert new_c_over_n0_linear == pytest.approx(
        initial_c_over_n0_linear, rel=1e-6, abs=0.0
    )


@pytest.mark.parametrize(
    "carrier_power_w, noise_spectral_density_watt_per_hz", C_OVER_N0_LINEAR_SCENARIOS
)
def test_c_over_n0_consistency_between_linear_and_db(
    carrier_power_w, noise_spectral_density_watt_per_hz
):
    c_over_n0_linear = metrics.c_over_n0_linear(
        carrier_power_w, noise_spectral_density_watt_per_hz
    )

    c_over_n0_dbhz = metrics.c_over_n0_dbhz(
        units.watt_to_dbw(carrier_power_w),
        units.watt_to_dbw(noise_spectral_density_watt_per_hz),
    )

    assert c_over_n0_dbhz == pytest.approx(
        units.linear_to_db(c_over_n0_linear), abs=1e-6
    )


@pytest.mark.parametrize(
    "carrier_power_dbw, noise_spectral_density_dbw_per_hz",
    C_OVER_N0_DBHZ_SCENARIOS,
)
def test_c_over_n0_consistency_between_db_and_linear(
    carrier_power_dbw,
    noise_spectral_density_dbw_per_hz,
):
    c_over_n0_dbhz = metrics.c_over_n0_dbhz(
        carrier_power_dbw,
        noise_spectral_density_dbw_per_hz,
    )

    c_over_n0_linear = metrics.c_over_n0_linear(
        units.dbw_to_watt(carrier_power_dbw),
        units.db_to_linear(noise_spectral_density_dbw_per_hz),
    )

    assert c_over_n0_linear == pytest.approx(
        units.db_to_linear(c_over_n0_dbhz),
        rel=1e-6,
        abs=0.0,
    )


@pytest.mark.parametrize(
    "c_over_n0_hz, bit_rate_bps",
    EB_OVER_N0_LINEAR_SCENARIOS,
)
def test_double_carrier_power_eb_over_n0_linear(c_over_n0_hz, bit_rate_bps):
    initial_eb_over_n0_linear = metrics.eb_over_n0_linear(
        c_over_n0_hz,
        bit_rate_bps,
    )

    new_eb_over_n0_linear = metrics.eb_over_n0_linear(2 * c_over_n0_hz, bit_rate_bps)

    assert new_eb_over_n0_linear == pytest.approx(
        2 * initial_eb_over_n0_linear, rel=1e-6, abs=0.0
    )


@pytest.mark.parametrize(
    "c_over_n0_dbhz, bit_rate_bps",
    EB_OVER_N0_DB_SCENARIOS,
)
def test_double_carrier_power_eb_over_n0_db(c_over_n0_dbhz, bit_rate_bps):
    initial_eb_over_n0_db = metrics.eb_over_n0_db(
        c_over_n0_dbhz,
        bit_rate_bps,
    )

    new_eb_over_n0_db = metrics.eb_over_n0_db(
        c_over_n0_dbhz + 10 * math.log10(2), bit_rate_bps
    )

    assert new_eb_over_n0_db - initial_eb_over_n0_db == pytest.approx(3.0103, abs=1e-4)


@pytest.mark.parametrize(
    "c_over_n0_hz, bit_rate_bps",
    EB_OVER_N0_LINEAR_SCENARIOS,
)
def test_double_bit_rate_eb_over_n0_linear(c_over_n0_hz, bit_rate_bps):
    initial_eb_over_n0_linear = metrics.eb_over_n0_linear(
        c_over_n0_hz,
        bit_rate_bps,
    )

    new_eb_over_n0_linear = metrics.eb_over_n0_linear(c_over_n0_hz, 2 * bit_rate_bps)

    assert new_eb_over_n0_linear == pytest.approx(
        0.5 * initial_eb_over_n0_linear, rel=1e-6, abs=0.0
    )


@pytest.mark.parametrize(
    "c_over_n0_dbhz, bit_rate_bps",
    EB_OVER_N0_DB_SCENARIOS,
)
def test_double_bit_rate_eb_over_n0_db(c_over_n0_dbhz, bit_rate_bps):
    initial_eb_over_n0_db = metrics.eb_over_n0_db(
        c_over_n0_dbhz,
        bit_rate_bps,
    )

    new_eb_over_n0_db = metrics.eb_over_n0_db(c_over_n0_dbhz, 2 * bit_rate_bps)

    assert new_eb_over_n0_db - initial_eb_over_n0_db == pytest.approx(-3.0103, abs=1e-4)


@pytest.mark.parametrize(
    "c_over_n0_hz, bit_rate_bps",
    EB_OVER_N0_LINEAR_SCENARIOS,
)
@pytest.mark.parametrize(
    "factor",
    [0.1, 2, 10],
)
def test_eb_over_n0_scaling_property_linear(c_over_n0_hz, bit_rate_bps, factor):
    initial_eb_over_n0_linear = metrics.eb_over_n0_linear(
        c_over_n0_hz,
        bit_rate_bps,
    )

    new_eb_over_n0_linear = metrics.eb_over_n0_linear(
        factor * c_over_n0_hz, factor * bit_rate_bps
    )

    assert new_eb_over_n0_linear == pytest.approx(
        initial_eb_over_n0_linear, rel=1e-6, abs=0.0
    )


@pytest.mark.parametrize(
    "c_over_n0_dbhz, bit_rate_bps",
    EB_OVER_N0_DB_SCENARIOS,
)
@pytest.mark.parametrize(
    "factor",
    [0.1, 2, 10],
)
def test_eb_over_n0_scaling_property_db(c_over_n0_dbhz, bit_rate_bps, factor):
    initial_eb_over_n0_db = metrics.eb_over_n0_db(
        c_over_n0_dbhz,
        bit_rate_bps,
    )

    new_eb_over_n0_db = metrics.eb_over_n0_db(
        c_over_n0_dbhz + 10 * math.log10(factor), bit_rate_bps * factor
    )

    assert new_eb_over_n0_db == pytest.approx(initial_eb_over_n0_db, abs=1e-4)


@pytest.mark.parametrize(
    "c_over_n0_hz, bit_rate_bps",
    EB_OVER_N0_LINEAR_SCENARIOS,
)
def test_eb_over_n0_consistency_between_linear_and_db(c_over_n0_hz, bit_rate_bps):
    eb_over_n0_linear = metrics.eb_over_n0_linear(c_over_n0_hz, bit_rate_bps)

    eb_over_n0_db = metrics.eb_over_n0_db(
        units.linear_to_db(c_over_n0_hz),
        bit_rate_bps,
    )

    assert eb_over_n0_db == pytest.approx(
        units.linear_to_db(eb_over_n0_linear), abs=1e-6
    )


@pytest.mark.parametrize(
    "c_over_n0_dbhz, bit_rate_bps",
    EB_OVER_N0_DB_SCENARIOS,
)
def test_eb_over_n0_consistency_between_db_and_linear(c_over_n0_dbhz, bit_rate_bps):
    eb_over_n0_db = metrics.eb_over_n0_db(c_over_n0_dbhz, bit_rate_bps)

    eb_over_n0_linear = metrics.eb_over_n0_linear(
        units.db_to_linear(c_over_n0_dbhz),
        bit_rate_bps,
    )

    assert eb_over_n0_linear == pytest.approx(
        units.db_to_linear(eb_over_n0_db), rel=1e-6, abs=0.0
    )


@pytest.mark.parametrize(
    "available_metric_db, required_metric_db",
    LINK_MARGIN_DB_SCENARIOS,
)
def test_augment_available_metric_link_margin_db(
    available_metric_db, required_metric_db
):
    delta = 3
    initial_link_margin_db = metrics.link_margin_db(
        available_metric_db, required_metric_db
    )

    new_link_margin_db = metrics.link_margin_db(
        available_metric_db + delta, required_metric_db
    )

    assert new_link_margin_db == pytest.approx(initial_link_margin_db + delta, abs=1e-4)


@pytest.mark.parametrize(
    "available_metric_db, required_metric_db",
    LINK_MARGIN_DB_SCENARIOS,
)
def test_augment_required_metric_link_margin_db(
    available_metric_db, required_metric_db
):
    delta = 5
    initial_link_margin_db = metrics.link_margin_db(
        available_metric_db, required_metric_db
    )

    new_link_margin_db = metrics.link_margin_db(
        available_metric_db, required_metric_db + delta
    )

    assert new_link_margin_db == pytest.approx(initial_link_margin_db - delta, abs=1e-4)


@pytest.mark.parametrize(
    "available_metric_db, required_metric_db",
    LINK_MARGIN_DB_SCENARIOS,
)
def test_augment_both_metrics_link_margin_db(available_metric_db, required_metric_db):
    delta = 2
    initial_link_margin_db = metrics.link_margin_db(
        available_metric_db, required_metric_db
    )

    new_link_margin_db = metrics.link_margin_db(
        available_metric_db + delta, required_metric_db + delta
    )

    assert new_link_margin_db == pytest.approx(initial_link_margin_db, abs=1e-4)


@pytest.mark.parametrize(
    "available_metric_db, required_metric_db",
    LINK_MARGIN_DB_SCENARIOS,
)
def test_equality_of_metrics_link_margin_db(available_metric_db, required_metric_db):
    initial_link_margin_db = metrics.link_margin_db(
        available_metric_db, available_metric_db
    )

    assert initial_link_margin_db == pytest.approx(0.0, abs=1e-4)


@pytest.mark.parametrize(
    "available_metric_db, required_metric_db, minimum_margin_db, expected_result",
    [
        (12.999999, 10.0, 3, False),
        (13.0, 10.0, 3, True),
        (13.000001, 10.0, 3, True),
    ],
)
def test_meets_link_requirements_boundary_conditions(
    available_metric_db, required_metric_db, minimum_margin_db, expected_result
):
    result = metrics.meets_link_requirements(
        available_metric_db, required_metric_db, minimum_margin_db
    )

    assert result is expected_result


# Default parameter testing


@pytest.mark.parametrize(
    "available_metric_db, required_metric_db",
    LINK_MARGIN_DB_SCENARIOS,
)
def test_meets_link_requirements_default_parameter(
    available_metric_db, required_metric_db
):
    initial_result = metrics.meets_link_requirements(
        available_metric_db, required_metric_db
    )

    new_result = metrics.meets_link_requirements(
        available_metric_db, required_metric_db, minimum_margin_db=0
    )

    assert new_result is initial_result
