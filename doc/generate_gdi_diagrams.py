import os
import ctypes
from ctypes import wintypes
import struct
import zlib

output_dir = r"c:\Users\admin\Desktop\22\doc\images"
os.makedirs(output_dir, exist_ok=True)

# GDI Win32 API Definitions
gdi32 = ctypes.windll.gdi32
user32 = ctypes.windll.user32

BI_RGB = 0

class BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [
        ('biSize', wintypes.DWORD),
        ('biWidth', wintypes.LONG),
        ('biHeight', wintypes.LONG),
        ('biPlanes', wintypes.WORD),
        ('biBitCount', wintypes.WORD),
        ('biCompression', wintypes.DWORD),
        ('biSizeImage', wintypes.DWORD),
        ('biXPelsPerMeter', wintypes.LONG),
        ('biYPelsPerMeter', wintypes.LONG),
        ('biClrUsed', wintypes.DWORD),
        ('biClrImportant', wintypes.DWORD),
    ]

class BITMAPINFO(ctypes.Structure):
    _fields_ = [
        ('bmiHeader', BITMAPINFOHEADER),
        ('bmiColors', wintypes.DWORD * 3),
    ]

class POINT(ctypes.Structure):
    _fields_ = [('x', wintypes.LONG), ('y', wintypes.LONG)]

class RECT(ctypes.Structure):
    _fields_ = [('left', wintypes.LONG), ('top', wintypes.LONG), ('right', wintypes.LONG), ('bottom', wintypes.LONG)]

def create_gdi_surface(width, height):
    hdc_screen = user32.GetDC(0)
    hdc = gdi32.CreateCompatibleDC(hdc_screen)
    
    bmi = BITMAPINFO()
    bmi.bmiHeader.biSize = ctypes.sizeof(BITMAPINFOHEADER)
    bmi.bmiHeader.biWidth = width
    bmi.bmiHeader.biHeight = -height # top-down
    bmi.bmiHeader.biPlanes = 1
    bmi.bmiHeader.biBitCount = 32
    bmi.bmiHeader.biCompression = BI_RGB
    
    bits = ctypes.c_void_p()
    hbitmap = gdi32.CreateDIBSection(hdc_screen, ctypes.byref(bmi), 0, ctypes.byref(bits), None, 0)
    user32.ReleaseDC(0, hdc_screen)
    
    gdi32.SelectObject(hdc, hbitmap)
    
    # Fill white background
    hbrush_bg = gdi32.CreateSolidBrush(0x00FFFFFF)
    rect = RECT(0, 0, width, height)
    user32.FillRect(hdc, ctypes.byref(rect), hbrush_bg)
    gdi32.DeleteObject(hbrush_bg)
    
    # Enable antialiasing / high quality graphics if possible
    gdi32.SetGraphicsMode(hdc, 2) # GM_ADVANCED
    gdi32.SetBkMode(hdc, 1) # TRANSPARENT
    
    return hdc, hbitmap, bits, width, height

def save_surface_to_png(bits, width, height, filepath):
    # Convert BGRA buffer to PNG
    buffer = ctypes.string_at(bits, width * height * 4)
    
    raw_data = bytearray()
    for y in range(height):
        raw_data.append(0) # Filter type 0
        row_offset = y * width * 4
        for x in range(width):
            b = buffer[row_offset + x*4]
            g = buffer[row_offset + x*4 + 1]
            r = buffer[row_offset + x*4 + 2]
            a = 255
            raw_data.extend([r, g, b, a])
            
    compressed = zlib.compress(bytes(raw_data), 9)
    
    def make_chunk(chunk_type, data):
        length = len(data)
        crc = zlib.crc32(chunk_type + data) & 0xffffffff
        return struct.pack('>I', length) + chunk_type + data + struct.pack('>I', crc)
    
    png_data = bytearray(b'\x89PNG\r\n\x1a\n')
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 6, 0, 0, 0)
    png_data.extend(make_chunk(b'IHDR', ihdr_data))
    png_data.extend(make_chunk(b'IDAT', compressed))
    png_data.extend(make_chunk(b'IEND', b''))
    
    with open(filepath, 'wb') as f:
        f.write(png_data)

