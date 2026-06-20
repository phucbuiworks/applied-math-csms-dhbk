import math


def find_divisors(n):
    divisors = []
    # Chỉ cần duyệt từ 1 đến phần nguyên căn bậc hai của N
    limit = math.isqrt(n)

    for i in range(1, limit + 1):
        if n % i == 0:
            divisors.append(i)  # Thêm ước số thứ nhất

            # Tránh trường hợp thêm trùng ước số (ví dụ: N = 36, i = 6 thì N//i cũng là 6)
            if i != n // i:
                divisors.append(n // i)  # Thêm ước số thứ hai

    # Sắp xếp lại danh sách các ước số từ bé đến lớn cho dễ nhìn
    divisors.sort()
    return divisors


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    try:
        N = int(input("Nhập vào số nguyên N (N > 0): "))
        if N <= 0:
            print("Vui lòng nhập số nguyên dương lớn hơn 0!")
        else:
            # Lấy danh sách các ước
            divisors_list = find_divisors(N)

            # Đếm số lượng các ước (tương đương hàm tau(n) trong tài liệu)
            count = len(divisors_list)

            print(f"\nSố lượng các ước số của {N} là: {count}")
            print(f"Danh sách các ước số của {N} là: {divisors_list}")

    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")
