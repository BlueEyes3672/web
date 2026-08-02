import os
from PIL import Image, ImageDraw, ImageFont

output_dir = r"c:\Users\admin\Desktop\22\doc\images"
os.makedirs(output_dir, exist_ok=True)

# Load font
try:
    # Try system fonts on Windows
    font_large = ImageFont.truetype("arialbd.ttf", 22)
    font_med = ImageFont.truetype("arialbd.ttf", 16)
    font_small = ImageFont.truetype("arial.ttf", 14)
    font_small_bold = ImageFont.truetype("arialbd.ttf", 14)
    font_code = ImageFont.truetype("consola.ttf", 14)
except Exception:
    font_large = ImageFont.load_default()
    font_med = ImageFont.load_default()
    font_small = ImageFont.load_default()
    font_small_bold = ImageFont.load_default()
    font_code = ImageFont.load_default()

def draw_arrow(draw, start, end, color='#334155', width=3, arrow_size=12):
    x1, y1 = start
    x2, y2 = end
    draw.line([start, end], fill=color, width=width)
    import math
    angle = math.atan2(y2 - y1, x2 - x1)
    # Arrow head
    p1 = (x2 - arrow_size * math.cos(angle - math.pi/6), y2 - arrow_size * math.sin(angle - math.pi/6))
    p2 = (x2 - arrow_size * math.cos(angle + math.pi/6), y2 - arrow_size * math.sin(angle + math.pi/6))
    draw.polygon([end, p1, p2], fill=color)

def draw_box(draw, bbox, fill, outline, text, font, text_color='#1E293B', radius=10, width=2):
    draw.rounded_rectangle(bbox, radius=radius, fill=fill, outline=outline, width=width)
    # Center text
    lines = text.split('\n')
    line_heights = [font.getbbox(line)[3] - font.getbbox(line)[1] for line in lines]
    total_h = sum(line_heights) + (len(lines)-1)*4
    
    y_start = bbox[1] + (bbox[3] - bbox[1] - total_h) / 2
    for line in lines:
        w = font.getbbox(line)[2] - font.getbbox(line)[0]
        x = bbox[0] + (bbox[2] - bbox[0] - w) / 2
        draw.text((x, y_start), line, fill=text_color, font=font)
        y_start += (font.getbbox(line)[3] - font.getbbox(line)[1]) + 4

# ----------------------------------------------------
# 1. HÌNH 1.1: SƠ ĐỒ NGUYÊN LÝ HỆ THỐNG
# ----------------------------------------------------
def draw_fig_1_1():
    img = Image.new('RGB', (1000, 600), '#FFFFFF')
    draw = ImageDraw.Draw(img)

    # Title
    draw.text((500 - font_large.getbbox("SƠ ĐỒ NGUYÊN LÝ HỆ THỐNG HỆ CHUYÊN GIA")[2]/2, 30), 
              "SƠ ĐỒ NGUYÊN LÝ HỆ THỐNG HỆ CHUYÊN GIA", fill='#0F172A', font=font_large)

    boxes = {
        'ui': ((60, 300, 240, 420), '#DBEAFE', '#2563EB', "Giao diện\nngười dùng\n(Frontend)"),
        'wm': ( (380, 300, 580, 420), '#FEF3C7', '#D97706', "Bộ nhớ làm việc\n(Working Memory)"),
        'ie': ((720, 300, 920, 420), '#DCFCE7', '#16A34A', "Bộ máy suy diễn\n(Inference Engine)"),
        'rb': ((720, 120, 920, 220), '#F3E8FF', '#9333EA', "Cơ sở tri thức\n(rules.json)"),
        'db': ((720, 470, 920, 560), '#E0F2FE', '#0284C7', "CSDL MySQL\n(Catalog Laptops)"),
        'ef': ((380, 470, 580, 560), '#FCE7F3', '#DB2777', "Mô-đun giải thích\n(Explanation)"),
    }

    for k, (bbox, fill, outline, txt) in boxes.items():
        draw_box(draw, bbox, fill, outline, txt, font_small_bold)

    # Arrows
    draw_arrow(draw, (240, 360), (380, 360))
    draw.text((270, 335), "Gửi facts", fill='#475569', font=font_small)

    # Bi-directional WM <-> IE
    draw_arrow(draw, (580, 350), (720, 350))
    draw_arrow(draw, (720, 370), (580, 370))
    draw.text((600, 320), "Đọc / Cập nhật", fill='#475569', font=font_small)

    # RB -> IE
    draw_arrow(draw, (820, 220), (820, 300))

    # IE -> DB
    draw_arrow(draw, (820, 420), (820, 470))
    draw.text((830, 435), "Query", fill='#475569', font=font_small)

    # WM -> EF
    draw_arrow(draw, (480, 420), (480, 470))

    # IE -> EF
    draw_arrow(draw, (720, 515), (580, 515))

    # EF -> UI
    draw_arrow(draw, (380, 515), (150, 420), color='#DB2777')
    draw.text((210, 475), "Kết quả & Giải thích", fill='#BE185D', font=font_small_bold)

    img.save(os.path.join(output_dir, "fig_1_1_nguyen_ly.png"))
    print("Saved fig_1_1")