def hex_to_bgr(hex_color):
    hex_color = hex_color.lstrip('#')
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)
    return (b << 16) | (g << 8) | r

def draw_gdi_box(hdc, x1, y1, x2, y2, bg_hex, border_hex, text, font_title, font_body, radius=12):
    # Create Pen and Brush
    bgr_bg = hex_to_bgr(bg_hex)
    bgr_border = hex_to_bgr(border_hex)
    
    hpen = gdi32.CreatePen(0, 2, bgr_border)
    hbrush = gdi32.CreateSolidBrush(bgr_bg)
    
    old_pen = gdi32.SelectObject(hdc, hpen)
    old_brush = gdi32.SelectObject(hdc, hbrush)
    
    gdi32.RoundRect(hdc, x1, y1, x2, y2, radius*2, radius*2)
    
    gdi32.SelectObject(hdc, old_pen)
    gdi32.SelectObject(hdc, old_brush)
    gdi32.DeleteObject(hpen)
    gdi32.DeleteObject(hbrush)
    
    # Draw Text
    lines = text.split('\n')
    gdi32.SetTextColor(hdc, 0x001B291E) # Charcoal
    
    total_h = len(lines) * 22
    start_y = y1 + (y2 - y1 - total_h) // 2
    
    for idx, line in enumerate(lines):
        if idx == 0 and len(lines) > 1:
            gdi32.SelectObject(hdc, font_title)
        else:
            gdi32.SelectObject(hdc, font_body)
            
        rect = RECT(x1 + 5, start_y + idx * 22, x2 - 5, start_y + (idx+1) * 22)
        user32.DrawTextW(hdc, line, -1, ctypes.byref(rect), 0x00000001 | 0x00000004) # DT_CENTER | DT_VCENTER

def draw_gdi_arrow(hdc, x1, y1, x2, y2, color_hex='#334155', width=2):
    bgr_col = hex_to_bgr(color_hex)
    hpen = gdi32.CreatePen(0, width, bgr_col)
    old_pen = gdi32.SelectObject(hdc, hpen)
    
    gdi32.MoveToEx(hdc, x1, y1, None)
    gdi32.LineTo(hdc, x2, y2)
    
    # Draw Arrowhead
    import math
    angle = math.atan2(y2 - y1, x2 - x1)
    arrow_len = 10
    
    ax1 = int(x2 - arrow_len * math.cos(angle - math.pi/6))
    ay1 = int(y2 - arrow_len * math.sin(angle - math.pi/6))
    ax2 = int(x2 - arrow_len * math.cos(angle + math.pi/6))
    ay2 = int(y2 - arrow_len * math.sin(angle + math.pi/6))
    
    hbrush = gdi32.CreateSolidBrush(bgr_col)
    old_brush = gdi32.SelectObject(hdc, hbrush)
    
    pts = (POINT * 3)(POINT(x2, y2), POINT(ax1, ay1), POINT(ax2, ay2))
    gdi32.Polygon(hdc, ctypes.byref(pts), 3)
    
    gdi32.SelectObject(hdc, old_pen)
    gdi32.SelectObject(hdc, old_brush)
    gdi32.DeleteObject(hpen)
    gdi32.DeleteObject(hbrush)

def create_font(name="Segoe UI", height=18, bold=False):
    weight = 700 if bold else 400
    return gdi32.CreateFontW(-height, 0, 0, 0, weight, 0, 0, 0, 1, 0, 0, 5, 0, name)

