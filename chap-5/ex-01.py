import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

# --- 1 & 2. KHỞI TẠO HỆ THỐNG VÀ MA TRẬN CHUYỂN TRẠNG THÁI ---
# Hệ thống có 4 trạng thái
states = ['State 1', 'State 2', 'State 3', 'State 4']

# Ma trận P chứa các xác suất có điều kiện (Tổng mỗi hàng bắt buộc bằng 1)
P = np.array([
    [0.2, 0.5, 0.2, 0.1],
    [0.3, 0.0, 0.4, 0.3],
    [0.4, 0.1, 0.2, 0.3],
    [0.0, 0.6, 0.1, 0.3]
])

# --- 3. HÀM VẼ ĐỒ THỊ CHUỖI MARKOV ---


def draw_markov_graph(P, states):
    print("Đang tạo cửa sổ vẽ đồ thị Markov...")
    G = nx.DiGraph()

    # Thêm các đỉnh và cạnh (kèm trọng số là xác suất > 0) vào đồ thị
    for i, state_from in enumerate(states):
        for j, state_to in enumerate(states):
            prob = P[i, j]
            if prob > 0:
                G.add_edge(state_from, state_to, weight=prob)

    # Cấu hình giao diện đồ thị
    plt.figure(figsize=(8, 6))
    # Cố định layout để các đỉnh không bị nhảy
    pos = nx.spring_layout(G, seed=42)

    # Vẽ các đỉnh và các mũi tên
    nx.draw_networkx_nodes(G, pos, node_color='lightgreen', node_size=3000)
    nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold')
    nx.draw_networkx_edges(G, pos, edge_color='gray', arrows=True,
                           arrowsize=20, connectionstyle='arc3,rad=0.1')

    # Vẽ nhãn xác suất trên các mũi tên
    edge_labels = {(u, v): f'{d["weight"]:.2f}' for u,
                   v, d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(
        G, pos, edge_labels=edge_labels, font_color='red', label_pos=0.3)

    plt.title("Đồ thị Chuỗi Markov (Markov Chain Graph)")
    plt.axis('off')
    plt.show()  # Hiển thị cửa sổ đồ thị

# --- 4. TÍNH TOÁN XÁC SUẤT CHUYỂN TRẠNG THÁI ---


def calculate_probabilities():
    # Vector trạng thái ban đầu: Giả sử hệ thống đang ở Trạng thái 3 (100% = 1.0 tại index 2)
    pi_0 = np.array([0.0, 0.0, 1.0, 0.0])

    print("\n--- TÍNH TOÁN XÁC SUẤT BẰNG NHÂN MA TRẬN ---")
    print(f"Vector ban đầu (Bước 0): {pi_0}")

    # Tính phân phối xác suất bằng cách nhân vector với ma trận P
    pi_1 = pi_0 @ P
    pi_2 = pi_1 @ P
    pi_3 = pi_2 @ P

    print(f"Sau 1 bước chuyển: {pi_1}")
    print(f"Sau 2 bước chuyển: {pi_2}")
    print(f"Sau 3 bước chuyển: {pi_3}")

    print("\n=> TRẢ LỜI CÂU HỎI:")
    print(
        f"- Xác suất hệ thống ở Trạng thái 1 sau 1 bước: {pi_1[0]:.4f} ({pi_1[0]*100:.1f}%)")
    print(
        f"- Xác suất hệ thống ở Trạng thái 1 sau 2 bước: {pi_2[0]:.4f} ({pi_2[0]*100:.1f}%)")
    print(
        f"- Xác suất hệ thống ở Trạng thái 1 sau 3 bước: {pi_3[0]:.4f} ({pi_3[0]*100:.1f}%)")


# --- CHƯƠNG TRÌNH CHÍNH ---
if __name__ == "__main__":
    calculate_probabilities()
    draw_markov_graph(P, states)