# ----------------------------------------------------
# 2. HÌNH 2.1: LƯU ĐỒ SUY DIỄN TIẾN VÀ TẠO KHUYẾN NGHỊ
# ----------------------------------------------------
def draw_fig_2_1():
    img = Image.new('RGB', (800, 1000), '#FFFFFF')
    draw = ImageDraw.Draw(img)

    draw.text((400 - font_large.getbbox("LƯU ĐỒ SUY DIỄN TIẾN VÀ TẠO KHUYẾN NGHỊ")[2]/2, 25), 
              "LƯU ĐỒ SUY DIỄN TIẾN VÀ TẠO KHUYẾN NGHỊ", fill='#0F172A', font=font_large)

    nodes = [
        ((220, 90, 580, 150), '#E0F2FE', '#0284C7', "BẮT ĐẦU: Nhận facts từ form", 25),
        ((220, 190, 580, 260), '#F1F5F9', '#475569', "Khởi tạo Working Memory & Nạp rules.json", 10),
        ((220, 310, 580, 390), '#FEF3C7', '#D97706', "Còn luật khớp chưa fire?", 10),
        ((220, 440, 580, 510), '#F3E8FF', '#9333EA', "Tính Certainty Factor (CF) trung bình", 10),
        ((220, 560, 580, 630), '#E0F2FE', '#0284C7', "Truy vấn MySQL Catalog (với Fallback)", 10),
        ((220, 680, 580, 750), '#FCE7F3', '#DB2777', "Xếp hạng ứng viên (Recommended + Runners)", 10),
        ((220, 800, 580, 870), '#FFF7ED', '#EA580C', "ExplanationFacility tổng hợp lời giải thích", 10),
        ((220, 910, 580, 970), '#DCFCE7', '#16A34A', "KẾT THÚC: Trả kết quả JSON về Frontend", 25),
    ]

    for bbox, fill, outline, txt, rad in nodes:
        draw_box(draw, bbox, fill, outline, txt, font_small_bold, radius=rad)

    # Loop node on left
    bbox_loop = (40, 320, 180, 380)
    draw_box(draw, bbox_loop, '#DCFCE7', '#16A34A', "Chọn 1 luật\nCập nhật THEN", font_small, radius=8)

    # Connecting arrows
    draw_arrow(draw, (400, 150), (400, 190))
    draw_arrow(draw, (400, 260), (400, 310))

    # Diamond YES -> Loop
    draw_arrow(draw, (220, 350), (180, 350), color='#16A34A')
    draw_arrow(draw, (110, 320), (110, 225), color='#16A34A')
    draw_arrow(draw, (110, 225), (220, 225), color='#16A34A')
    draw.text((185, 330), "Có", fill='#16A34A', font=font_small_bold)

    # Diamond NO -> Down
    draw_arrow(draw, (400, 390), (400, 440))
    draw.text((410, 405), "Không", fill='#D97706', font=font_small_bold)

    draw_arrow(draw, (400, 510), (400, 560))
    draw_arrow(draw, (400, 630), (400, 680))
    draw_arrow(draw, (400, 750), (400, 800))
    draw_arrow(draw, (400, 870), (400, 910))

    img.save(os.path.join(output_dir, "fig_2_1_suy_dien_tien.png"))
    print("Saved fig_2_1")

