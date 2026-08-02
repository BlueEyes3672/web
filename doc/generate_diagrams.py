import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Set global matplotlib font & design settings
plt.rcParams['font.sans-serif'] = ['Arial', 'Segoe UI', 'DejaVu Sans']
plt.rcParams['axes.edgecolor'] = '#cccccc'
plt.rcParams['axes.linewidth'] = 0.8

output_dir = r"c:\Users\admin\Desktop\22\doc\images"
os.makedirs(output_dir, exist_ok=True)

# ----------------------------------------------------
# 1. HÌNH 1.1: SƠ ĐỒ NGUYÊN LÝ HỆ THỐNG
# ----------------------------------------------------
def draw_fig_1_1():
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')

    # Color Palette
    bg_box = '#F0F4F8'
    border_color = '#1E3A8A'
    font_color = '#1E293B'
    accent_blue = '#2563EB'
    accent_teal = '#0D9488'
    accent_purple = '#7C3AED'

    # Title inside diagram
    ax.text(5, 5.6, "SƠ ĐỒ NGUYÊN LÝ HỆ THỐNG HỆ CHUYÊN GIA", 
            ha='center', va='center', fontsize=12, fontweight='bold', color='#0F172A')

    # Nodes definition: (x, y, w, h, text, bg, border)
    nodes = {
        'ui': (0.6, 3.2, 2.0, 1.2, "Giao diện\nngười dùng\n(Frontend)", '#DBEAFE', '#2563EB'),
        'wm': (3.6, 3.2, 2.0, 1.2, "Bộ nhớ làm việc\n(Working Memory)", '#FEF3C7', '#D97706'),
        'ie': (6.6, 3.2, 2.0, 1.2, "Bộ máy suy diễn\n(Inference Engine)", '#DCFCE7', '#16A34A'),
        'rb': (6.6, 4.8, 2.0, 0.8, "Cơ sở tri thức\n(rules.json)", '#F3E8FF', '#9333EA'),
        'db': (6.6, 1.4, 2.0, 1.0, "CSDL MySQL\n(Catalog Laptops)", '#E0F2FE', '#0284C7'),
        'ef': (3.6, 1.4, 2.0, 1.0, "Mô-đun giải thích\n(Explanation)", '#FCE7F3', '#DB2777'),
    }

    for key, (x, y, w, h, txt, fill, stroke) in nodes.items():
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1", 
                                      linewidth=1.5, edgecolor=stroke, facecolor=fill)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h/2, txt, ha='center', va='center', 
                fontsize=9.5, fontweight='bold', color='#1E293B')

    # Arrows
    arrow_props = dict(arrowstyle="-|>", color='#475569', lw=1.8, mutation_scale=15)
    bidir_props = dict(arrowstyle="<|-|>", color='#475569', lw=1.8, mutation_scale=15)

    # 1. UI -> WM
    ax.annotate("", xy=(3.5, 3.8), xytext=(2.7, 3.8), arrowprops=arrow_props)
    ax.text(3.1, 4.0, "Gửi facts", ha='center', fontsize=8, color='#475569')

    # 2. WM <-> IE
    ax.annotate("", xy=(6.5, 3.8), xytext=(5.7, 3.8), arrowprops=bidir_props)
    ax.text(6.1, 4.0, "Cập nhật / Đọc", ha='center', fontsize=8, color='#475569')

    # 3. RB -> IE
    ax.annotate("", xy=(7.6, 4.4), xytext=(7.6, 4.7), arrowprops=arrow_props)

    # 4. IE -> DB
    ax.annotate("", xy=(7.6, 2.5), xytext=(7.6, 3.1), arrowprops=arrow_props)
    ax.text(8.3, 2.8, "Truy vấn\nlaptop", ha='left', va='center', fontsize=8, color='#475569')

    # 5. WM -> EF
    ax.annotate("", xy=(4.6, 2.5), xytext=(4.6, 3.1), arrowprops=arrow_props)

    # 6. IE -> EF
    ax.annotate("", xy=(5.7, 1.9), xytext=(6.5, 1.9), arrowprops=arrow_props)

    # 7. EF -> UI
    ax.annotate("", xy=(1.6, 3.1), xytext=(3.5, 1.9), 
                arrowprops=dict(arrowstyle="-|>", color='#DB2777', lw=1.8, mutation_scale=15, connectionstyle="arc3,rad=0.2"))
    ax.text(2.3, 2.1, "Kết quả &\nGiải thích", ha='center', fontsize=8, fontweight='bold', color='#BE185D')

    plt.tight_layout()
    path = os.path.join(output_dir, "fig_1_1_nguyen_ly.png")
    plt.savefig(path, bbox_inches='tight', dpi=300)
    plt.close()
    print("Saved:", path)


