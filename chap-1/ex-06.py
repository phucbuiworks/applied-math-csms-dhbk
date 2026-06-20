import math

# --- CÁCH 1: TÍNH GẦN ĐÚNG BẰNG CÔNG THỨC MẬT ĐỘ ---


def approximate_primes(n):
    # Công thức: n / ln(n)
    if n <= 1:
        return 0
    return int(n / math.log(n))

# --- CÁCH 2: ĐẾM CHÍNH XÁC BẰNG SÀNG ERATOSTHENES ---


def exact_primes_sieve(n):
    if n < 2:
        return 0

    # Tạo mảng sieve, mặc định ban đầu giả sử tất cả là số nguyên tố (True)
    sieve = [True] * (n + 1)

    # Gán False cho index 0 và index 1 (vì 0 và 1 không phải là số nguyên tố)
    sieve[0] = False
    sieve[1] = False

    # Chỉ cần chạy đến phần nguyên căn bậc hai của n
    limit = math.isqrt(n)
    for x in range(2, limit + 1):
        if sieve[x]:
            # Nếu x là số nguyên tố, đánh dấu các bội số của x là False
            # Bắt đầu từ x*x và bước nhảy là x
            for u in range(x * x, n + 1, x):
                sieve[u] = False

    # Đếm số lượng giá trị True trong mảng (chính là số lượng số nguyên tố)
    return sum(sieve)


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    try:
        N = int(input("Nhập vào số nguyên N (N >= 10^6): "))
        if N < 2:
            print("Vui lòng nhập N >= 2!")
        else:
            print(f"\nĐang tính toán cho N = {N}...")

            # Cách 1
            approx_count = approximate_primes(N)
            print(
                f"Cách 1 (Công thức n/ln(n)): Số lượng số nguyên tố gần đúng là ~ {approx_count}")

            # Cách 2
            exact_count = exact_primes_sieve(N)
            print(
                f"Cách 2 (Sàng Eratosthenes): Số lượng số nguyên tố chính xác là = {exact_count}")

            # Tính độ sai số
            diff = abs(exact_count - approx_count)
            print(f"-> Độ chênh lệch giữa thực tế và xấp xỉ là: {diff} số")

    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")
