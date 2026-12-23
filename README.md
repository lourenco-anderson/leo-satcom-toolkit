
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
- [x] Unit conversion tests
- [X] Free-space path loss (linaer and db)
- [X] Free-space path loss verification tests

### Planned

- [ ] Link budget analysis
- [ ] Noise and SNR estimation
- [ ] Orbital geometry
- [ ] Doppler shift estimation
- [ ] Digital communication simulations
- [ ] Performance analysis and validation

## Project Structure

```
leo-satcom-toolkit
├── docs            : Documentation
├── src/leo_satcom  : Source files
└── tests           : Test files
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

## Testing and Validation

The toolkit uses pytest to test the developed functions. The tests are designed to verify the correct implementation of these functions. Parametrized tests are used to verify the accuracy of unit conversions.

### Running the tests

```bash
python -m pytest -v
```

### Validation strategy

- **Reference-value testing:** verify that known inputs produce the expected numerical results.
- **Invalid-input testing:** verify how functions handle invalid inputs.
- **Round-trip testing:** verify that converting between linear and decibel scales and back to the original scale using the corresponding inverse operations recovers the initial value within numerical tolerance. This approach alone does not guarantee the correctness of the functions and should be combined with reference-value tests.

## Code Quality

- **Linting:** `ruff check .`
- **Formatting:** `ruff format .`
- **Check formatting without modifying files:** `ruff format --check .`

## Roadmap

1. **Foundations** — Physical constants, unit conversions, and unit testing.

2. **Link Budget** — Free-space path loss, received power, noise, and SNR.

3. **Orbital Geometry** — Satellite altitude, slant range, and elevation angle.

4. **Channel Effects** — Doppler shift and dynamic link conditions.

5. **Communication Performance** — Modulation, BER, and performance analysis.

6. **Integration and Validation** — End-to-end simulation, visualization, and benchmarking.

## References

### Physical Constants

### Analytical Models

### Software Tools

## Author

**Anderson Lourenço de Araujo**

Telecommunications engineer with a PhD in 5G NR physical-layer modeling and experimental validation. Experience comparing 3GPP-based models, MATLAB simulations, and OpenAirInterface (OAI) implementations, investigating discrepancies, and evaluating complexity and energy consumption.
