import math

# 1. Định nghĩa hàm số mục tiêu f(x)


def f(x):
    u = math.exp(x) + math.exp(-x) + math.cos(x)
    v = x**2 + 1
    return u / v

# 2. Định nghĩa đạo hàm f'(x)


def grad_f(x):
    u = math.exp(x) + math.exp(-x) + math.cos(x)
    du = math.exp(x) - math.exp(-x) - math.sin(x)

    v = x**2 + 1
    dv = 2 * x

    return (du * v - u * dv) / (v**2)

# 3. Thuật toán Gradient Descent với Momentum


def gradient_descent_momentum(x_init, learning_rate, alpha, epsilon, max_iters):
    x_current = x_init
    prev_step = 0.0  # Khởi tạo bước nhảy trước đó (động lượng ban đầu = 0)

    print(f"{'Vòng lặp':<10} | {'x hiện tại':<15} | {'f(x)':<15} | {'Đạo hàm':<15} | {'Bước nhảy (Step)'}")
    print("-" * 80)

    for i in range(max_iters):
        gradient = grad_f(x_current)
        fx = f(x_current)

        # In trạng thái vài vòng lặp đầu và các vòng lặp chia hết cho 5
        if i % 5 == 0 or i < 5:
            print(
                f"Bước {i:<5} | x = {x_current:10.6f} | f(x) = {fx:10.6f} | Đạo hàm = {gradient:10.6f} | Step = {prev_step:10.6f}")

        # Điều kiện dừng
        if abs(gradient) < epsilon:
            print("-" * 80)
            print(f"-> THUẬT TOÁN HỘI TỤ TẠI BƯỚC {i}")
            break

        # Tính toán bước nhảy mới CÓ áp dụng Momentum (Công thức từ giáo trình)
        # \Delta x_{i} = \alpha * \Delta x_{i-1} - \gamma * \nabla f(x)
        current_step = alpha * prev_step - learning_rate * gradient

        # Cập nhật x
        x_current = x_current + current_step

        # Lưu lại bước nhảy cho vòng lặp sau
        prev_step = current_step

    return x_current, f(x_current)


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    print("=== TÌM GIÁ TRỊ NHỎ NHẤT BẰNG GRADIENT DESCENT VỚI MOMENTUM ===")
    print("Hàm số: f(x) = (e^x + e^(-x) + cos(x)) / (x^2 + 1)\n")

    try:
        x0 = float(input("Nhập điểm bắt đầu x0 (Ví dụ: 2.0): "))
        gamma = float(input("Nhập learning rate (Ví dụ: 0.1): "))
        alpha = float(
            input("Nhập hệ số momentum alpha [0 -> 1) (Ví dụ: 0.9): "))

        epsilon = 1e-6
        max_iterations = 1000

        print("\nBắt đầu chạy thuật toán...")
        x_min, f_min = gradient_descent_momentum(
            x0, gamma, alpha, epsilon, max_iterations)

        print(f"\nKẾT QUẢ TỐI ƯU:")
        print(f"Giá trị x tại điểm cực tiểu   : x* ≈ {x_min:.6f}")
        print(f"Giá trị nhỏ nhất của hàm số   : f(x*) ≈ {f_min:.6f}")

    except ValueError:
        print("Vui lòng nhập số hợp lệ!")