# ----------------------------------------------------
# 2. HÌNH 2.1: LƯU ĐỒ SUY DIỄN TIẾN VÀ TẠO KHUYẾN NGHỊ
# ----------------------------------------------------
def draw_fig_2_1():
    fig, ax = plt.subplots(figsize=(8, 10), dpi=300)
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 10)
    ax.axis('off')

    ax.text(4, 9.6, "LƯU ĐỒ SUY DIỄN TIẾN VÀ TẠO KHUYẾN NGHỊ", 
            ha='center', va='center', fontsize=12, fontweight='bold', color='#0F172A')

    # Node definitions (x_center, y_center, shape, text, fill, stroke)
    # Shape types: 'ellipse', 'rect', 'diamond'
    
    nodes = [
        (4, 8.9, 'ellipse', "BẮT ĐẦU: Nhận facts từ form", '#E0F2FE', '#0284C7'),
        (4, 8.0, 'rect', "Khởi tạo Working Memory & Nạp rules.json", '#F1F5F9', '#475569'),
        (4, 6.7, 'diamond', "Còn luật khớp\nchưa fire?", '#FEF3C7', '#D97706'),
        (1.8, 6.7, 'rect', "ConflictResolver chọn 1 luật\nCập nhật THEN vào Working Memory", '#DCFCE7', '#16A34A'),
        (4, 5.2, 'rect', "Tính Certainty Factor (CF) trung bình", '#F3E8FF', '#9333EA'),
        (4, 4.0, 'rect', "Truy vấn MySQL Catalog\n(Áp dụng cơ chế Fallback theo budget/brand)", '#E0F2FE', '#0284C7'),
        (4, 2.8, 'rect', "Xếp hạng ứng viên (Recommended + Runners)", '#FCE7F3', '#DB2777'),
        (4, 1.6, 'rect', "ExplanationFacility tổng hợp lời giải thích", '#FFF7ED', '#EA580C'),
        (4, 0.5, 'ellipse', "KẾT THÚC: Trả kết quả JSON về Frontend", '#DCFCE7', '#16A34A'),
    ]

    for (xc, yc, shape, txt, fill, stroke) in nodes:
        if shape == 'ellipse':
            rect = patches.FancyBboxPatch((xc - 1.8, yc - 0.3), 3.6, 0.6, boxstyle="round,pad=0.2",
                                          facecolor=fill, edgecolor=stroke, linewidth=1.5)
        elif shape == 'rect':
            rect = patches.FancyBboxPatch((xc - 1.8, yc - 0.4), 3.6, 0.8, boxstyle="round,pad=0.1",
                                          facecolor=fill, edgecolor=stroke, linewidth=1.5)
        elif shape == 'diamond':
            # Drawing diamond using Polygon
            poly = patches.Polygon([[xc, yc+0.5], [xc+1.4, yc], [xc, yc-0.5], [xc-1.4, yc]],
                                   facecolor=fill, edgecolor=stroke, linewidth=1.5)
            ax.add_patch(poly)
            ax.text(xc, yc, txt, ha='center', va='center', fontsize=9, fontweight='bold', color='#1E293B')
            continue
        ax.add_patch(rect)
        ax.text(xc, yc, txt, ha='center', va='center', fontsize=9, fontweight='bold', color='#1E293B')

    arrow_props = dict(arrowstyle="-|>", color='#334155', lw=1.8, mutation_scale=14)

    # Connecting arrows
    ax.annotate("", xy=(4, 8.4), xytext=(4, 8.6), arrowprops=arrow_props)
    ax.annotate("", xy=(4, 7.2), xytext=(4, 7.6), arrowprops=arrow_props)
    
    # Diamond YES branch (to left)
    ax.annotate("", xy=(3.6, 6.7), xytext=(5.4, 6.7), arrowprops=dict(arrowstyle="-", color='#16A34A', lw=1.5))
    ax.annotate("", xy=(1.8, 7.1), xytext=(1.8, 6.7), arrowprops=dict(arrowstyle="-", color='#16A34A', lw=1.5))
    ax.annotate("", xy=(4, 7.8), xytext=(1.8, 7.5), arrowprops=arrow_props)
    ax.text(2.7, 6.85, "Có (Fire rule)", ha='center', fontsize=8.5, fontweight='bold', color='#16A34A')

    # Diamond NO branch (down)
    ax.annotate("", xy=(4, 5.6), xytext=(4, 6.2), arrowprops=arrow_props)
    ax.text(4.15, 5.9, "Không", ha='left', fontsize=8.5, fontweight='bold', color='#D97706')

    # Flow downwards
    ax.annotate("", xy=(4, 4.4), xytext=(4, 4.8), arrowprops=arrow_props)
    ax.annotate("", xy=(4, 3.2), xytext=(4, 3.6), arrowprops=arrow_props)
    ax.annotate("", xy=(4, 2.0), xytext=(4, 2.4), arrowprops=arrow_props)
    ax.annotate("", xy=(4, 0.8), xytext=(4, 1.2), arrowprops=arrow_props)

    plt.tight_layout()
    path = os.path.join(output_dir, "fig_2_1_suy_dien_tien.png")
    plt.savefig(path, bbox_inches='tight', dpi=300)
    plt.close()
    print("Saved:", path)


