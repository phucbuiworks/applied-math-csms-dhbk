import math


def product_of_divisors_fast(n):
    if n <= 0:
        return 0

    # Bước 1: Tính số lượng các ước số của n (ký hiệu là tau_n)
    tau_n = 0
    limit = math.isqrt(n)
    for i in range(1, limit + 1):
        if n % i == 0:
            tau_n += 1           # Đếm ước thứ nhất
            if i != n // i:
                tau_n += 1       # Đếm ước thứ hai đi cặp

    # Bước 2: Áp dụng công thức mu(n) = n^(tau(n)/2) của giáo trình
    # Sử dụng phép chia nguyên (//) để kết quả luôn là số nguyên (tránh lỗi float)
    if tau_n % 2 == 0:
        # Nếu số lượng ước chẵn: n^(tau/2)
        product = n ** (tau_n // 2)
    else:
        # Nếu số lượng ước lẻ (n là số chính phương): n^(tau/2) = n^(tau//2) * căn bậc 2 của n
        product = (n ** (tau_n // 2)) * math.isqrt(n)

    return product


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    try:
        N = int(input("Nhập vào số nguyên dương N: "))
        if N <= 0:
            print("Vui lòng nhập số nguyên dương lớn hơn 0!")
        else:
            ket_qua = product_of_divisors_fast(N)
            print(
                f"Tích các ước số của {N} (tính theo công thức nhanh) là: {ket_qua}")

    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")
