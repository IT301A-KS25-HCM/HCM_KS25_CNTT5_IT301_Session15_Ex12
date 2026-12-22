"""Bài mẫu: đo số lần so sánh của tìm kiếm tuần tự và nhị phân."""


def dem_tuan_tu(ds, x):
    so_lan_so = 0
    for gia in ds:
        so_lan_so += 1
        if gia == x:
            break
    return so_lan_so


def dem_nhi_phan(ds, x):
    """ds phải được xếp tăng dần. Mỗi lần xét phần tử giữa tính là 1 lần so ba ngả."""
    so_lan_so = 0
    trai, phai = 0, len(ds) - 1
    while trai <= phai:
        giua = (trai + phai) // 2
        so_lan_so += 1
        if ds[giua] == x:
            break
        if ds[giua] < x:
            trai = giua + 1
        else:
            phai = giua - 1
    return so_lan_so


def gap_doi(ham_dem, n):
    """Đo trường hợp không tìm thấy (x lớn hơn mọi phần tử) với n và 2n."""
    if n < 1:
        return "Không đủ dữ liệu"
    truoc = ham_dem(range(n), n)
    sau = ham_dem(range(2 * n), 2 * n)
    return f"{truoc} -> {sau} (×{sau / truoc:.2f})"


if __name__ == "__main__":
    print("Tuần tự:", gap_doi(dem_tuan_tu, 1000))
    print("Nhị phân:", gap_doi(dem_nhi_phan, 1000))
