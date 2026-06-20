import math

# --- HÀM TÍNH TÍCH CÓ HƯỚNG DỰA THEO GIÁO TRÌNH ---
# Tích có hướng: (p - s1) x (p - s2) = a_x * b_y - b_x * a_y
# Nếu > 0: p rẽ trái. Nếu < 0: p rẽ phải. Nếu = 0: 3 điểm thẳng hàng.


def cross_product(s1, s2, p):
    # a_x = p_x - s1_x, a_y = p_y - s1_y
    a_x = p[0] - s1[0]
    a_y = p[1] - s1[1]

    # b_x = p_x - s2_x, b_y = p_y - s2_y
    b_x = p[0] - s2[0]
    b_y = p[1] - s2[1]

    return a_x * b_y - b_x * a_y

# --- XÁC ĐỊNH BAO LỒI BẰNG THUẬT TOÁN ANDREW ---


def convex_hull_andrew(points):
    # Bước 1: Sắp xếp các điểm theo tọa độ x (rồi tới y)
    points = sorted(points)

    # Bước 2: Xây dựng bao trên (Upper hull)
    upper = []
    for p in points:
        # Nếu rẽ trái (> 0) hoặc thẳng hàng (= 0), loại bỏ điểm áp chót
        while len(upper) >= 2 and cross_product(upper[-2], upper[-1], p) >= 0:
            upper.pop()
        upper.append(p)

    # Bước 3: Xây dựng bao dưới (Lower hull)
    lower = []
    for p in reversed(points):
        while len(lower) >= 2 and cross_product(lower[-2], lower[-1], p) >= 0:
            lower.pop()
        lower.append(p)

    # Bước 4: Nối bao trên và dưới (bỏ điểm cuối cùng vì bị lặp lại đỉnh bắt đầu)
    return upper[:-1] + lower[:-1]

# --- CÁCH 1: TÍNH DIỆN TÍCH BẰNG CÔNG THỨC SHOELACE ---


def area_shoelace(hull):
    n = len(hull)
    area = 0
    for i in range(n):
        x_i, y_i = hull[i]
        x_next, y_next = hull[(i + 1) % n]
        area += (x_i * y_next - x_next * y_i)
    return abs(area) / 2.0

# --- CÁCH 2: TÍNH DIỆN TÍCH BẰNG ĐỊNH LÝ PICK ---


def area_pick(hull):
    n = len(hull)

    # 1. Tính b: Số điểm nguyên nằm trên các cạnh biên (dùng GCD)
    b = 0
    for i in range(n):
        p1 = hull[i]
        p2 = hull[(i + 1) % n]
        # SỬA LỖI: Lấy hiệu tọa độ x (index 0) và y (index 1)
        b += math.gcd(abs(p1[0] - p2[0]), abs(p1[1] - p2[1]))

    # 2. Tính a: Số điểm nguyên nằm hoàn toàn bên trong đa giác
    # SỬA LỖI: Trích xuất đúng index 0 cho x, và 1 cho y để tìm min/max
    min_x = min(p[0] for p in hull)
    max_x = max(p[0] for p in hull)
    min_y = min(p[1] for p in hull)
    max_y = max(p[1] for p in hull)

    a = 0
    # Duyệt quét tất cả các điểm trong Bounding Box
    for x in range(min_x, max_x + 1):
        for y in range(min_y, max_y + 1):
            p = (x, y)

            # Đa giác bao lồi được tạo ra theo chiều kim đồng hồ.
            # Điểm nằm chặt bên trong nếu nó luôn nằm bên phải (< 0) của TẤT CẢ các cạnh có hướng.
            is_inside = True
            for i in range(n):
                s1 = hull[i]
                s2 = hull[(i + 1) % n]
                if cross_product(s1, s2, p) >= 0:  # Điểm nằm trái hoặc nằm ngay trên biên
                    is_inside = False
                    break
            if is_inside:
                a += 1

    # 3. Áp dụng Định lý Pick: Area = a + b/2 - 1
    area = a + b / 2.0 - 1
    return area, a, b


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":

    points_1 = [
        (1, 2), (3, 5), (4, 1), (6, 8), (7, 3),
        (2, 6), (5, 4), (8, 2), (9, 7), (2, 2),
        (6, 2), (7, 6), (3, 8), (8, 5), (10, 4)
    ]

    # points_2 = [
    #     (0, 0), (2, 4), (4, 8), (5, 2), (7, 5),
    #     (8, 0), (1, 6), (3, 2), (6, 7), (9, 4),
    #     (2, 8), (4, 0), (8, 6), (1, 3), (9, 2)
    # ]

    print("--- BÀI 1: TÌM BAO LỒI & TÍNH DIỆN TÍCH ---")
    print(f"Tổng số điểm ban đầu: {len(points_1)}")

    # Xác định bao lồi
    hull = convex_hull_andrew(points_1)
    print("\nCác đỉnh của Bao lồi (được liệt kê theo chiều kim đồng hồ):")
    for pt in hull:
        print(pt, end=" ")
    print()

    # Tính diện tích bằng 2 phương pháp
    area1 = area_shoelace(hull)
    area2, interior_pts, boundary_pts = area_pick(hull)

    print(f"\n--- KẾT QUẢ TÍNH DIỆN TÍCH ---")
    print(f"Cách 1 (Công thức Shoelace) : Diện tích = {area1}")
    print(f"Cách 2 (Định lý Pick)       : Diện tích = {area2} ")
    print(
        f"  -> Chi tiết Định lý Pick: a (bên trong) = {interior_pts}, b (trên biên) = {boundary_pts}")

    if area1 == area2:
        print("\n=> CHÍNH XÁC! Cả hai phương pháp tính diện tích đều cho ra kết quả khớp nhau hoàn toàn.")
