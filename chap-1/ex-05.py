import math

# --- CÁCH 1: DÙNG VÒNG LẶP TÌM ƯỚC CƠ BẢN ---


def is_perfect_method1(n):
    if n <= 1:
        return False

    sum_proper_divisors = 1  # Luôn có ước số là 1
    limit = math.isqrt(n)

    # Chỉ duyệt từ 2 đến căn bậc hai của n
    for i in range(2, limit + 1):
        if n % i == 0:
            sum_proper_divisors += i
            # Tránh cộng trùng nếu n là số chính phương
            if i != n // i:
                sum_proper_divisors += n // i

    # Kiểm tra tổng các ước thực sự có bằng chính nó không
    return sum_proper_divisors == n

# --- CÁCH 2: DÙNG CÔNG THỨC SIGMA(N) TỪ GIÁO TRÌNH ---


def is_perfect_method2(n):
    if n <= 1:
        return False

    sigma_n = 1
    temp_n = n
    limit = math.isqrt(n)

    # Phân tích ra thừa số nguyên tố
    for p in range(2, limit + 1):
        if temp_n % p == 0:
            alpha = 0
            while temp_n % p == 0:
                alpha += 1
                temp_n //= p
            # Áp dụng công thức cấp số nhân: (p^(alpha + 1) - 1) / (p - 1)
            term = (p ** (alpha + 1) - 1) // (p - 1)
            sigma_n *= term

    if temp_n > 1:
        p = temp_n
        term = (p ** 2 - 1) // (p - 1)
        sigma_n *= term

    # Số hoàn hảo khi tổng tất cả các ước sigma(n) = 2 * n
    return sigma_n == 2 * n


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    try:
        N = int(input("Nhập vào số nguyên dương N: "))
        if N <= 1:
            print("Vui lòng nhập số nguyên dương lớn hơn 1!")
        else:
            print(f"\n--- KIỂM TRA SỐ HOÀN HẢO CHO SỐ {N} ---")

            # Kết quả từ Cách 1
            res1 = is_perfect_method1(N)
            print(
                f"Cách 1 (Vòng lặp tìm ước): {N} {'LÀ' if res1 else 'KHÔNG PHẢI LÀ'} số hoàn hảo.")

            # Kết quả từ Cách 2
            res2 = is_perfect_method2(N)
            print(
                f"Cách 2 (Công thức Sigma): {N} {'LÀ' if res2 else 'KHÔNG PHẢI LÀ'} số hoàn hảo.")

    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")
