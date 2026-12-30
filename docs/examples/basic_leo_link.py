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
