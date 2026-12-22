from do_tim_kiem import dem_nhi_phan, dem_tuan_tu, gap_doi


def test_tuan_tu():
    assert dem_tuan_tu([5, 8, 9], 5) == 1
    assert dem_tuan_tu([5, 8, 9], 7) == 3


def test_nhi_phan():
    assert dem_nhi_phan([5, 8, 9], 8) == 1
    assert dem_nhi_phan([5, 8, 9], 9) == 2


def test_du_lieu_nho():
    assert dem_tuan_tu([], 1) == 0
    assert dem_nhi_phan([], 1) == 0
    assert gap_doi(dem_tuan_tu, 0) == "Không đủ dữ liệu"
