import math
from collections import Counter


def prime_factors(n):
    factors = []
    # Chỉ cần chạy x từ 2 đến phần nguyên căn bậc 2 của n
    limit = math.isqrt(n)

    for x in range(2, limit + 1):
        # Chừng nào n còn chia hết cho x, thì x là một thừa số nguyên tố
        while n % x == 0:
            factors.append(x)
            n //= x  # Cập nhật n bằng cách chia lấy phần nguyên cho x

    # Sau vòng lặp, nếu n vẫn lớn hơn 1 thì đó là thừa số nguyên tố cuối cùng
    if n > 1:
        factors.append(n)

    return factors


def format_exponential(factors):
    # Đếm số lần xuất hiện của mỗi thừa số để viết dưới dạng lũy thừa
    counts = Counter(factors)
    parts = []
    for factor, power in counts.items():
        if power == 1:
            parts.append(str(factor))
        else:
            parts.append(f"{factor}^{power}")
    return " * ".join(parts)


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    try:
        # Nhập vào số nguyên N (N > 1)
        N = int(input("Nhập vào số nguyên N (N > 1): "))
        if N <= 1:
            print("Vui lòng nhập số nguyên lớn hơn 1!")
        else:
            # Lấy danh sách các thừa số
            factors_list = prime_factors(N)

            # In kết quả dạng danh sách (giống ví dụ trong tài liệu)
            print(f"\nDanh sách các thừa số nguyên tố của {N}: {factors_list}")

            # In kết quả dạng tích các lũy thừa
            exponential_form = format_exponential(factors_list)
            print(
                f"Phân tích {N} thành tích các thừa số nguyên tố: N = {exponential_form}")

    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")
