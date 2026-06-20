import math

# Hàm in ma trận


def print_matrix(name, matrix):
    print(f"{name} =")
    for row in matrix:
        print("  [" + ", ".join(f"{val:8.4f}" for val in row) + "]")
    print()

# --- 1. PHÂN RÃ CHOLESKY CỔ ĐIỂN (A = L * L^T) ---


def cholesky_classic(A):
    # Khởi tạo ma trận L kích thước 3x3 với toàn số 0
    L = [[0.0] * 3 for _ in range(3)]
    try:
        # Cột 0 (tương ứng cột 1 trong toán học)
        L[0][0] = math.sqrt(A[0][0])
        L[1][0] = A[1][0] / L[0][0]
        L[2][0] = A[2][0] / L[0][0]

        # Cột 1 (tương ứng cột 2)
        L[1][1] = math.sqrt(A[1][1] - L[1][0]**2)
        L[2][1] = (A[2][1] - L[2][0]*L[1][0]) / L[1][1]

        # Cột 2 (tương ứng cột 3)
        L[2][2] = math.sqrt(A[2][2] - (L[2][0]**2 + L[2][1]**2))

        return L
    except ValueError:
        # Lỗi ValueError sẽ xảy ra khi cố tính căn bậc 2 của số âm
        print("LỖI: Ma trận bạn nhập không phải là ma trận xác định dương hoặc không hợp lệ để phân rã Cholesky!")
        return None
    except ZeroDivisionError:
        print("LỖI: Phần tử trên đường chéo bằng 0, không thể chia!")
        return None

# --- 2. PHÂN RÃ CHOLESKY BIẾN THỂ (A = L * D * L^T) ---


def cholesky_variant(L_classic):
    # Trích xuất đường chéo S từ L cổ điển (sử dụng index 0, 1, 2)
    S = [L_classic[0][0], L_classic[1][1], L_classic[2][2]]

    # Tính ma trận D = S^2 (Ma trận đường chéo)
    D = [[0.0] * 3 for _ in range(3)]
    for i in range(3):
        D[i][i] = S[i]**2

    # Tính ma trận L mới (K = L * S^-1) để L có đường chéo là 1
    L_new = [[0.0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            if j <= i:
                L_new[i][j] = L_classic[i][j] / S[j]

    return L_new, D

# --- HÀM NHẬP MA TRẬN 3x3 TỪ BÀN PHÍM ---


def input_matrix_3x3():
    print("Vui lòng nhập ma trận 3x3 (mỗi hàng 3 phần tử, cách nhau bởi dấu cách):")
    A = []
    for i in range(3):
        while True:
            try:
                row_input = input(f"Nhập hàng {i+1}: ")
                row = [float(x) for x in row_input.split()]
                if len(row) != 3:
                    print("  -> Lỗi: Bạn phải nhập đúng 3 số cho mỗi hàng. Thử lại!")
                    continue
                A.append(row)
                break
            except ValueError:
                print("  -> Lỗi: Chỉ được nhập số. Thử lại!")
    return A


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    # Nhập ma trận từ người dùng
    A = input_matrix_3x3()

    print("\n--- MA TRẬN BAN ĐẦU A ---")
    print_matrix("A", A)

    # Thực hiện phân rã Cổ điển
    print("--- 1. PHÂN RÃ CHOLESKY CỔ ĐIỂN (A = L * L^T) ---")
    L_classic = cholesky_classic(A)

    if L_classic:
        print_matrix("L", L_classic)

        # Thực hiện phân rã Biến thể
        print("--- 2. PHÂN RÃ CHOLESKY BIẾN THỂ (A = L_new * D * L_new^T) ---")
        L_new, D = cholesky_variant(L_classic)
        print_matrix("L_new (Đường chéo = 1)", L_new)
        print_matrix("D (Ma trận đường chéo)", D)