# ----------------------------------------------------
# 3. HÌNH 3.1: KIẾN TRÚC MVC VÀ LUỒNG DỮ LIỆU
# ----------------------------------------------------
def draw_fig_3_1():
    fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6.5)
    ax.axis('off')

    ax.text(5, 6.1, "KIẾN TRÚC MVC VÀ LUỒNG DỮ LIỆU CỦA HỆ THỐNG", 
            ha='center', va='center', fontsize=12, fontweight='bold', color='#0F172A')

    # Layer boxes (background containers)
    layers = [
        ("VIEW LAYER (Frontend)", 0.5, 3.6, 2.6, 2.0, '#EFF6FF', '#93C5FD'),
        ("CONTROLLER LAYER", 3.7, 3.6, 2.6, 2.0, '#F0FDF4', '#86EFAC'),
        ("MODEL LAYER", 6.9, 3.6, 2.6, 2.0, '#FAF5FF', '#D8B4FE'),
        ("DATA LAYER", 5.3, 0.6, 4.2, 1.8, '#FFF7ED', '#FDBA74')
    ]

    for title, x, y, w, h, bg, border in layers:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1", 
                                      facecolor=bg, edgecolor=border, linewidth=1.5, linestyle='--')
        ax.add_patch(rect)
        ax.text(x + 0.2, y + h - 0.25, title, ha='left', va='center', fontsize=8.5, fontweight='bold', color='#334155')

    # Components inside layers
    # View
    rect = patches.FancyBboxPatch((0.7, 4.6), 2.2, 0.7, boxstyle="round,pad=0.05", facecolor='#DBEAFE', edgecolor='#2563EB')
    ax.add_patch(rect)
    ax.text(1.8, 4.95, "templates/*.html\n(HTML Shell)", ha='center', va='center', fontsize=8, fontweight='bold')

    rect = patches.FancyBboxPatch((0.7, 3.8), 2.2, 0.7, boxstyle="round,pad=0.05", facecolor='#DBEAFE', edgecolor='#2563EB')
    ax.add_patch(rect)
    ax.text(1.8, 4.15, "static/js/main.js\n(Fetch & DOM Render)", ha='center', va='center', fontsize=8, fontweight='bold')

    # Controller
    rect = patches.FancyBboxPatch((3.9, 4.6), 2.2, 0.7, boxstyle="round,pad=0.05", facecolor='#DCFCE7', edgecolor='#16A34A')
    ax.add_patch(rect)
    ax.text(5.0, 4.95, "HTML Controllers\n(recommend/compare)", ha='center', va='center', fontsize=8, fontweight='bold')

    rect = patches.FancyBboxPatch((3.9, 3.8), 2.2, 0.7, boxstyle="round,pad=0.05", facecolor='#DCFCE7', edgecolor='#16A34A')
    ax.add_patch(rect)
    ax.text(5.0, 4.15, "API Controller\n(api_controller.py)", ha='center', va='center', fontsize=8, fontweight='bold')

    # Model
    rect = patches.FancyBboxPatch((7.1, 4.6), 2.2, 0.7, boxstyle="round,pad=0.05", facecolor='#F3E8FF', edgecolor='#9333EA')
    ax.add_patch(rect)
    ax.text(8.2, 4.95, "InferenceEngine\n(Forward Chaining)", ha='center', va='center', fontsize=8, fontweight='bold')

    rect = patches.FancyBboxPatch((7.1, 3.8), 2.2, 0.7, boxstyle="round,pad=0.05", facecolor='#F3E8FF', edgecolor='#9333EA')
    ax.add_patch(rect)
    ax.text(8.2, 4.15, "Database Model\n(PyMySQL Access)", ha='center', va='center', fontsize=8, fontweight='bold')

    # Data
    rect = patches.FancyBboxPatch((5.5, 0.8), 1.7, 0.8, boxstyle="round,pad=0.05", facecolor='#FFEDD5', edgecolor='#EA580C')
    ax.add_patch(rect)
    ax.text(6.35, 1.2, "rules.json\n(Tập luật IF-THEN)", ha='center', va='center', fontsize=8, fontweight='bold')

    rect = patches.FancyBboxPatch((7.5, 0.8), 1.7, 0.8, boxstyle="round,pad=0.05", facecolor='#FFEDD5', edgecolor='#EA580C')
    ax.add_patch(rect)
    ax.text(8.35, 1.2, "MySQL DB\n(Bảng laptops)", ha='center', va='center', fontsize=8, fontweight='bold')

    # Arrows
    arrow_props = dict(arrowstyle="-|>", color='#1E293B', lw=1.5, mutation_scale=12)

    # HTML Controller -> View
    ax.annotate("", xy=(2.9, 4.95), xytext=(3.9, 4.95), arrowprops=arrow_props)
    ax.text(3.4, 5.1, "render", ha='center', fontsize=7.5, color='#475569')

    # View JS -> API Controller
    ax.annotate("", xy=(3.9, 4.15), xytext=(2.9, 4.15), arrowprops=arrow_props)
    ax.text(3.4, 4.3, "fetch JSON", ha='center', fontsize=7.5, color='#2563EB', fontweight='bold')

    # API Controller -> Models
    ax.annotate("", xy=(7.1, 4.95), xytext=(6.1, 4.15), arrowprops=arrow_props)
    ax.annotate("", xy=(7.1, 4.15), xytext=(6.1, 4.15), arrowprops=arrow_props)
    ax.text(6.6, 4.6, "gọi Model", ha='center', fontsize=7.5, color='#475569')

    # Models -> Data Layer
    ax.annotate("", xy=(6.35, 1.6), xytext=(8.2, 3.8), arrowprops=arrow_props)
    ax.annotate("", xy=(8.35, 1.6), xytext=(8.2, 3.8), arrowprops=arrow_props)
    ax.text(7.6, 2.5, "Đọc tri thức\n& SQL Query", ha='center', fontsize=7.5, color='#EA580C')

    plt.tight_layout()
    path = os.path.join(output_dir, "fig_3_1_kientruc_mvc.png")
    plt.savefig(path, bbox_inches='tight', dpi=300)
    plt.close()
    print("Saved:", path)


