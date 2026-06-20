import math

# 1. Định nghĩa hàm số mục tiêu f(x)


def f(x):
    # Tử số: e^x + e^(-x) + cos(x)
    u = math.exp(x) + math.exp(-x) + math.cos(x)
    # Mẫu số: x^2 + 1
    v = x**2 + 1
    return u / v

# 2. Định nghĩa đạo hàm f'(x) (Gradient)


def grad_f(x):
    u = math.exp(x) + math.exp(-x) + math.cos(x)
    du = math.exp(x) - math.exp(-x) - math.sin(x)

    v = x**2 + 1
    dv = 2 * x

    # Công thức đạo hàm của phân số: (u'v - uv') / v^2
    return (du * v - u * dv) / (v**2)

# 3. Thuật toán Gradient Descent


def gradient_descent(x_init, learning_rate, epsilon, max_iters):
    x_current = x_init

    print(f"{'Vòng lặp':<10} | {'x hiện tại':<15} | {'f(x)':<15} | {'Đạo hàm (Gradient)':<15}")
    print("-" * 65)

    for i in range(max_iters):
        gradient = grad_f(x_current)
        fx = f(x_current)

        # In trạng thái mỗi 5 vòng lặp hoặc vòng lặp đầu/cuối để dễ theo dõi
        if i % 5 == 0 or i < 5:
            print(
                f"Bước {i:<5} | x = {x_current:10.6f} | f(x) = {fx:10.6f} | Đạo hàm = {gradient:10.6f}")

        # Điều kiện dừng: Nếu đạo hàm tiến rất gần đến 0 (đáy của thung lũng)
        if abs(gradient) < epsilon:
            print("-" * 65)
            print(f"-> THUẬT TOÁN HỘI TỤ TẠI BƯỚC {i}")
            break

        # Cập nhật x theo hướng ngược lại của đạo hàm (Công thức từ giáo trình)
        x_current = x_current - learning_rate * gradient

    return x_current, f(x_current)


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    print("=== TÌM GIÁ TRỊ NHỎ NHẤT BẰNG GRADIENT DESCENT ===")
    print("Hàm số: f(x) = (e^x + e^(-x) + cos(x)) / (x^2 + 1)\n")

    try:
        # Thông số tối ưu (Hyperparameters)
        x0 = float(input("Nhập điểm bắt đầu x0 (Gợi ý: nhập 2.0 hoặc -2.0): "))
        gamma = float(input("Nhập learning rate (Gợi ý: 0.1): "))

        # epsilon là dung sai dừng (nếu độ dốc nhỏ hơn số này thì coi như đến đáy)
        epsilon = 1e-6
        max_iterations = 1000

        print("\nBắt đầu chạy Gradient Descent...")
        x_min, f_min = gradient_descent(x0, gamma, epsilon, max_iterations)

        print(f"\nKẾT QUẢ TỐI ƯU:")
        print(f"Giá trị x tại điểm cực tiểu   : x* ≈ {x_min:.6f}")
        print(f"Giá trị nhỏ nhất của hàm số   : f(x*) ≈ {f_min:.6f}")

    except ValueError:
        print("Vui lòng nhập số hợp lệ!")
