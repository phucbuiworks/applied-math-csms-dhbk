import math


def sum_of_divisors_simple(n):
    total_sum = 0
    # Theo tài liệu, chỉ cần duyệt đến phần nguyên căn bậc hai của N
    limit = math.isqrt(n)

    for i in range(1, limit + 1):
        if n % i == 0:
            total_sum += i         # Cộng ước thứ nhất

            if i != n // i:
                # Cộng ước thứ hai đi cặp (tránh cộng trùng nếu N là số chính phương)
                total_sum += n // i

    return total_sum


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    try:
        N = int(input("Nhập vào số nguyên dương N: "))
        if N <= 0:
            print("Vui lòng nhập số nguyên dương lớn hơn 0!")
        else:
            ket_qua = sum_of_divisors_simple(N)
            print(f"Tổng các ước số của {N} là: {ket_qua}")

    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")
