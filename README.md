
# LEO SATCOM Toolkit

## Overview

This project is a Python-based toolkit for satellite communications. It focuses on low Earth orbit (LEO) satellites, with the goal of providing tools to analyse satellite communication links.

## Objectives

- Evaluate the feasibility of a satellite link.
- Estimate losses and link performance.
- Analyse different orbital scenarios.
- Evaluate the impact of Doppler shift and noise.


## Features

### Implemented

- [x] Physical constants
- [x] Power and decibel unit conversions
- [x] Free-space path loss (linear and dB)
- [x] Equivalent isotropic radiated power (EIRP)
- [x] Received power estimation
- [x] Thermal noise power estimation
- [x] Noise power spectral density
- [x] Unit and integration testing
- [X] Signal-to-noise ratio (SNR)
- [X] Carrier-to-noise density ratio (C/N0)
- [X] Energy per bit to noise density ratio (Eb/N0)

### Planned

- [ ] Link margin analysis
- [ ] Integrated link budget analysis
- [ ] Orbital geometry
- [ ] Doppler shift estimation
- [ ] Digital communication simulations
- [ ] Performance analysis and validation


## Project Structure

```
leo-satcom-toolkit/
├── .github/
│   └── workflows/             # Continuous integration
├── docs/                      # Technical documentation
│   └── examples/
│       └── basic_leo_link.py  # Basic example
├── src/
│   └── leo_satcom/
│       ├── common/
│       │   ├── constants.py    # Physical constants
│       │   └── units.py        # Unit conversions
│       ├── linkbudget/
│       │   ├── propagation.py  # Propagation losses
│       │   ├── transmitter.py  # Transmitter and EIRP
│       │   ├── receiver.py     # Received power
│       │   └── noise.py        # Thermal noise models
│       └── geometry/           # Orbital geometry
├── tests/                     # Unit and integration tests
├── pyproject.toml             # Project configuration
└── README.md
```


## Requirements

- Python >= 3.10
- Git

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/lourenco-anderson/leo-satcom-toolkit.git
cd leo-satcom-toolkit
```

### 2. Create the virtual environment

```bash
python3 -m venv .venv --prompt leo-satcom
```

### 3. Activate the virtual environment

Activate the Python virtual environment and verify that the correct interpreter is being used.

```bash
source .venv/bin/activate
which python
```

### 4. Install the project

Install the project in editable mode with the development dependencies:

```bash
python -m pip install -e ".[dev]"
```

## Quick Start

### Exemple 1
To convert 2 watts to dBm, the toolkit can be used as follows:

```python
from leo_satcom.common.units import watt_to_dbm

power_w = 2  # watts
power_dbm = watt_to_dbm(power_w)
print(f"The power of {power_w} watts is equal to {power_dbm} dBm")
```

The expected output is:

```
The power of 2 watts is equal to 33.01029995663981 dBm
```

### Example 2 — Basic LEO satellite link

Consider a satellite communication link operating at 2 GHz with
a slant range of 600 km.

```python
from leo_satcom.linkbudget import metrics, noise, propagation, receiver, transmitter

# Link configuration
distance_m = 600e3
frequency_hz = 2e9
bit_rate_bps = 40e6

# Transmitter configuration
tx_power_w = 10
tx_antenna_gain_dbi = 30
tx_loss_db = 2

# Receiver configuration
rx_antenna_gain_dbi = 20
rx_loss_db = 2

# Noise configuration
temperature_k = 290
bandwidth_hz = 20e6


# Calculate EIRP
eirp_dbw = transmitter.eirp_dbw(
    tx_power_w,
    tx_antenna_gain_dbi,
    tx_loss_db,
)

# Calculate free-space path loss
fspl_db = propagation.free_space_path_loss_db(
    distance_m,
    frequency_hz,
)

# Calculate received power
received_power_dbw = receiver.received_power_dbw(
    eirp_dbw,
    fspl_db,
    rx_antenna_gain_dbi,
    rx_loss_db,
)

# Calculate noise spectral density
noise_spectral_density_dbw_per_hz = noise.noise_spectral_density_dbw_per_hz(
    temperature_k
)

