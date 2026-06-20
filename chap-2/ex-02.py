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

    # Bước 1 & 2: Tìm Trị riêng (eigenvalues) và Vector riêng (eigenvectors)
    # Hàm np.linalg.eig tự động giải đa thức đặc trưng và hệ phương trình
    eigenvalues, eigenvectors = np.linalg.eig(A)

    # Bước 3: Khởi tạo ma trận P và D
    D = np.diag(eigenvalues)  # Ma trận đường chéo chứa các trị riêng
    P = eigenvectors         # Ma trận P chứa các cột là vector riêng

    # Kiểm tra xem ma trận có chéo hóa được không (P có khả nghịch không)
    # Rank của P phải bằng 3 đối với ma trận 3x3
    if np.linalg.matrix_rank(P) < 3:
        print("\nLỖI: Ma trận A không thể chéo hóa được vì các vector riêng không độc lập tuyến tính!")
    else:
        # Tính ma trận nghịch đảo của P
        P_inv = np.linalg.inv(P)

        print("\n--- 1. MA TRẬN ĐƯỜNG CHÉO D (Chứa trị riêng) ---")
        print(np.round(D, 4))

        print("\n--- 2. MA TRẬN P (Chứa vector riêng) ---")
        print(np.round(P, 4))

        print("\n--- 3. MA TRẬN P^-1 (Nghịch đảo của P) ---")
        print(np.round(P_inv, 4))

        print("\n--- 4. KIỂM CHỨNG LẠI TÍCH P * D * P^-1 (Sẽ bằng đúng ma trận A) ---")
        A_reconstructed = P @ D @ P_inv
        print(np.round(A_reconstructed, 4))
