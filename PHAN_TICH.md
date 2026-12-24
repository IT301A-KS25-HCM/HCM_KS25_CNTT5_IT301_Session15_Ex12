# Phân tích và thiết kế: công cụ đo số phép so sánh

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `make_data` | `kind`: str, `n`: int ≥ 0, `seed`: int (mặc định 15) | `list[int]` gồm n giá khác nhau | cùng tham số → cùng list; loại lạ → `ValueError`; n < 2 → không đổi chỗ |
| `count` | `algorithm`: str, `data`: list | int: số phép so sánh | tên lạ → `ValueError`; rỗng hoặc 1 phần tử → 0; `data` không đổi |
| `growth` | `algorithm`: str, `kind`: str, `n`: int | str: `trước -> sau (×tỉ lệ)` | n < 2 → `Không đủ dữ liệu`, không chia cho 0 |
| `recommend` | `n`: int | `list[str]` gồm bốn dòng | hòa → nối bằng ` hoặc `; cả ba bằng → `như nhau` |

## 2. Quy trình đo từng bước và hàm tương ứng

| Bước | Việc làm | Phần code thực hiện |
|---|---|---|
| B1. Chọn phép toán đếm | So sánh hai phần tử (không phụ thuộc máy) | dòng `comparisons += 1` trong ba hàm `_count_*` |
| B2. Chuẩn bị dữ liệu | Đủ bốn loại, có seed để lặp lại | `make_data` |
| B3. Gắn bộ đếm | Đặt ngay trên dòng so sánh | `_count_selection`, `_count_bubble`, `_count_insertion` |
| B4. Chạy và đếm | Mỗi thuật toán chạy trên một bản chép của cùng dữ liệu | `count` |
| B5. Gấp đôi n | So số đếm ở n và 2n | `growth` |
| B6. Kết luận | Chọn thuật toán ít phép so sánh nhất cho từng loại | `recommend` |

## 3. Hạt giống riêng và bản chép

**`random.Random(seed)` riêng:** `random.sample` dùng chung một bộ sinh số cho cả chương trình, nên kết quả phụ thuộc vào những lần gọi ngẫu nhiên trước đó. Gọi `random.seed()` để sửa thì lại ảnh hưởng tới code khác. Bộ sinh riêng cho cùng tham số ra cùng dữ liệu (với cùng phiên bản Python) và không đụng trạng thái chung.

**Xếp bản chép:** `data` thường là dữ liệu thật của một trang, công cụ không được đổi thứ tự của nó. Nếu xếp tại chỗ, thuật toán đo sau sẽ nhận list đã xếp và cho số đếm sai.

**Tạo list đã xếp:** dùng `heapq` vì đề cấm `sort()` và `sorted()`.

## 4. Chạy tay count trên [13, 10, 14]

**Selection: 3 phép so sánh**

1. 10 < 13? Đúng, nhỏ nhất là 10.
2. 14 < 10? Sai. Đổi 13 với 10 → [10, 13, 14].
3. 14 < 13? Sai.

**Bubble: 3 phép so sánh**

1. 13 > 10? Đúng, đổi → [10, 13, 14].
2. 13 > 14? Sai. Hết lượt 1, có đổi chỗ.
3. 10 > 13? Sai. Lượt 2 không đổi chỗ, dừng.

**Insertion: 2 phép so sánh**

1. Chèn 10: 13 ≤ 10? Sai, dịch 13, đã tới đầu list → [10, 13, 14].
2. Chèn 14: 13 ≤ 14? Đúng, dừng.

## 5. Kết luận gửi nhóm

| Loại dữ liệu | Selection | Bubble | Insertion | Ít phép so sánh nhất |
|---|---|---|---|---|
| Xáo trộn | 4950 | 4830 | 2388 | Insertion |
| Gần xếp xong | 4950 | 294 | 104 | Insertion |
| Đã xếp | 4950 | 99 | 99 | Bubble hoặc Insertion |
| Xếp ngược | 4950 | 4950 | 4950 | Như nhau |

- Insertion, gần xếp xong: 104 → 204 (×1.96). Gấp đôi n thì số đếm gần gấp đôi, dấu hiệu **O(n)**.
- Selection, đã xếp: 4950 → 19900 (×4.02). Gấp đôi n thì số đếm gần gấp bốn, dấu hiệu **O(n²)**.

**Gửi nhóm:** trong ba thuật toán, nên dùng Insertion: nó ít hoặc bằng ít phép so sánh nhất ở cả bốn loại. Lợi nhất là khi dữ liệu đã xếp hoặc gần xếp xong. Với dữ liệu xáo trộn, Insertion chỉ bằng khoảng một nửa Selection nhưng vẫn là O(n²) (2388 → 9833, ×4.12), nên không phù hợp khi n lớn. Kết luận này chỉ dựa trên số phép so sánh, chưa tính số lần dịch hay đổi chỗ.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Bẫy 1: gọi `make_data("xáo trộn", 100)` hai lần | hai list bằng nhau | bằng nhau |
| Bẫy 1: `recommend(100)` | dòng đầu 4950 / 4830 / 2388 | 4950 / 4830 / 2388 |
| Bẫy 2: `count("insertion", [13, 10, 14])` ba lần | 2, 2, 2; list không đổi | 2, 2, 2; [13, 10, 14] |
| Bẫy 3: `count("heap", [1])` | `Thuật toán không hợp lệ: heap` | đúng thông báo |
| Bẫy 3: `make_data("ngẫu nhiên", 5)` | `Loại dữ liệu không hợp lệ: ngẫu nhiên` | đúng thông báo |
| Bẫy 4: ba thuật toán, đã xếp, n = 100 | 4950 / 99 / 99 | 4950 / 99 / 99 |
| Bẫy 4: ba thuật toán, xếp ngược, n = 100 | 4950 / 4950 / 4950 | 4950 / 4950 / 4950 |
| Bẫy 5: ba thuật toán, `[]` và `[7]` | 0 | 0 |
| Bẫy 5: `growth("selection", "đã xếp", 1)` | `Không đủ dữ liệu` | `Không đủ dữ liệu` |

## 7. Độ phức tạp

| `count` với | Tốt nhất | Xấu nhất |
|---|---|---|
| Selection | O(n²) | O(n²) |
| Bubble (có cờ dừng) | O(n) | O(n²) |
| Insertion | O(n) | O(n²) |

Thời gian trên đã gồm việc chép list, tốn O(n).

`recommend(n)` là **O(n²)**: tạo bốn bộ dữ liệu tốn O(n log n), đếm 12 lần, trong đó Selection luôn tốn n² bậc.
