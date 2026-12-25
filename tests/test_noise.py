import math

import pytest

from leo_satcom.linkbudget import noise

NOISE_SCENARIOS = [
    (290, 1),
    (290, 1e3),
    (290, 1e6),
    (290, 20e6),
    (580, 1e6),
    (100, 1e6),
    (500, 10e6),
]

TEMPERATURE_SCENARIOS = [100, 290, 500, 580]

BANDWIDTH_SUM_SCENARIOS = [
    (290, 1, 1),
    (290, 1e3, 5e3),
    (290, 1e6, 2e6),
    (290, 20e6, 15e6),
    (580, 1e6, 4e3),
    (100, 1e6, 10e6),
    (500, 10e6, 1e6),
]


# Reference-value testing


@pytest.mark.parametrize(
    "temperature_k, expected_noise_spectral_density_watt_per_hz",
    [
        (100, 1.380649e-21),
        (290, 4.0038821e-21),
        (580, 8.0077642e-21),
    ],
)
def test_noise_spectral_density_watt_per_hz(
    temperature_k, expected_noise_spectral_density_watt_per_hz
):
    assert noise.noise_spectral_density_watt_per_hz(temperature_k) == pytest.approx(
        expected_noise_spectral_density_watt_per_hz, rel=1e-6, abs=0.0
    )


@pytest.mark.parametrize(
    "temperature_k, expected_noise_spectral_density_dbw_per_hz",
    [
        (100, -208.59917),
        (290, -203.97519),
        (580, -200.96489),
    ],
)
def test_noise_spectral_density_dbw_per_hz(
    temperature_k, expected_noise_spectral_density_dbw_per_hz
):
    assert noise.noise_spectral_density_dbw_per_hz(temperature_k) == pytest.approx(
        expected_noise_spectral_density_dbw_per_hz, abs=1e-4
    )


@pytest.mark.parametrize(
    "temperature_k, bandwidth_hz, expected_noise_watt",
    [
        (290, 1, 4.0038821e-21),
        (290, 1e3, 4.0038821e-18),
        (290, 1e6, 4.0038821e-15),
        (290, 20e6, 8.0077642e-14),
        (580, 1e6, 8.0077642e-15),
        (100, 1e6, 1.380649e-15),
        (500, 10e6, 6.903245e-14),
    ],
)
def test_thermal_noise_watt(temperature_k, bandwidth_hz, expected_noise_watt):
    assert noise.thermal_noise_watt(temperature_k, bandwidth_hz) == pytest.approx(
        expected_noise_watt, rel=1e-6, abs=0.0
    )


@pytest.mark.parametrize(
    "temperature_k, bandwidth_hz, expected_noise_dbw",
    [
        (290, 1, -203.97519),
        (290, 1e3, -173.97519),
        (290, 1e6, -143.97519),
        (290, 20e6, -130.96489),
        (580, 1e6, -140.96489),
        (100, 1e6, -148.59917),
        (500, 10e6, -131.60947),
    ],
)
def test_thermal_noise_dbw(temperature_k, bandwidth_hz, expected_noise_dbw):
    assert noise.thermal_noise_dbw(temperature_k, bandwidth_hz) == pytest.approx(
        expected_noise_dbw, abs=1e-4
    )


# Invalid-input testing


@pytest.mark.parametrize("temperature_k", [0, -1, -290])
@pytest.mark.parametrize(
    "spectral_noise_function",
    [
        noise.noise_spectral_density_watt_per_hz,
        noise.noise_spectral_density_dbw_per_hz,
    ],
)
def test_noise_spectral_density_invalid_input(temperature_k, spectral_noise_function):
    with pytest.raises(ValueError):
        spectral_noise_function(temperature_k)


@pytest.mark.parametrize(
    "temperature_k, bandwidth_hz",
    [
        (0, 1e6),
        (-1, 1e6),
        (290, 0),
        (290, -1),
    ],
)
@pytest.mark.parametrize(
    "thermal_noise_function",
    [noise.thermal_noise_watt, noise.thermal_noise_dbw],
)
def test_thermal_noise_invalid_input(
    temperature_k, bandwidth_hz, thermal_noise_function
):
    with pytest.raises(ValueError):
        thermal_noise_function(temperature_k, bandwidth_hz)


# Mathematical property testing


@pytest.mark.parametrize("temperature_k, bandwidth_hz", NOISE_SCENARIOS)
def test_double_temperature_property_watt(temperature_k, bandwidth_hz):
    initial_noise = noise.thermal_noise_watt(temperature_k, bandwidth_hz)
    new_noise = noise.thermal_noise_watt(2 * temperature_k, bandwidth_hz)

    assert new_noise == pytest.approx(2 * initial_noise, rel=1e-6, abs=0.0)


