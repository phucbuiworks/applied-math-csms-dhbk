import math

# --- CÁCH 1: DÙNG CÔNG THỨC ĐỂ TÍNH NHANH SỐ LƯỢNG (PHI HÀM EULER) ---


def euler_totient(n):
    if n <= 1:
        return 0

    phi = 1
    temp_n = n
    limit = math.isqrt(n)

    # Phân tích thừa số nguyên tố và áp dụng công thức từ tài liệu
    for p in range(2, limit + 1):
        if temp_n % p == 0:
            alpha = 0
            while temp_n % p == 0:
                alpha += 1
                temp_n //= p

            # Công thức: p^(alpha - 1) * (p - 1)
            phi *= (p ** (alpha - 1)) * (p - 1)

    # Xử lý thừa số nguyên tố cuối cùng (nếu còn)
    if temp_n > 1:
        p = temp_n
        alpha = 1
        phi *= (p ** (alpha - 1)) * (p - 1)

    return phi

# --- CÁCH 2: DÙNG THUẬT TOÁN EUCLID ĐỂ LIỆT KÊ ---


def list_coprimes(n):
    coprimes = []
    # Duyệt từ 1 đến n-1, kiểm tra xem gcd(i, n) có bằng 1 không
    for i in range(1, n):
        if math.gcd(i, n) == 1:
            coprimes.append(i)
    return coprimes


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    try:
        N = int(input("Nhập vào số nguyên N (N >= 100): "))
        if N < 100:
            print("Vui lòng nhập N >= 100 theo đúng yêu cầu đề bài!")
        else:
            print(f"\nĐang xử lý cho N = {N}...")

            # Tính số lượng dựa trên công thức Toán học
            count_phi = euler_totient(N)

            # Liệt kê danh sách thực tế
            danh_sach = list_coprimes(N)

            print(
                f"\n1. Số lượng các số nguyên tố cùng nhau với {N} là: {count_phi} số (tính bằng Phi hàm Euler).")
            print(f"2. Danh sách các số nguyên tố cùng nhau với {N} là:")
            print(danh_sach)

    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")