# ----------------------------------------------------
# 3. HÌNH 3.1: KIẾN TRÚC MVC VÀ LUỒNG DỮ LIỆU
# ----------------------------------------------------
def draw_fig_3_1():
    img = Image.new('RGB', (1000, 650), '#FFFFFF')
    draw = ImageDraw.Draw(img)

    draw.text((500 - font_large.getbbox("KIẾN TRÚC MVC VÀ LUỒNG DỮ LIỆU CỦA HỆ THỐNG")[2]/2, 25), 
              "KIẾN TRÚC MVC VÀ LUỒNG DỮ LIỆU CỦA HỆ THỐNG", fill='#0F172A', font=font_large)

    # Layers
    layers = [
        ("VIEW LAYER (Frontend)", (40, 100, 300, 420), '#EFF6FF', '#93C5FD'),
        ("CONTROLLER LAYER", (370, 100, 630, 420), '#F0FDF4', '#86EFAC'),
        ("MODEL LAYER", (700, 100, 960, 420), '#FAF5FF', '#D8B4FE'),
        ("DATA LAYER", (530, 470, 960, 610), '#FFF7ED', '#FDBA74')
    ]

    for title, bbox, bg, stroke in layers:
        draw.rounded_rectangle(bbox, radius=12, fill=bg, outline=stroke, width=2)
        draw.text((bbox[0] + 15, bbox[1] + 15), title, fill='#334155', font=font_small_bold)

    # Components
    draw_box(draw, (60, 160, 280, 260), '#DBEAFE', '#2563EB', "templates/*.html\n(HTML Shell)", font_small_bold)
    draw_box(draw, (60, 290, 280, 390), '#DBEAFE', '#2563EB', "static/js/main.js\n(Fetch & DOM Render)", font_small_bold)

    draw_box(draw, (390, 160, 610, 260), '#DCFCE7', '#16A34A', "HTML Controllers\n(recommend/compare)", font_small_bold)
    draw_box(draw, (390, 290, 610, 390), '#DCFCE7', '#16A34A', "API Controller\n(api_controller.py)", font_small_bold)

    draw_box(draw, (720, 160, 940, 260), '#F3E8FF', '#9333EA', "InferenceEngine\n(Forward Chaining)", font_small_bold)
    draw_box(draw, (720, 290, 940, 390), '#F3E8FF', '#9333EA', "Database Model\n(PyMySQL Access)", font_small_bold)

    draw_box(draw, (550, 510, 730, 590), '#FFEDD5', '#EA580C', "rules.json\n(Rulebase)", font_small_bold)
    draw_box(draw, (760, 510, 940, 590), '#FFEDD5', '#EA580C', "MySQL DB\n(Bảng laptops)", font_small_bold)

    # Arrows
    draw_arrow(draw, (390, 210), (280, 210))
    draw.text((310, 190), "render", fill='#475569', font=font_small)

    draw_arrow(draw, (280, 340), (390, 340), color='#2563EB')
    draw.text((300, 315), "fetch JSON", fill='#2563EB', font=font_small_bold)

    draw_arrow(draw, (610, 340), (720, 210))
    draw_arrow(draw, (610, 340), (720, 340))
    draw.text((630, 270), "gọi Model", fill='#475569', font=font_small)

    draw_arrow(draw, (830, 390), (640, 510))
    draw_arrow(draw, (830, 390), (850, 510))
    draw.text((750, 440), "Đọc tri thức\n& Query SQL", fill='#EA580C', font=font_small)

    img.save(os.path.join(output_dir, "fig_3_1_kientruc_mvc.png"))
    print("Saved fig_3_1")

