# --- CÁCH 1: THUẬT TOÁN EUCLID (Dùng đệ quy theo giáo trình) ---
def gcd_euclid(a, b):
    # Nếu b = 0 thì a chính là ước chung lớn nhất
    if b == 0:
        return a
    # Nếu không, gọi đệ quy gcd(b, a % b)
    return gcd_euclid(b, a % b)

# --- CÁCH 2: DUYỆT VÒNG LẶP CƠ BẢN ---


def gcd_basic(a, b):
    # Tìm số nhỏ hơn trong 2 số
    limit = min(a, b)

    # Chạy vòng lặp ngược từ số nhỏ hơn về 1
    for i in range(limit, 0, -1):
        # Số đầu tiên chia hết cả a và b là GCD
        if a % i == 0 and b % i == 0:
            return i
    return 1

# --- HÀM TÍNH BỘI CHUNG NHỎ NHẤT (LCM) ---


def find_lcm(a, b, gcd_value):
    # Áp dụng công thức: lcm(a,b) = (a * b) / gcd(a,b)
    # Dùng phép chia nguyên // để kết quả trả về là số nguyên
    return (a * b) // gcd_value


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    try:
        a = int(input("Nhập vào số nguyên dương a: "))
        b = int(input("Nhập vào số nguyên dương b: "))

        if a <= 0 or b <= 0:
            print("Vui lòng nhập số nguyên dương!")
        else:
            print(f"\n--- KẾT QUẢ CHO a = {a}, b = {b} ---")

            # Tính GCD bằng Cách 1
            gcd1 = gcd_euclid(a, b)
            print(
                f"Cách 1 (Thuật toán Euclid): Ước chung lớn nhất GCD({a}, {b}) = {gcd1}")

            # Tính GCD bằng Cách 2
            gcd2 = gcd_basic(a, b)
            print(
                f"Cách 2 (Vòng lặp cơ bản):   Ước chung lớn nhất GCD({a}, {b}) = {gcd2}")

            # Tính LCM (dựa trên kết quả GCD)
            lcm_val = find_lcm(a, b, gcd1)
            print(f"-> Bội chung nhỏ nhất LCM({a}, {b}) = {lcm_val}")

    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")