def generate_all_gdi_diagrams():
    font_title_lg = create_font("Segoe UI", 24, bold=True)
    font_bold = create_font("Segoe UI", 16, bold=True)
    font_normal = create_font("Segoe UI", 15, bold=False)
    font_small = create_font("Segoe UI", 13, bold=False)
    font_code = create_font("Consolas", 14, bold=False)

    # ----------------------------------------------------
    # 1. HÌNH 1.1: SƠ ĐỒ NGUYÊN LÝ HỆ THỐNG
    # ----------------------------------------------------
    hdc, hbm, bits, w, h = create_gdi_surface(1000, 600)
    
    # Draw Title
    gdi32.SelectObject(hdc, font_title_lg)
    gdi32.SetTextColor(hdc, hex_to_bgr('#0F172A'))
    rect_t = RECT(0, 25, 1000, 70)
    user32.DrawTextW(hdc, "SƠ ĐỒ NGUYÊN LÝ HỆ THỐNG HỆ CHUYÊN GIA", -1, ctypes.byref(rect_t), 0x00000001)

    draw_gdi_box(hdc, 50, 280, 250, 400, '#DBEAFE', '#2563EB', "Giao diện người dùng\n(Frontend HTML/JS)", font_bold, font_normal)
    draw_gdi_box(hdc, 380, 280, 580, 400, '#FEF3C7', '#D97706', "Bộ nhớ làm việc\n(Working Memory)", font_bold, font_normal)
    draw_gdi_box(hdc, 710, 280, 930, 400, '#DCFCE7', '#16A34A', "Bộ máy suy diễn\n(Inference Engine)", font_bold, font_normal)
    draw_gdi_box(hdc, 710, 110, 930, 210, '#F3E8FF', '#9333EA', "Cơ sở tri thức\n(rulebase/rules.json)", font_bold, font_normal)
    draw_gdi_box(hdc, 710, 470, 930, 560, '#E0F2FE', '#0284C7', "CSDL MySQL\n(Catalog Laptops)", font_bold, font_normal)
    draw_gdi_box(hdc, 380, 470, 580, 560, '#FCE7F3', '#DB2777', "Mô-đun giải thích\n(Explanation Facility)", font_bold, font_normal)

    # Arrows
    draw_gdi_arrow(hdc, 250, 340, 380, 340, '#2563EB', 2)
    
    # Bi-directional WM <-> IE
    draw_gdi_arrow(hdc, 580, 330, 710, 330, '#16A34A', 2)
    draw_gdi_arrow(hdc, 710, 350, 580, 350, '#16A34A', 2)

    draw_gdi_arrow(hdc, 820, 210, 820, 280, '#9333EA', 2)
    draw_gdi_arrow(hdc, 820, 400, 820, 470, '#0284C7', 2)
    draw_gdi_arrow(hdc, 480, 400, 480, 470, '#D97706', 2)
    draw_gdi_arrow(hdc, 710, 515, 580, 515, '#DB2777', 2)
    draw_gdi_arrow(hdc, 380, 515, 150, 400, '#DB2777', 2)

    save_surface_to_png(bits, w, h, os.path.join(output_dir, "fig_1_1_nguyen_ly.png"))
    gdi32.DeleteDC(hdc)
    gdi32.DeleteObject(hbm)

    # ----------------------------------------------------
    # 2. HÌNH 2.1: LƯU ĐỒ SUY DIỄN TIẾN VÀ TẠO KHUYẾN NGHỊ
    # ----------------------------------------------------
    hdc, hbm, bits, w, h = create_gdi_surface(800, 1000)
    
    gdi32.SelectObject(hdc, font_title_lg)
    gdi32.SetTextColor(hdc, hex_to_bgr('#0F172A'))
    rect_t = RECT(0, 20, 800, 60)
    user32.DrawTextW(hdc, "LƯU ĐỒ SUY DIỄN TIẾN VÀ TẠO KHUYẾN NGHỊ", -1, ctypes.byref(rect_t), 0x00000001)

    nodes = [
        (220, 80, 580, 140, '#E0F2FE', '#0284C7', "BẮT ĐẦU: Nhận facts từ form", 25),
        (220, 180, 580, 250, '#F1F5F9', '#475569', "Khởi tạo Working Memory & Nạp rules.json", 10),
        (220, 300, 580, 380, '#FEF3C7', '#D97706', "Còn luật khớp chưa fire?", 10),
        (220, 430, 580, 500, '#F3E8FF', '#9333EA', "Tính Certainty Factor (CF) trung bình", 10),
        (220, 550, 580, 620, '#E0F2FE', '#0284C7', "Truy vấn MySQL Catalog (với Fallback)", 10),
        (220, 670, 580, 740, '#FCE7F3', '#DB2777', "Xếp hạng ứng viên (Recommended + Runners)", 10),
        (220, 790, 580, 860, '#FFF7ED', '#EA580C', "ExplanationFacility tổng hợp lời giải thích", 10),
        (220, 900, 580, 960, '#DCFCE7', '#16A34A', "KẾT THÚC: Trả kết quả JSON về Frontend", 25),
    ]

    for x1, y1, x2, y2, bg, border, txt, rad in nodes:
        draw_gdi_box(hdc, x1, y1, x2, y2, bg, border, txt, font_bold, font_normal, rad)

    # Loop node
    draw_gdi_box(hdc, 30, 310, 170, 370, '#DCFCE7', '#16A34A', "Chọn 1 luật\nCập nhật THEN", font_bold, font_small, 8)

    draw_gdi_arrow(hdc, 400, 140, 400, 180)
    draw_gdi_arrow(hdc, 400, 250, 400, 300)

    # Loop back arrows
    draw_gdi_arrow(hdc, 220, 340, 170, 340, '#16A34A', 2)
    draw_gdi_arrow(hdc, 100, 310, 100, 215, '#16A34A', 2)
    draw_gdi_arrow(hdc, 100, 215, 220, 215, '#16A34A', 2)

    draw_gdi_arrow(hdc, 400, 380, 400, 430)
    draw_gdi_arrow(hdc, 400, 500, 400, 550)
    draw_gdi_arrow(hdc, 400, 620, 400, 670)
    draw_gdi_arrow(hdc, 400, 740, 400, 790)
    draw_gdi_arrow(hdc, 400, 860, 400, 900)

    save_surface_to_png(bits, w, h, os.path.join(output_dir, "fig_2_1_suy_dien_tien.png"))
    gdi32.DeleteDC(hdc)
    gdi32.DeleteObject(hbm)

    # ----------------------------------------------------
    # 3. HÌNH 3.1: KIẾN TRÚC MVC VÀ LUỒNG DỮ LIỆU
    # ----------------------------------------------------
    hdc, hbm, bits, w, h = create_gdi_surface(1000, 650)
    
    gdi32.SelectObject(hdc, font_title_lg)
    gdi32.SetTextColor(hdc, hex_to_bgr('#0F172A'))
    rect_t = RECT(0, 20, 1000, 60)
    user32.DrawTextW(hdc, "KIẾN TRÚC MVC VÀ LUỒNG DỮ LIỆU CỦA HỆ THỐNG", -1, ctypes.byref(rect_t), 0x00000001)

    # Layer containers
    draw_gdi_box(hdc, 40, 90, 300, 420, '#EFF6FF', '#93C5FD', "VIEW LAYER (Frontend)", font_bold, font_normal, 12)
    draw_gdi_box(hdc, 370, 90, 630, 420, '#F0FDF4', '#86EFAC', "CONTROLLER LAYER", font_bold, font_normal, 12)
    draw_gdi_box(hdc, 700, 90, 960, 420, '#FAF5FF', '#D8B4FE', "MODEL LAYER", font_bold, font_normal, 12)
    draw_gdi_box(hdc, 530, 470, 960, 610, '#FFF7ED', '#FDBA74', "DATA LAYER", font_bold, font_normal, 12)

    # Inner boxes
    draw_gdi_box(hdc, 60, 150, 280, 250, '#DBEAFE', '#2563EB', "templates/*.html\n(HTML Shell)", font_bold, font_normal)
    draw_gdi_box(hdc, 60, 280, 280, 380, '#DBEAFE', '#2563EB', "static/js/main.js\n(Fetch & DOM Render)", font_bold, font_normal)

    draw_gdi_box(hdc, 390, 150, 610, 250, '#DCFCE7', '#16A34A', "HTML Controllers\n(recommend/compare)", font_bold, font_normal)
    draw_gdi_box(hdc, 390, 280, 610, 380, '#DCFCE7', '#16A34A', "API Controller\n(api_controller.py)", font_bold, font_normal)

    draw_gdi_box(hdc, 720, 150, 940, 250, '#F3E8FF', '#9333EA', "InferenceEngine\n(Forward Chaining)", font_bold, font_normal)
    draw_gdi_box(hdc, 720, 280, 940, 380, '#F3E8FF', '#9333EA', "Database Model\n(PyMySQL Access)", font_bold, font_normal)

    draw_gdi_box(hdc, 550, 510, 730, 590, '#FFEDD5', '#EA580C', "rules.json\n(Rulebase)", font_bold, font_normal)
    draw_gdi_box(hdc, 760, 510, 940, 590, '#FFEDD5', '#EA580C', "MySQL DB\n(Bảng laptops)", font_bold, font_normal)

    draw_gdi_arrow(hdc, 390, 200, 280, 200, '#475569', 2)
    draw_gdi_arrow(hdc, 280, 330, 390, 330, '#2563EB', 2)
    draw_gdi_arrow(hdc, 610, 330, 720, 200, '#16A34A', 2)
    draw_gdi_arrow(hdc, 610, 330, 720, 330, '#16A34A', 2)
    draw_gdi_arrow(hdc, 830, 380, 640, 510, '#EA580C', 2)
    draw_gdi_arrow(hdc, 830, 380, 850, 510, '#EA580C', 2)

    save_surface_to_png(bits, w, h, os.path.join(output_dir, "fig_3_1_kientruc_mvc.png"))
    gdi32.DeleteDC(hdc)
    gdi32.DeleteObject(hbm)

    # ----------------------------------------------------
    # 4. HÌNH 3.2: QUY TRÌNH XÂY DỰNG VÀ KIỂM CHỨNG TẬP LUẬT
    # ----------------------------------------------------
    hdc, hbm, bits, w, h = create_gdi_surface(950, 480)
    
    gdi32.SelectObject(hdc, font_title_lg)
    gdi32.SetTextColor(hdc, hex_to_bgr('#0F172A'))
    rect_t = RECT(0, 20, 950, 60)
    user32.DrawTextW(hdc, "QUY TRÌNH XÂY DỰNG VÀ KIỂM CHỨNG TẬP LUẬT", -1, ctypes.byref(rect_t), 0x00000001)

    steps = [
        (30, 180, 180, 290, '#E0F2FE', '#0284C7', "1. Xác định\nnhu cầu tư vấn"),
        (210, 180, 360, 290, '#FEF3C7', '#D97706', "2. Chốt thuộc tính\nForm (facts)"),
        (390, 180, 540, 290, '#F3E8FF', '#9333EA', "3. Soạn luật IF-THEN\n(assign CF, explain)"),
        (570, 180, 720, 290, '#DCFCE7', '#16A34A', "4. Đối chiếu giá trị\nvới UI & API"),
        (750, 180, 900, 290, '#FCE7F3', '#DB2777', "5. Kiểm thử\nsuy diễn"),
    ]

    for x1, y1, x2, y2, bg, border, txt in steps:
        draw_gdi_box(hdc, x1, y1, x2, y2, bg, border, txt, font_bold, font_normal)

    draw_gdi_arrow(hdc, 180, 235, 210, 235)
    draw_gdi_arrow(hdc, 360, 235, 390, 235)
    draw_gdi_arrow(hdc, 540, 235, 570, 235)
    draw_gdi_arrow(hdc, 720, 235, 750, 235)

    draw_gdi_box(hdc, 480, 350, 750, 430, '#FFF7ED', '#EA580C', "6. Điều chỉnh luật (khi kết quả lệch)", font_bold, font_normal)
    draw_gdi_arrow(hdc, 825, 290, 615, 350, '#EA580C', 2)
    draw_gdi_arrow(hdc, 615, 430, 465, 290, '#EA580C', 2)

    save_surface_to_png(bits, w, h, os.path.join(output_dir, "fig_3_2_quy_trinh_luat.png"))
    gdi32.DeleteDC(hdc)
    gdi32.DeleteObject(hbm)

    # ----------------------------------------------------
    # 5. HÌNH 3.3: SƠ ĐỒ DỮ LIỆU BẢNG LAPTOPS TRONG MYSQL
    # ----------------------------------------------------
    hdc, hbm, bits, w, h = create_gdi_surface(800, 700)
    
    gdi32.SelectObject(hdc, font_title_lg)
    gdi32.SetTextColor(hdc, hex_to_bgr('#0F172A'))
    rect_t = RECT(0, 15, 800, 55)
    user32.DrawTextW(hdc, "CẤU TRÚC BẢNG LAPTOPS TRONG MYSQL", -1, ctypes.byref(rect_t), 0x00000001)

    draw_gdi_box(hdc, 150, 65, 650, 660, '#FFFFFF', '#0284C7', "", font_bold, font_normal, 12)
    
    # Header banner
    hbrush_hdr = gdi32.CreateSolidBrush(hex_to_bgr('#0284C7'))
    rect_hdr = RECT(151, 66, 649, 120)
    user32.FillRect(hdc, ctypes.byref(rect_hdr), hbrush_hdr)
    gdi32.DeleteObject(hbrush_hdr)
    
    gdi32.SelectObject(hdc, font_bold)
    gdi32.SetTextColor(hdc, 0x00FFFFFF)
    user32.DrawTextW(hdc, "TABLE: laptops (Catalog Sản Phẩm)", -1, ctypes.byref(rect_hdr), 0x00000001 | 0x00000004)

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

    y = 130
    for idx, (col, dtype, desc) in enumerate(cols):
        bg_hex = '#F0F9FF' if idx % 2 == 0 else '#FFFFFF'
        hbrush_r = gdi32.CreateSolidBrush(hex_to_bgr(bg_hex))
        rect_r = RECT(152, y, 648, y + 36)
        user32.FillRect(hdc, ctypes.byref(rect_r), hbrush_r)
        gdi32.DeleteObject(hbrush_r)

        if "PRIMARY KEY" in desc:
            gdi32.SelectObject(hdc, font_bold)
            gdi32.SetTextColor(hdc, hex_to_bgr('#0369A1'))
            txt_col = f"[PK] {col}"
        else:
            gdi32.SelectObject(hdc, font_normal)
            gdi32.SetTextColor(hdc, hex_to_bgr('#1E293B'))
            txt_col = f"  * {col}"

        rect_c1 = RECT(165, y+5, 320, y+32)
        user32.DrawTextW(hdc, txt_col, -1, ctypes.byref(rect_c1), 0x00000004)

        gdi32.SelectObject(hdc, font_code)
        gdi32.SetTextColor(hdc, hex_to_bgr('#475569'))
        rect_c2 = RECT(325, y+5, 460, y+32)
        user32.DrawTextW(hdc, dtype, -1, ctypes.byref(rect_c2), 0x00000004)

        gdi32.SelectObject(hdc, font_small)
        gdi32.SetTextColor(hdc, hex_to_bgr('#64748B'))
        rect_c3 = RECT(465, y+5, 640, y+32)
        user32.DrawTextW(hdc, desc, -1, ctypes.byref(rect_c3), 0x00000004)

        y += 38

    save_surface_to_png(bits, w, h, os.path.join(output_dir, "fig_3_3_so_do_laptops.png"))
    gdi32.DeleteDC(hdc)
    gdi32.DeleteObject(hbm)

    # Delete font objects
    gdi32.DeleteObject(font_title_lg)
    gdi32.DeleteObject(font_bold)
    gdi32.DeleteObject(font_normal)
    gdi32.DeleteObject(font_small)
    gdi32.DeleteObject(font_code)

    print("All 5 GDI diagram PNGs successfully generated!")

if __name__ == "__main__":
    generate_all_gdi_diagrams()