# ----------------------------------------------------
# 4. HÌNH 3.2: QUY TRÌNH XÂY DỰNG VÀ KIỂM CHỨNG TẬP LUẬT
# ----------------------------------------------------
def draw_fig_3_2():
    img = Image.new('RGB', (950, 500), '#FFFFFF')
    draw = ImageDraw.Draw(img)

    draw.text((475 - font_large.getbbox("QUY TRÌNH XÂY DỰNG VÀ KIỂM CHỨNG TẬP LUẬT")[2]/2, 25), 
              "QUY TRÌNH XÂY DỰNG VÀ KIỂM CHỨNG TẬP LUẬT", fill='#0F172A', font=font_large)

    steps = [
        ((30, 200, 180, 310), '#E0F2FE', '#0284C7', "1. Xác định\nnhu cầu tư vấn"),
        ((210, 200, 360, 310), '#FEF3C7', '#D97706', "2. Chốt thuộc tính\nForm (facts)"),
        ((390, 200, 540, 310), '#F3E8FF', '#9333EA', "3. Soạn luật IF-THEN\n(assign CF, explain)"),
        ((570, 200, 720, 310), '#DCFCE7', '#16A34A', "4. Đối chiếu giá trị\nvới UI & API"),
        ((750, 200, 900, 310), '#FCE7F3', '#DB2777', "5. Kiểm thử\nsuy diễn"),
    ]

    for bbox, fill, outline, txt in steps:
        draw_box(draw, bbox, fill, outline, txt, font_small_bold)

    draw_arrow(draw, (180, 255), (210, 255))
    draw_arrow(draw, (360, 255), (390, 255))
    draw_arrow(draw, (540, 255), (570, 255))
    draw_arrow(draw, (720, 255), (750, 255))

    # Loop back box
    draw_box(draw, (480, 370), (750, 450), '#FFF7ED', '#EA580C', "6. Điều chỉnh luật (khi kết quả lệch)", font_small_bold)

    draw_arrow(draw, (825, 310), (615, 370), color='#EA580C')
    draw_arrow(draw, (615, 450), (465, 310), color='#EA580C')

    img.save(os.path.join(output_dir, "fig_3_2_quy_trinh_luat.png"))
    print("Saved fig_3_2")

# ----------------------------------------------------
# 5. HÌNH 3.3: SƠ ĐỒ DỮ LIỆU BẢNG LAPTOPS TRONG MYSQL
# ----------------------------------------------------
def draw_fig_3_3():
    img = Image.new('RGB', (800, 700), '#FFFFFF')
    draw = ImageDraw.Draw(img)

    draw.text((400 - font_large.getbbox("CẤU TRÚC BẢNG LAPTOPS TRONG MYSQL")[2]/2, 20), 
              "CẤU TRÚC BẢNG LAPTOPS TRONG MYSQL", fill='#0F172A', font=font_large)

    # Box outline
    draw.rounded_rectangle((150, 70, 650, 660), radius=12, fill='#FFFFFF', outline='#0284C7', width=2)
    draw.rectangle((150, 70, 650, 130), fill='#0284C7')
    draw.text((400 - font_med.getbbox("TABLE: laptops (Catalog Sản Phẩm)")[2]/2, 85), 
              "TABLE: laptops (Catalog Sản Phẩm)", fill='#FFFFFF', font=font_med)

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

    y = 145
    for idx, (col, dtype, desc) in enumerate(cols):
        bg_col = '#F0F9FF' if idx % 2 == 0 else '#FFFFFF'
        draw.rectangle((155, y, 645, y + 36), fill=bg_col)

        if "PRIMARY KEY" in desc:
            draw.text((170, y + 8), f"🔑 {col}", fill='#0369A1', font=font_small_bold)
        else:
            draw.text((170, y + 8), f"   • {col}", fill='#1E293B', font=font_small)

        draw.text((330, y + 8), dtype, fill='#475569', font=font_code)
        draw.text((470, y + 8), desc, fill='#64748B', font=font_small)
        y += 38

    img.save(os.path.join(output_dir, "fig_3_3_so_do_laptops.png"))
    print("Saved fig_3_3")

if __name__ == "__main__":
    draw_fig_1_1()
    draw_fig_2_1()
    draw_fig_3_1()
    draw_fig_3_2()
    draw_fig_3_3()
    print("All Pillow diagrams generated!")
