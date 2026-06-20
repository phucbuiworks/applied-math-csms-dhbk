import numpy as np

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
    return np.array(A)


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    A = input_matrix_3x3()

    print("\n--- MA TRẬN BAN ĐẦU A ---")
    print(np.round(A, 4))

    # Thực hiện phân rã SVD
    # Hàm svd trả về ma trận U, mảng 1 chiều S (chứa các giá trị suy biến) và ma trận V^T
    U, S_1d, Vt = np.linalg.svd(A)

    # Chuyển mảng 1 chiều S_1d thành ma trận đường chéo Sigma (3x3)
    Sigma = np.zeros((3, 3))
    np.fill_diagonal(Sigma, S_1d)

    print("\n--- 1. MA TRẬN U (Vector suy biến trái) ---")
    print(np.round(U, 4))

    print("\n--- 2. MA TRẬN ĐƯỜNG CHÉO \u03A3 (Giá trị suy biến) ---")
    print(np.round(Sigma, 4))

    print("\n--- 3. MA TRẬN V^T (Chuyển vị của Vector suy biến phải) ---")
    print(np.round(Vt, 4))

    print("\n--- 4. KIỂM CHỨNG LẠI TÍCH U * \u03A3 * V^T (Sẽ bằng đúng ma trận A) ---")
    # Sử dụng toán tử @ để nhân ma trận trong NumPy
    A_reconstructed = U @ Sigma @ Vt
    print(np.round(A_reconstructed, 4))