# Calculate thermal noise power
noise_dbw = noise.thermal_noise_dbw(
    temperature_k,
    bandwidth_hz,
)

# Calculate carrier-to-noise density ratio
cn0_dbhz = metrics.c_over_n0_dbhz(received_power_dbw, noise_spectral_density_dbw_per_hz)

# Calculate signal-to-noise ratio
snr_db = metrics.snr_db(received_power_dbw, noise_dbw)

# Calculate energy per bit to noise density ratio (Eb/N0)
eb_over_n0_db = metrics.eb_over_n0_db(cn0_dbhz, bit_rate_bps)

# Display results
print(f"EIRP: {eirp_dbw:.2f} dBW")
print(f"Free-space path loss: {fspl_db:.2f} dB")
print(f"Received power: {received_power_dbw:.2f} dBW")
print(f"Thermal noise power: {noise_dbw:.2f} dBW")
print(f"Noise spectral density: {noise_spectral_density_dbw_per_hz:.2f} dBW/Hz")
print(f"Carrier-to-noise ratio: {cn0_dbhz:.2f} dBHz")
print(f"Signal-to-noise ratio: {snr_db:.2f} dB")
print(f"Energy per bit to noise density ratio (Eb/N0): {eb_over_n0_db:.2f} dB")
```


Expected output:

```
EIRP: 38.00 dBW
Free-space path loss: 154.03 dB
Received power: -98.03 dBW
Thermal noise power: -130.96 dBW
```



## Testing and Validation

The toolkit uses pytest to verify the numerical accuracy,
robustness, mathematical consistency, and interoperability
of its implemented models.

### Running the tests

```bash
python -m pytest -v
```

### Validation strategy

- **Reference-value testing:** verify that known inputs
  produce the expected numerical results.

- **Invalid-input testing:** verify that functions correctly
  reject inputs outside their defined domain.

- **Round-trip testing:** verify the consistency of inverse
  operations within numerical tolerance.

- **Mathematical property testing:** verify fundamental
  mathematical and physical relationships, such as the
  dependence of propagation losses on distance and frequency.

- **Integration testing:** verify the interoperability of
  independently developed modules and the numerical accuracy
  of integrated satellite communication scenarios.

- **Regression testing:** execute the complete test suite
  after introducing new features or modifying existing models.


## Code Quality

- **Linting:** `ruff check .`
- **Formatting:** `ruff format .`
- **Check formatting without modifying files:** `ruff format --check .`

## Model Assumptions and Limitations

The current implementation relies on simplified analytical
models for satellite communication links.

- Free-space propagation and line-of-sight conditions.
- Far-field antenna operation.
- Fixed antenna gains and transmission/reception losses.
- Static transmitter and receiver configurations.
- Equivalent system noise temperature provided as an input.
- White thermal noise over the equivalent noise bandwidth.
- No atmospheric attenuation, rain fading, or polarization
  mismatch.
- No interference, orbital dynamics, or Doppler compensation
  at this stage.
- Scalar calculations using SI units.

## Roadmap

1. **Foundations** — Physical constants, unit conversions, and unit testing.

2. **Link Budget** — Free-space path loss, received power, noise, and SNR.

3. **Orbital Geometry** — Satellite altitude, slant range, and elevation angle.

4. **Channel Effects** — Doppler shift and dynamic link conditions.

5. **Communication Performance** — Modulation, BER, and performance analysis.

6. **Integration and Validation** — End-to-end simulation, visualization, and benchmarking.

## References

### Physical Constants
BIPM — The International System of Units (SI Brochure)

### Propagation
ITU-R P.525 — Calculation of free-space attenuation

### Analytical Models
Friis transmission equation

### Satellite Communications
Satellite Communications Systems, Maral et al.

### Software Tools
Python, pytest, Ruff

## Author

**Anderson Lourenço de Araujo**

Telecommunications engineer with a PhD in 5G NR physical-layer modeling and experimental validation. Experience comparing 3GPP-based models, MATLAB simulations, and OpenAirInterface (OAI) implementations, investigating discrepancies, and evaluating complexity and energy consumption.
