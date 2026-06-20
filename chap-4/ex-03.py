import math

# 1. Định nghĩa hàm số f(x)


def f(x):
    u = math.exp(x) + math.exp(-x) + math.cos(x)
    v = x**2 + 1
    return u / v

# 2. Định nghĩa đạo hàm bậc 1: f'(x)


def grad_f(x):
    u = math.exp(x) + math.exp(-x) + math.cos(x)
    du = math.exp(x) - math.exp(-x) - math.sin(x)
    v = x**2 + 1
    dv = 2 * x
    return (du * v - u * dv) / (v**2)

# 3. Tính đạo hàm bậc 2: f''(x) bằng xấp xỉ số học


def hessian_f(x):
    h = 1e-5
    # f''(x) ~ (f'(x + h) - f'(x - h)) / 2h
    return (grad_f(x + h) - grad_f(x - h)) / (2 * h)

# 4. Thuật toán Newton


def newton_method(x_init, epsilon, max_iters):
    x_current = x_init

    print(f"{'Vòng lặp':<10} | {'x hiện tại':<15} | {'f(x)':<15} | {'Đạo hàm f(x)':<15} | {'Hessian f\'\'(x)'}")
    print("-" * 85)

    for i in range(max_iters):
        gradient = grad_f(x_current)
        hessian = hessian_f(x_current)
        fx = f(x_current)

        print(
            f"Bước {i:<5} | x = {x_current:10.6f} | f(x) = {fx:10.6f} | f'(x) = {gradient:10.6f} | f''(x) = {hessian:10.6f}")

        # Điều kiện dừng: nếu đạo hàm tiến sát về 0
        if abs(gradient) < epsilon:
            print("-" * 85)
            print(f"-> THUẬT TOÁN HỘI TỤ CHỈ TRONG {i} BƯỚC!")
            break

        # Cập nhật x theo công thức Newton: x_new = x_old - f'(x)/f''(x)
        x_current = x_current - gradient / hessian

    return x_current, f(x_current)


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    print("=== TÌM GIÁ TRỊ NHỎ NHẤT BẰNG PHƯƠNG PHÁP NEWTON ===")
    print("Hàm số: f(x) = (e^x + e^(-x) + cos(x)) / (x^2 + 1)\n")

    try:
        x0 = float(input("Nhập điểm bắt đầu x0 (Gợi ý: nhập 2.0): "))
        epsilon = 1e-6
        max_iterations = 100

        print("\nBắt đầu chạy thuật toán Newton...")
        x_min, f_min = newton_method(x0, epsilon, max_iterations)

        print(f"\nKẾT QUẢ TỐI ƯU:")
        print(f"Giá trị x tại điểm cực tiểu   : x* ≈ {x_min:.6f}")
        print(f"Giá trị nhỏ nhất của hàm số   : f(x*) ≈ {f_min:.6f}")

    except ValueError:
        print("Vui lòng nhập số hợp lệ!")
