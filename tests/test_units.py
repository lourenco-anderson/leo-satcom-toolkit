import pytest

from leo_satcom.common import units


# linear_to_db
@pytest.mark.parametrize(
    "linear_ratio, expected_db",
    [(0.1, -10), (2, 3.0103)],
)
def test_linear_to_db(linear_ratio, expected_db):
    assert units.linear_to_db(linear_ratio) == pytest.approx(expected_db, abs=1e-6)


@pytest.mark.parametrize("invalid_ratio", [0.0, -1.0, -100.0])
def test_linear_to_db_invalid_input(invalid_ratio):
    with pytest.raises(ValueError):
        units.linear_to_db(invalid_ratio)


@pytest.mark.parametrize("value", [0.001, 0.1, 1.0, 10.0, 100.0])
def test_linear_db_roundtrip(value):
    result = units.db_to_linear(units.linear_to_db(value))
    assert result == pytest.approx(value, abs=1e-6)


# db_to_linear
@pytest.mark.parametrize(
    "db_ratio, expected_linear_ratio",
    [(-20, 0.01), (20, 100)],
)
def test_db_to_linear(db_ratio, expected_linear_ratio):
    assert units.db_to_linear(db_ratio) == pytest.approx(
        expected_linear_ratio, rel=1e-9
    )


@pytest.mark.parametrize("value", [-20, -10, 0, 10, 20])
def test_db_linear_roundtrip(value):
    result = units.linear_to_db(units.db_to_linear(value))
    assert result == pytest.approx(value, rel=1e-9)


# watt_to_dbw
@pytest.mark.parametrize(
    "linear_power_w, expected_power_dbw",
    [(0.1, -10), (10, 10)],
)
def test_watt_to_dbw(linear_power_w, expected_power_dbw):
    assert units.watt_to_dbw(linear_power_w) == pytest.approx(
        expected_power_dbw, abs=1e-6
    )


@pytest.mark.parametrize("invalid_power", [0.0, -1.0, -100.0])
def test_watt_to_dbw_invalid_input(invalid_power):
    with pytest.raises(ValueError):
        units.watt_to_dbw(invalid_power)


@pytest.mark.parametrize("value", [0.001, 0.1, 1.0, 10.0, 100.0])
def test_watt_dbw_roundtrip(value):
    result = units.dbw_to_watt(units.watt_to_dbw(value))
    assert result == pytest.approx(value, abs=1e-6)


# dbw_to_watt
@pytest.mark.parametrize(
    "power_dbw, expected_linear_power_w",
    [(-10, 0.1), (0, 1)],
)
def test_dbw_to_watt(power_dbw, expected_linear_power_w):
    assert units.dbw_to_watt(power_dbw) == pytest.approx(
        expected_linear_power_w, rel=1e-9
    )


@pytest.mark.parametrize("value", [-10, -5, 0, 5, 10])
def test_dbw_watt_roundtrip(value):
    result = units.watt_to_dbw(units.dbw_to_watt(value))
    assert result == pytest.approx(value, rel=1e-9)


# watt_to_dbm
@pytest.mark.parametrize(
    "linear_power_w, expected_power_dbm",
    [(0.001, 0), (1, 30)],
)
def test_watt_to_dbm(linear_power_w, expected_power_dbm):
    assert units.watt_to_dbm(linear_power_w) == pytest.approx(
        expected_power_dbm, abs=1e-6
    )


@pytest.mark.parametrize("invalid_power", [0.0, -1.0, -100.0])
def test_watt_to_dbm_invalid_input(invalid_power):
    with pytest.raises(ValueError):
        units.watt_to_dbm(invalid_power)


@pytest.mark.parametrize("value", [0.001, 0.1, 1.0, 10.0, 100.0])
def test_watt_dbm_roundtrip(value):
    result = units.dbm_to_watt(units.watt_to_dbm(value))
    assert result == pytest.approx(value, abs=1e-6)


# dbm_to_watt
@pytest.mark.parametrize(
    "power_dbm, expected_power_w",
    [
        (-30, 0.000001),
        (30, 1),
    ],
)
def test_dbm_to_watt(power_dbm, expected_power_w):
    assert units.dbm_to_watt(power_dbm) == pytest.approx(expected_power_w, rel=1e-9)


@pytest.mark.parametrize("value", [-30, -10, 0, 10, 30])
def test_dbm_watt_roundtrip(value):
    result = units.watt_to_dbm(units.dbm_to_watt(value))
    assert result == pytest.approx(value, rel=1e-9)
