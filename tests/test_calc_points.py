from storage import POZ_PER_POINT, calc_points


def test_calc_points_every_five_poz():
    assert POZ_PER_POINT == 5
    assert calc_points(0, 0) == 0
    assert calc_points(4, 100) == 0
    assert calc_points(5, 100) == 1
    assert calc_points(9, 100) == 1
    assert calc_points(10, 100) == 2
    assert calc_points(108, 1000) == 21