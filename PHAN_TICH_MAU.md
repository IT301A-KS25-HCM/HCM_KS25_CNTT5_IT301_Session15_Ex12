# Bài mẫu: đo số lần so sánh khi tìm kiếm

## Input / Output
- Hàm đếm: nhận dãy `ds` và giá trị `x`, trả về số lần so sánh. Không sửa `ds`.
- `gap_doi`: nhận hàm đếm và `n`, trả về chuỗi `trước -> sau (×tỉ lệ)`.

## Quy ước đếm
Mỗi lần xét một phần tử tính là một lần so. Với nhị phân, đây là so ba ngả (bằng / nhỏ hơn / lớn hơn).

## Chạy tay: tìm 9 trong [5, 8, 9]
- Tuần tự: so với 5, 8, 9 → 3 lần.
- Nhị phân: so với 8, rồi 9 → 2 lần.

## Đọc kết quả khi gấp đôi n (không tìm thấy)
| Thuật toán | n = 1000 | n = 2000 | Dấu hiệu |
|---|---|---|---|
| Tuần tự | 1000 | 2000 | gấp đôi → O(n) |
| Nhị phân | 10 | 11 | thêm 1 lần → O(log n) |

Kết luận: nhị phân ít so sánh hơn nhiều khi dãy lớn, nhưng chỉ dùng được cho dãy đã xếp.
