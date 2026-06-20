import math

# Hàm tìm nghịch đảo modulo y_i của z_i theo modulo m_i


def mod_inverse(z, m):
    # Trong Python 3.8+, hàm pow(base, -1, mod) chính là nghịch đảo modulo
    # Dựa trên thuật toán Euclid mở rộng như giáo trình yêu cầu
    return pow(z, -1, m)


def chinese_remainder_theorem(a_list, m_list):
    # Bước 1: Tính M = m1 * m2 * ... * mn
    M = math.prod(m_list)

    x_total = 0
    n = len(a_list)

    # Duyệt qua từng phương trình
    for i in range(n):
        a_i = a_list[i]
        m_i = m_list[i]

        # Bước 2: Tính z_i = M / m_i
        z_i = M // m_i

        # Bước 3: Tìm y_i là nghịch đảo của z_i modulo m_i
        y_i = mod_inverse(z_i, m_i)

        # Bước 4: Cộng dồn vào kết quả
        x_total += a_i * y_i * z_i

    # Nghiệm cuối cùng là x_total modulo M
    return x_total % M, M


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    try:
        n = int(input("Nhập số lượng phương trình n (n >= 4): "))
        if n < 4:
            print("Vui lòng nhập n >= 4 theo yêu cầu đề bài!")
        else:
            a_list = []
            m_list = []

            print("\nNhập các giá trị a_i và m_i cho hệ phương trình x ≡ a_i (mod m_i):")
            for i in range(n):
                a_i = int(input(f"Nhập a_{i+1}: "))
                m_i = int(input(f"Nhập m_{i+1}: "))
                a_list.append(a_i)
                m_list.append(m_i)

            # Kiểm tra xem các modulo có đôi một nguyên tố cùng nhau không
            is_coprime = True
            for i in range(n):
                for j in range(i + 1, n):
                    if math.gcd(m_list[i], m_list[j]) != 1:
                        is_coprime = False
                        break

            if not is_coprime:
                print(
                    "\nCẢNH BÁO: Các modulo không đôi một nguyên tố cùng nhau. Định lý không thể áp dụng trực tiếp!")
            else:
                # Tiến hành giải
                x, M = chinese_remainder_theorem(a_list, m_list)
                print(f"\n--- KẾT QUẢ ---")
                print(f"Nghiệm của hệ phương trình là: x ≡ {x} (mod {M})")
                print(f"Giá trị x nhỏ nhất dương thỏa mãn là: {x}")

    except ValueError:
        print("Vui lòng nhập số nguyên hợp lệ!")
