import math

# 1. Định nghĩa hàm mục tiêu (Phi tuyến tính)


def f(x):
    u = math.exp(x) + math.exp(-x) + math.cos(x)
    v = x**2 + 1
    return u / v

# 2. Thuật toán Mặt cắt vàng (Golden Section Search)


def golden_section_search(a, b, epsilon):
    # Tỷ lệ vàng (Golden ratio) ~ 0.618
    phi = (math.sqrt(5) - 1) / 2

    # Xác định 2 điểm chia x1, x2 bên trong đoạn [a, b]
    d = phi * (b - a)
    x1 = b - d  # Điểm bên trái
    x2 = a + d  # Điểm bên phải

    # Tính giá trị hàm tại x1, x2 (Không cần đạo hàm!)
    f1 = f(x1)
    f2 = f(x2)

    print(f"{'Bước':<6} | {'a (Mút trái)':<12} | {'b (Mút phải)':<12} | {'Khoảng cách b-a':<15}")
    print("-" * 55)

    iteration = 0
    # Vòng lặp thu hẹp khoảng tìm kiếm
    while (b - a) > epsilon:
        print(f"{iteration:<6} | a = {a:<8.5f} | b = {b:<8.5f} | {b - a:.6f}")

        # Logic cập nhật theo giáo trình cho bài toán MIN:
        # Nếu f(x1) < f(x2) -> cực tiểu nằm trong đoạn [a, x2]
        if f1 < f2:
            b = x2      # Thu hẹp mút phải về x2
            x2 = x1     # Điểm x1 cũ trở thành x2 mới
            f2 = f1
            d = phi * (b - a)
            x1 = b - d  # Tính x1 mới
            f1 = f(x1)
        # Nếu f(x1) >= f(x2) -> cực tiểu nằm trong đoạn [x1, b]
        else:
            a = x1      # Thu hẹp mút trái về x1
            x1 = x2     # Điểm x2 cũ trở thành x1 mới
            f1 = f2
            d = phi * (b - a)
            x2 = a + d  # Tính x2 mới
            f2 = f(x2)

        iteration += 1

    print("-" * 55)
    # Nghiệm xấp xỉ nằm ở giữa đoạn cuối cùng
    x_opt = (a + b) / 2
    return x_opt, f(x_opt), iteration


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    print("=== BÀI TOÁN QUY HOẠCH PHI TUYẾN TÍNH (NLP) 1 BIẾN ===")
    print("Min f(x) = (e^x + e^(-x) + cos(x)) / (x^2 + 1)")
    print("Ràng buộc: 0 <= x <= 2\n")

    # Tham số ràng buộc
    a = 0.0
    b = 2.0
    epsilon = 1e-6

    x_min, f_min, steps = golden_section_search(a, b, epsilon)

    print(f"-> THUẬT TOÁN HỘI TỤ TẠI BƯỚC {steps}")
    print("\nKẾT QUẢ TỐI ƯU:")
    print(f"Giá trị x tại điểm cực tiểu   : x* ≈ {x_min:.6f}")
    print(f"Giá trị nhỏ nhất của hàm số   : f(x*) ≈ {f_min:.6f}")
