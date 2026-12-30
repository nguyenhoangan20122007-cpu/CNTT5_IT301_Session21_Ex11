"""Tìm kỳ nghỉ k đêm liên tiếp rẻ nhất trong bảng giá từng đêm trên iVIVU: cửa sổ trượt kích thước cố định."""


def window_totals(nightly, k):
    """Tổng giá của mọi kỳ nghỉ k đêm liên tiếp; k > số đêm trả []; k <= 0 báo ValueError."""
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")

    n = len(nightly)
    if k > n:
        return []

    total = sum(nightly[:k])
    totals = [total]

    for i in range(k, n):
        # Cộng đêm mới và trừ đêm vừa rời khỏi cửa sổ.
        total = total + nightly[i] - nightly[i - k]
        totals.append(total)

    return totals


def cheapest_stay(nightly, k):
    """Trả (ngày nhận phòng, tổng giá) của kỳ nghỉ k đêm rẻ nhất; bằng giá thì lấy ngày sớm nhất; không có kỳ nào thì None."""
    totals = window_totals(nightly, k)
    if not totals:
        return None

    cheapest_day = 0
    cheapest_total = totals[0]
    for day in range(1, len(totals)):
        # Chỉ thay khi rẻ hơn, nên trường hợp bằng giá giữ ngày sớm nhất.
        if totals[day] < cheapest_total:
            cheapest_day = day
            cheapest_total = totals[day]

    return cheapest_day, cheapest_total


def stays_within(nightly, k, budget):
    """List ngày nhận phòng (tăng dần) của các kỳ nghỉ k đêm có tổng giá không vượt budget."""
    totals = window_totals(nightly, k)
    return [day for day, total in enumerate(totals) if total <= budget]


def stay_report(nightly, k, budget):
    """Hai dòng báo cáo cho khách; bảng giá không đủ k đêm thì trả một dòng thông báo."""
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")

    n = len(nightly)
    if k > n:
        return [f"{k} đêm: bảng giá chỉ có {n} đêm"]

    cheapest = cheapest_stay(nightly, k)
    days = stays_within(nightly, k, budget)
    day_text = ", ".join(str(day) for day in days) if days else "không có ngày nào"

    return [
        f"{k} đêm rẻ nhất: nhận ngày {cheapest[0]}, tổng {cheapest[1]}",
        f"Vừa ngân sách {budget}: nhận ngày {day_text}",
    ]


if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]
    for k, budget in [(3, 2500), (3, 2000), (14, 14000), (15, 9999)]:
        for line in stay_report(nightly, k, budget):
            print(line)
    try:
        stay_report(nightly, 0, 1000)
    except ValueError as error:
        print("Lỗi:", error)
