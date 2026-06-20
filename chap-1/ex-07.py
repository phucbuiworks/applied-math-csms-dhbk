import math


def list_primes_sieve(n):
    if n < 2:
        return []

    # Tạo mảng sieve, mặc định giả sử tất cả từ 0 đến n là số nguyên tố (True)
    sieve = [True] * (n + 1)

    # Gán cụ thể index 0 và 1 là False vì chúng không phải số nguyên tố
    sieve[0] = False
    sieve[1] = False

    # Thuật toán Sàng Eratosthenes
    limit = math.isqrt(n)
    for x in range(2, limit + 1):
        if sieve[x]:
            # Nếu x là số nguyên tố, đánh dấu các bội số của x là False
            # Bắt đầu từ x*x, với bước nhảy là x
            for u in range(x * x, n + 1, x):
                sieve[u] = False

    # Trích xuất danh sách các vị trí index có giá trị True (chính là số nguyên tố)
    primes = [i for i, is_prime in enumerate(sieve) if is_prime]
    return primes


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    try:
        N = int(input("Nhập vào số nguyên N (N >= 2): "))
        if N < 2:
            print("Không có số nguyên tố nào nhỏ hơn hoặc bằng 1!")
        else:
            # Lấy danh sách các số nguyên tố
            primes_list = list_primes_sieve(N)

            print(f"\nDanh sách các số nguyên tố từ 2 đến {N} là:")
            print(primes_list)
            print(f"-> Tổng cộng có {len(primes_list)} số nguyên tố.")

    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")
