import pytest

from robot_logic import can_start_mission, get_robot_status


def test_mission_norm_zaryad():
    assert can_start_mission(80, 30) is True


def test_mission_granica_21():
    assert can_start_mission(21, 20) is True


def test_mission_zaryad_20_malo():
    assert can_start_mission(20, 10) is False


def test_mission_ne_hvataet_energii():
    assert can_start_mission(50, 70) is False


def test_mission_nol_zaryada():
    assert can_start_mission(0, 1) is False


def test_mission_minus_battery_oshibka():
    with pytest.raises(ValueError):
        can_start_mission(-1, 10)


def test_mission_nol_energii_oshibka():
    with pytest.raises(ValueError):
        can_start_mission(50, 0)


def test_mission_bolshe_100_oshibka():
    with pytest.raises(ValueError):
        can_start_mission(101, 10)


def test_robot_gotov_100():
    assert get_robot_status(100) == "Готов к миссии"


def test_robot_nuzhna_zaryadka_20():
    assert get_robot_status(20) == "Нужна зарядка"
