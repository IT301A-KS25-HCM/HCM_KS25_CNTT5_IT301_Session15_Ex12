"""Công cụ đo số phép so sánh của ba thuật toán sắp xếp cho nhóm hạ tầng Lazada."""
import heapq
import random

KINDS = ["xáo trộn", "gần xếp xong", "đã xếp", "xếp ngược"]
NAMES = {"selection": "Selection", "bubble": "Bubble", "insertion": "Insertion"}
SWAP_COUNT = 5


def _ascending(values):
    """Trả về list mới xếp tăng dần, dùng heap thay cho hàm sắp xếp có sẵn."""
    heap = list(values)
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(len(heap))]


def make_data(kind, n, seed=15):
    """List n giá thuộc loại kind, luôn giống nhau với cùng (kind, n, seed); loại sai thì ValueError."""
    if kind not in KINDS:
        raise ValueError(f"Loại dữ liệu không hợp lệ: {kind}")

    base = random.Random(seed).sample(range(max(1000, 10 * n)), n)
    if kind == "xáo trộn":
        return base

    data = _ascending(base)
    if kind == "xếp ngược":
        data.reverse()
    elif kind == "gần xếp xong" and n >= 2:
        rng = random.Random(seed + 1)
        for _ in range(SWAP_COUNT):
            k = rng.randrange(n - 1)
            data[k], data[k + 1] = data[k + 1], data[k]
    return data


def _count_selection(items):
    comparisons = 0
    for i in range(len(items) - 1):
        min_index = i
        for j in range(i + 1, len(items)):
            comparisons += 1
            if items[j] < items[min_index]:
                min_index = j
        items[i], items[min_index] = items[min_index], items[i]
    return comparisons


def _count_bubble(items):
    comparisons = 0
    for end in range(len(items) - 1, 0, -1):
        swapped = False
        for j in range(end):
            comparisons += 1
            if items[j] > items[j + 1]:
                items[j], items[j + 1] = items[j + 1], items[j]
                swapped = True
        if not swapped:
            break
    return comparisons


def _count_insertion(items):
    comparisons = 0
    for i in range(1, len(items)):
        key = items[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if items[j] <= key:
                break
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = key
    return comparisons


COUNTERS = {
    "selection": _count_selection,
    "bubble": _count_bubble,
    "insertion": _count_insertion,
}


def count(algorithm, data):
    """Số phép so sánh hai phần tử khi xếp một BẢN CHÉP của data; tên sai thì ValueError."""
    if algorithm not in COUNTERS:
        raise ValueError(f"Thuật toán không hợp lệ: {algorithm}")
    return COUNTERS[algorithm](list(data))


def growth(algorithm, kind, n):
    """Dòng "4950 -> 19900 (×4.02)": số đếm với n và 2n; n < 2 thì "Không đủ dữ liệu"."""
    if n < 2:
        return "Không đủ dữ liệu"
    before = count(algorithm, make_data(kind, n))
    after = count(algorithm, make_data(kind, 2 * n))
    return f"{before} -> {after} (×{after / before:.2f})"


def _best_label(results):
    """results là dict {tên thuật toán: số phép so sánh}."""
    fewest = min(results.values())
    winners = [NAMES[algorithm] for algorithm, value in results.items() if value == fewest]
    if len(winners) == len(results):
        return "như nhau"
    return " hoặc ".join(winners)


def recommend(n):
    """Mỗi loại dữ liệu một dòng: loại, ba số đếm, thuật toán nên dùng."""
    lines = []
    for kind in KINDS:
        data = make_data(kind, n)
        results = {algorithm: count(algorithm, data) for algorithm in NAMES}
        numbers = " / ".join(str(value) for value in results.values())
        lines.append(f"{kind}: {numbers} -> {_best_label(results)}")
    return lines


if __name__ == "__main__":
    print("\n".join(recommend(100)))
    print("Insertion, gần xếp xong:", growth("insertion", "gần xếp xong", 100))
    print("Selection, đã xếp:", growth("selection", "đã xếp", 100))
    print("n = 1:", growth("bubble", "xáo trộn", 1))
    data = make_data("xáo trộn", 5)
    print(data, count("bubble", data), data)
    for bad in (("heap", data), ("insertion", None)):
        try:
            print(count(*bad) if bad[1] is not None else make_data("ngẫu nhiên", 5))
        except ValueError as error:
            print(error)