# ----------------------------------------------------
# 4. HÌNH 3.2: QUY TRÌNH XÂY DỰNG VÀ KIỂM CHỨNG TẬP LUẬT
# ----------------------------------------------------
def draw_fig_3_2():
    fig, ax = plt.subplots(figsize=(9, 5), dpi=300)
    ax.set_xlim(0, 9)
    ax.set_ylim(0, 5)
    ax.axis('off')

    ax.text(4.5, 4.6, "QUY TRÌNH XÂY DỰNG VÀ KIỂM CHỨNG TẬP LUẬT", 
            ha='center', va='center', fontsize=12, fontweight='bold', color='#0F172A')

    steps = [
        (0.5, 2.4, "1. Xác định\nnhu cầu tư vấn", '#E0F2FE', '#0284C7'),
        (2.1, 2.4, "2. Chốt thuộc tính\nForm (facts)", '#FEF3C7', '#D97706'),
        (3.7, 2.4, "3. Soạn luật IF-THEN\n(assign CF, explain)", '#F3E8FF', '#9333EA'),
        (5.3, 2.4, "4. Đối chiếu giá trị\nvới UI & API", '#DCFCE7', '#16A34A'),
        (6.9, 2.4, "5. Kiểm thử\nsuy diễn", '#FCE7F3', '#DB2777'),
    ]

    for x, y, txt, fill, stroke in steps:
        rect = patches.FancyBboxPatch((x, y), 1.3, 1.2, boxstyle="round,pad=0.1", 
                                      facecolor=fill, edgecolor=stroke, linewidth=1.5)
        ax.add_patch(rect)
        ax.text(x + 0.65, y + 0.6, txt, ha='center', va='center', fontsize=8.5, fontweight='bold', color='#1E293B')

    arrow_props = dict(arrowstyle="-|>", color='#334155', lw=1.5, mutation_scale=12)

    # Forward arrows
    ax.annotate("", xy=(2.1, 3.0), xytext=(1.8, 3.0), arrowprops=arrow_props)
    ax.annotate("", xy=(3.7, 3.0), xytext=(3.4, 3.0), arrowprops=arrow_props)
    ax.annotate("", xy=(5.3, 3.0), xytext=(5.0, 3.0), arrowprops=arrow_props)
    ax.annotate("", xy=(6.9, 3.0), xytext=(6.6, 3.0), arrowprops=arrow_props)

    # Feedback / Adjustment loop
    # From Step 5 (Kiểm thử) down and back to Step 3 / Step 4 (Soạn/Sửa luật)
    rect_adjust = patches.FancyBboxPatch((4.5, 0.4), 2.2, 0.8, boxstyle="round,pad=0.1", 
                                         facecolor='#FFF7ED', edgecolor='#EA580C', linewidth=1.5)
    ax.add_patch(rect_adjust)
    ax.text(5.6, 0.8, "6. Điều chỉnh luật\n(khi kết quả chưa chuẩn)", ha='center', va='center', fontsize=8.5, fontweight='bold', color='#C2410C')

    # Arrow from 5 to 6
    ax.annotate("", xy=(5.6, 1.2), xytext=(7.55, 2.4), 
                arrowprops=dict(arrowstyle="-|>", color='#EA580C', lw=1.5, mutation_scale=12, connectionstyle="arc3,rad=0.3"))
    # Arrow from 6 back to 3
    ax.annotate("", xy=(4.35, 2.4), xytext=(5.6, 1.2), 
                arrowprops=dict(arrowstyle="-|>", color='#EA580C', lw=1.5, mutation_scale=12, connectionstyle="arc3,rad=0.3"))

    plt.tight_layout()
    path = os.path.join(output_dir, "fig_3_2_quy_trinh_luat.png")
    plt.savefig(path, bbox_inches='tight', dpi=300)
    plt.close()
    print("Saved:", path)


