import numpy as np

from meteorology_conversion import calculate_surface_pressure


def test_surface_pressure_falls_with_elevation():
    elevation_m = np.array([0.0, 1000.0, 2240.0, 3000.0])
    Ps_Pa = calculate_surface_pressure(elevation_m=elevation_m, Ta_C=np.full(4, 20.0))
    assert np.all(np.diff(Ps_Pa) < 0)


def test_surface_pressure_at_1000_m():
    # 101325 * (1 - 6.5 / 295.15) ** 5.257
    Ps_Pa = calculate_surface_pressure(elevation_m=np.array([1000.0]), Ta_C=np.array([22.0]))
    assert np.allclose(Ps_Pa, 90132, atol=20)