@pytest.mark.parametrize("temperature_k, bandwidth_hz", NOISE_SCENARIOS)
def test_double_temperature_property_dbw(temperature_k, bandwidth_hz):
    initial_noise = noise.thermal_noise_dbw(temperature_k, bandwidth_hz)
    new_noise = noise.thermal_noise_dbw(2 * temperature_k, bandwidth_hz)

    assert new_noise - initial_noise == pytest.approx(3.0103, abs=1e-4)


@pytest.mark.parametrize("temperature_k, bandwidth_hz", NOISE_SCENARIOS)
def test_double_bandwidth_property_watt(temperature_k, bandwidth_hz):
    initial_noise = noise.thermal_noise_watt(temperature_k, bandwidth_hz)
    new_noise = noise.thermal_noise_watt(temperature_k, 2 * bandwidth_hz)

    assert new_noise == pytest.approx(2 * initial_noise, rel=1e-6, abs=0.0)


@pytest.mark.parametrize("temperature_k, bandwidth_hz", NOISE_SCENARIOS)
def test_double_bandwidth_property_dbw(temperature_k, bandwidth_hz):
    initial_noise = noise.thermal_noise_dbw(temperature_k, bandwidth_hz)
    new_noise = noise.thermal_noise_dbw(temperature_k, 2 * bandwidth_hz)

    assert new_noise - initial_noise == pytest.approx(3.0103, abs=1e-4)


@pytest.mark.parametrize("temperature_k, bandwidth_hz", NOISE_SCENARIOS)
def test_ten_times_bandwidth_property_dbw(temperature_k, bandwidth_hz):
    initial_noise = noise.thermal_noise_dbw(temperature_k, bandwidth_hz)
    new_noise = noise.thermal_noise_dbw(temperature_k, 10 * bandwidth_hz)

    assert new_noise - initial_noise == pytest.approx(10.0, abs=1e-4)


@pytest.mark.parametrize("temperature_k", TEMPERATURE_SCENARIOS)
def test_spectral_density_power_consistency_watt(temperature_k):
    thermal_noise = noise.thermal_noise_watt(temperature_k, 1)
    spectral_density = noise.noise_spectral_density_watt_per_hz(temperature_k)

    assert thermal_noise == pytest.approx(spectral_density, rel=1e-6, abs=0.0)


@pytest.mark.parametrize("temperature_k", TEMPERATURE_SCENARIOS)
def test_spectral_density_power_consistency_dbw(temperature_k):
    thermal_noise = noise.thermal_noise_dbw(temperature_k, 1)
    spectral_density = noise.noise_spectral_density_dbw_per_hz(temperature_k)

    assert thermal_noise == pytest.approx(spectral_density, abs=1e-4)


@pytest.mark.parametrize(
    "temperature_k, bandwidth_hz_1, bandwidth_hz_2",
    BANDWIDTH_SUM_SCENARIOS,
)
def test_linear_sum_property_watt(temperature_k, bandwidth_hz_1, bandwidth_hz_2):
    thermal_noise_1 = noise.thermal_noise_watt(temperature_k, bandwidth_hz_1)
    thermal_noise_2 = noise.thermal_noise_watt(temperature_k, bandwidth_hz_2)

    combined_thermal_noise = noise.thermal_noise_watt(
        temperature_k, bandwidth_hz_1 + bandwidth_hz_2
    )

    assert combined_thermal_noise == pytest.approx(
        thermal_noise_1 + thermal_noise_2, rel=1e-6, abs=0.0
    )


@pytest.mark.parametrize(
    "temperature_k, bandwidth_hz_1, bandwidth_hz_2",
    BANDWIDTH_SUM_SCENARIOS,
)
def test_noise_power_additivity_dbw(temperature_k, bandwidth_hz_1, bandwidth_hz_2):
    thermal_noise_1 = noise.thermal_noise_dbw(temperature_k, bandwidth_hz_1)
    thermal_noise_2 = noise.thermal_noise_dbw(temperature_k, bandwidth_hz_2)

    combined_thermal_noise = noise.thermal_noise_dbw(
        temperature_k, bandwidth_hz_1 + bandwidth_hz_2
    )

    expected_combined_noise = 10 * math.log10(
        10 ** (thermal_noise_1 / 10) + 10 ** (thermal_noise_2 / 10)
    )

    assert combined_thermal_noise == pytest.approx(expected_combined_noise, abs=1e-4)