# ----------------------------------------------------
# 5. HÌNH 3.3: SƠ ĐỒ DỮ LIỆU BẢNG LAPTOPS TRONG MYSQL
# ----------------------------------------------------
def draw_fig_3_3():
    fig, ax = plt.subplots(figsize=(8, 7), dpi=300)
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 7)
    ax.axis('off')

    ax.text(4, 6.6, "CẤU TRÚC BẢNG LAPTOPS TRONG MYSQL", 
            ha='center', va='center', fontsize=12, fontweight='bold', color='#0F172A')

    # Table Container Box
    rect_table = patches.FancyBboxPatch((1.5, 0.5), 5.0, 5.7, boxstyle="round,pad=0.1", 
                                        facecolor='#FFFFFF', edgecolor='#0284C7', linewidth=2.0)
    ax.add_patch(rect_table)

    # Table Header Banner
    rect_hdr = patches.Rectangle((1.5, 5.6), 5.0, 0.6, facecolor='#0284C7', edgecolor='#0284C7')
    ax.add_patch(rect_hdr)
    ax.text(4.0, 5.9, "TABLE: laptops (Catalog Sản Phẩm)", ha='center', va='center', 
            fontsize=11, fontweight='bold', color='#FFFFFF')

    # Columns list
    cols = [
        ("id", "VARCHAR(64)", "PRIMARY KEY (Khóa chính)"),
        ("name", "VARCHAR(255)", "Tên máy laptop"),
        ("brand", "VARCHAR(64)", "Hãng sản xuất (ASUS, Acer, ...)"),
        ("cpu", "VARCHAR(255)", "Thông tin vi xử lý CPU"),
        ("gpu", "VARCHAR(255)", "Thông tin card đồ họa GPU"),
        ("ram", "VARCHAR(64)", "Dung lượng RAM (8GB, 16GB, ...)"),
        ("ssd", "VARCHAR(64)", "Dung lượng ổ cứng SSD"),
        ("screen", "DECIMAL(4,1)", "Kích thước màn hình (inch)"),
        ("battery", "INT", "Thời lượng pin ước tính (giờ)"),
        ("price", "DECIMAL(6,2)", "Giá bán (triệu VNĐ)"),
        ("category", "VARCHAR(64)", "Phân loại (Gaming, Office, ...)"),
        ("image", "VARCHAR(512)", "Đường dẫn ảnh sản phẩm"),
        ("link", "VARCHAR(512)", "Đường dẫn tham khảo"),
    ]

    start_y = 5.3
    row_h = 0.36

    for idx, (col, dtype, desc) in enumerate(cols):
        cur_y = start_y - idx * row_h
        bg_color = '#F0F9FF' if idx % 2 == 0 else '#FFFFFF'
        
        row_rect = patches.Rectangle((1.55, cur_y - 0.15), 4.9, 0.32, facecolor=bg_color, edgecolor='none')
        ax.add_patch(row_rect)

        # Highlight Primary Key
        if "PRIMARY KEY" in desc:
            col_txt = f"🔑 {col}"
            color_txt = '#0369A1'
            fw = 'bold'
        else:
            col_txt = f"  • {col}"
            color_txt = '#1E293B'
            fw = 'normal'

        ax.text(1.7, cur_y, col_txt, ha='left', va='center', fontsize=9, fontweight=fw, color=color_txt)
        ax.text(3.3, cur_y, dtype, ha='left', va='center', fontsize=8.5, color='#475569', fontfamily='monospace')
        ax.text(4.7, cur_y, desc, ha='left', va='center', fontsize=8, color='#64748B')

    plt.tight_layout()
    path = os.path.join(output_dir, "fig_3_3_so_do_laptops.png")
    plt.savefig(path, bbox_inches='tight', dpi=300)
    plt.close()
    print("Saved:", path)


if __name__ == "__main__":
    draw_fig_1_1()
    draw_fig_2_1()
    draw_fig_3_1()
    draw_fig_3_2()
    draw_fig_3_3()
    print("All 5 diagrams successfully drawn and saved!")
