# Kiến trúc MVC của LaptopExpertSystem

Tài liệu giải thích vì sao project được tổ chức theo **MVC chuẩn**,
cách từng layer được tách, và frontend/backend giao tiếp qua API
như thế nào mà vẫn giữ đúng nguyên tắc MVC.

---

## 1. MVC là gì (áp dụng vào project này)

**MVC (Model – View – Controller)** tách ứng dụng thành ba phần:

| Layer | Câu hỏi trả lời | Trong project này |
|---|---|---|
| **Model** | Dữ liệu + nghiệp vụ xử lý thế nào? | `models/` — suy diễn, DB, domain |
| **View** | Người dùng thấy gì / tương tác gì? | `templates/` + `static/` |
| **Controller** | Request đi đâu, gọi Model nào, trả gì? | `controllers/` |

**Quy tắc phụ thuộc (một chiều):**

```
View  →  Controller  →  Model  →  Data
```

- View **không** gọi Model trực tiếp.
- Model **không** biết HTML, DOM, hay template.
- Controller **không** chứa logic suy diễn / SQL phức tạp — chỉ điều phối.

Project LaptopExpertSystem tuân thủ đúng các quy tắc trên.

---

## 2. Ánh xạ thư mục ↔ layer MVC

```
LaptopExpertSystem/
├── app.py                          # Factory: gắn Controllers vào Flask
├── config.py / constants.py        # Cấu hình & hằng số dùng chung
│
├── controllers/                    # ========== CONTROLLER ==========
│   ├── recommendation_controller.py
│   ├── comparison_controller.py
│   └── api_controller.py
│
├── models/                         # ========== MODEL ==========
│   ├── inference.py                # Orchestrator tư vấn (Expert System)
│   ├── database.py                 # Truy cập MySQL + so sánh
│   ├── working_memory.py
│   ├── rule_loader.py
│   ├── conflict.py
│   ├── explanation.py
│   └── laptop.py                   # Entity domain
│
├── templates/                      # ========== VIEW (HTML) ==========
│   ├── base.html
│   ├── index.html
│   ├── result.html
│   └── compare.html
│
├── static/                         # ========== VIEW (assets) ==========
│   ├── js/main.js                  # Chỉ fetch API + render DOM
│   └── css/main.css
│
├── rulebase/rules.json             # Data / Knowledge (Model đọc)
├── knowledge/                      # Seed data (offline)
└── database/                       # Schema + seed MySQL
```

**Không có thư mục `services/`.** Orchestration nghiệp vụ nằm trong
Model (`InferenceEngine`) — vẫn đúng MVC: Controller mỏng, Model dày.

---

## 3. Controller — mỏng, chỉ điều phối

### 3.1. Hai nhóm Controller

| Nhóm | File | Việc làm | Gọi Model? |
|---|---|---|---|
| **HTML Controller** | `recommendation_controller`, `comparison_controller` | `render_template(...)` | **Không** |
| **API Controller** | `api_controller` | Validate JSON → gọi 1 Model entry → `jsonify` | **Có** |

Đây vẫn là MVC chuẩn. Khác biệt chỉ là **định dạng response**:

- HTML Controller → trả **View (HTML)**
- API Controller → trả **dữ liệu JSON** để View (JS) tự gắn vào DOM

Cả hai đều là Controller: nhận request, quyết định bước tiếp theo.

### 3.2. HTML Controller — ví dụ

```python
# controllers/recommendation_controller.py
@recommendation_bp.get("/")
def index():
    return render_template("index.html")   # chỉ trả View

@recommendation_bp.get("/result")
def result():
    return render_template("result.html")  # shell — không nhúng dữ liệu Model
```

```python
# controllers/comparison_controller.py
@comparison_bp.get("/compare")
def compare():
    return render_template("compare.html")
```

**Chuẩn MVC:** Controller chọn View; không xử lý luật, không SQL.

### 3.3. API Controller — ví dụ

```python
# controllers/api_controller.py
@api_bp.post("/recommend")
def recommend():
    payload, error = _read_json()          # 1. Đọc request
    if error:
        return _fail(error)
    facts, error = _validate_recommend(payload)  # 2. Validate
    if error:
        return _fail(error)
    result = InferenceEngine().run(facts)  # 3. Gọi Model (một entry)
    return _ok(result)                     # 4. Trả JSON cho View
```

**Chuẩn MVC — thin controller:**

- Chỉ validate hình dạng input (`purpose`, `budget`, …).
- Mỗi action gọi **một** Model entry (`InferenceEngine.run` hoặc
  `Database.compare_laptops` / `get_all_laptops` / `ping`).
- Không forward chaining, không viết SQL trong Controller.

---

## 4. Model — toàn bộ nghiệp vụ

Model gồm domain object + các module chuyên gia + truy cập dữ liệu.

| Module | Vai trò MVC |
|---|---|
| `Laptop` | Entity / domain object |
| `Database` | Data access + so sánh (logic thuộc Model) |
| `WorkingMemory` | Trạng thái facts trong suy diễn |
| `RuleLoader` | Nạp Knowledge Base (`rules.json`) |
| `ConflictResolver` | Giải quyết xung đột luật |
| `ExplanationFacility` | Sinh dữ liệu giải thích (vẫn là Model) |
| `InferenceEngine` | **Entry point Model** cho tư vấn — điều phối các module trên |

`InferenceEngine` ghi rõ trong code: orchestration nằm trong Model,
không tách Service layer. Đây là biến thể MVC phổ biến với Expert
System nhỏ: **fat Model, thin Controller**.

Luồng bên trong Model (tư vấn):

```
facts
  → WorkingMemory
  → RuleLoader → rules.json
  → forward chaining + ConflictResolver
  → aggregate CF
  → Database.find(...) → MySQL
  → rank candidates
  → ExplanationFacility.build
  → dict (Controller chỉ jsonify)
```

Model **không** import Flask template, **không** biết `main.js`.

---

## 5. View — chỉ hiển thị và thu thập tương tác

### 5.1. View gồm gì

- **Jinja templates:** khung trang, form, vùng DOM trống cho kết quả.
- **`static/js/main.js`:** thu thập input, gọi API, ghi kết quả vào DOM.
- **`static/css/main.css`:** giao diện.

Comment đầu `main.js` khẳng định ranh giới:

> View layer only — fetch API + render DOM. No inference / SQL.

### 5.2. View không làm gì

- Không đọc `rules.json`
- Không kết nối MySQL
- Không tính CF / forward chaining
- Không quyết định luật nào fire

Mọi thứ đó thuộc Model, đi qua API Controller.

---

## 6. Giao tiếp Frontend ↔ Backend trong MVC

Project dùng mô hình **HTML shell + JSON API**. Vẫn là MVC, chỉ tách
kênh trả View và kênh trả dữ liệu.

```
┌──────────────────────── VIEW ─────────────────────────┐
│  templates/*.html     khung trang (Jinja)              │
│  static/js/main.js    fetch + cập nhật DOM             │
└───────────┬────────────────────────────▲──────────────┘
            │ GET trang HTML             │ JSON
            │ POST/GET /api/*            │
┌───────────▼────────────────────────────┴──────────────┐
│                    CONTROLLER                          │
│  HTML Controllers → render_template                    │
│  api_controller   → validate → Model → jsonify         │
└───────────┬───────────────────────────────────────────┘
            │ gọi method Model
┌───────────▼───────────────────────────────────────────┐
│                      MODEL                             │
│  InferenceEngine · Database · WorkingMemory · …        │
└───────────┬───────────────────────────────────────────┘
            │
┌───────────▼───────────────────────────────────────────┐
│  MySQL (laptops)  ·  rulebase/rules.json               │
└───────────────────────────────────────────────────────┘
```

### 6.1. Kênh A — Controller trả View (HTML)

| Method | Path | Controller | View |
|---|---|---|---|
| GET | `/` | recommendation | `index.html` |
| GET | `/result` | recommendation | `result.html` |
| GET | `/compare` | comparison | `compare.html` |

Các trang kết quả/so sánh là **shell**: DOM có chỗ sẵn, dữ liệu chưa có
cho đến khi JS gọi API.

### 6.2. Kênh B — Controller trả dữ liệu (API)

| Method | Path | Model entry |
|---|---|---|
| GET | `/api/health` | `Database.ping()` |
| GET | `/api/laptops` | `Database.get_all_laptops()` |
| POST | `/api/recommend` | `InferenceEngine.run(facts)` |
| POST | `/api/compare` | `Database.compare_laptops(a, b)` |

Envelope JSON thống nhất:

```json
{ "success": true,  "data": { } }
{ "success": false, "error": "..." }
```

View (`main.js`) chỉ đọc `success` / `data` / `error` — không biết
Model bên trong chạy ra sao.

---

## 7. Luồng MVC theo từng chức năng

### 7.1. Tư vấn laptop (chuẩn MVC end-to-end)

```
1. VIEW     User điền form trên index.html
2. VIEW     main.js chặn submit form HTML cổ điển (preventDefault)
3. VIEW     main.js POST /api/recommend  (JSON facts)
4. CONTROLLER  api_controller validate purpose, budget, …
5. MODEL    InferenceEngine.run → suy diễn + query DB + giải thích
6. CONTROLLER  jsonify { success, data }
7. VIEW     main.js lưu data vào sessionStorage
8. VIEW     chuyển trang /result
9. CONTROLLER  recommendation_controller render result.html (shell)
10. VIEW    main.js đọc sessionStorage → vẽ DOM (máy đề xuất, CF, luật)
```

**Điểm MVC quan trọng:**

- Bước 9 Controller HTML **không** gọi Model — View đã có data từ API.
- `sessionStorage` là cơ chế phía View để mang data giữa hai trang;
  không phá vỡ MVC (Model vẫn không biết browser storage).

### 7.2. So sánh laptop

```
1. CONTROLLER  GET /compare → compare.html
2. VIEW        main.js GET /api/laptops → đổ <select>
3. VIEW        User chọn 2 máy → POST /api/compare
4. CONTROLLER  validate laptop_a, laptop_b
5. MODEL       Database.compare_laptops → rows + winner
6. CONTROLLER  jsonify
7. VIEW        main.js render bảng so sánh tại chỗ
```

### 7.3. Sơ đồ tuần tự (recommend)

```
View(JS)          Controller(API)       Model(Inference)      Data
   │                     │                     │                │
   │ POST /api/recommend │                     │                │
   │────────────────────▶│                     │                │
   │                     │ run(facts)          │                │
   │                     │────────────────────▶│                │
   │                     │                     │ rules + SQL    │
   │                     │                     │───────────────▶│
   │                     │                     │◀───────────────│
   │                     │◀──── dict ──────────│                │
   │◀──── JSON ──────────│                     │                │
   │ render / chuyển trang                     │                │
```

---

## 8. Bảng chứng minh “đúng MVC”

| Tiêu chí MVC | Trong project | Chứng cứ |
|---|---|---|
| View không chứa business logic | Có | `main.js` chỉ fetch + DOM |
| Controller không chứa suy diễn/SQL | Có | `api_controller` chỉ validate + gọi Model |
| Model không phụ thuộc View | Có | `models/` không import Flask template / JS |
| Phụ thuộc một chiều V→C→M | Có | Import: Controllers → Models; Models không → Controllers |
| Một action Controller → một Model entry | Có | Comment + code `api_controller` |
| HTML Controller chỉ chọn View | Có | Chỉ `render_template` |

### Import thực tế (ranh giới layer)

**Controller → Model (cho phép):**

```
api_controller → models.database.Database
api_controller → models.inference.InferenceEngine
```

**HTML Controller → không Model:**

```
recommendation_controller → flask.render_template  (chỉ vậy)
comparison_controller     → flask.render_template  (chỉ vậy)
```

**Model → Model / Data (cho phép):**

```
InferenceEngine → WorkingMemory, RuleLoader, ConflictResolver,
                  Database, ExplanationFacility, Laptop
Database        → pymysql, Laptop, config
RuleLoader      → rules.json (qua config)
```

**Không tồn tại:**

```
models → controllers     ✗
models → templates/js    ✗
static/js → models/*.py  ✗  (không thể; chỉ HTTP)
```

---

## 9. Vì sao vẫn MVC dù dùng REST API + JS?

Một số người nghĩ: “có `fetch` + JSON thì là SPA, không còn MVC”.
Trong project này **vẫn là MVC**, vì:

1. **Model** vẫn là nơi duy nhất chứa nghiệp vụ.
2. **Controller** vẫn là điểm vào HTTP duy nhất tới Model.
3. **View** vẫn chỉ trình bày; JS là phần mở rộng của View
   (client-side rendering), không phải layer nghiệp vụ mới.
4. Không có Service/Repository tách riêng làm “layer thứ tư” bắt buộc —
   Data access gói trong Model (`Database`), hợp lệ với MVC.

Cách tổ chức này thường gọi là:

> **Server-rendered MVC + JSON API cho phần động của View**

Hay: **MVC với thin HTML Controllers và thin API Controllers**.

---

## 10. Những điểm không “thuần SSR MVC” (nhưng vẫn chuẩn)

| Điểm | Giải thích |
|---|---|
| `/result` không nhận data từ Controller HTML | Data đi API → `sessionStorage` → JS render. Controller HTML chỉ trả shell. |
| So sánh load list qua API | Không nhúng list laptop vào Jinja lúc render. |
| Không có form POST HTML cổ điển cho tư vấn | Form submit bị JS chặn; gửi JSON thay vì `application/x-www-form-urlencoded`. |

Các điểm trên là **lựa chọn triển khai View hiện đại**, không phải
vi phạm MVC: Model vẫn bị Controller bảo vệ, View vẫn không đụng DB/rule.

---

## 11. Tóm tắt một câu

> **LaptopExpertSystem là MVC chuẩn: View (templates + JS) chỉ hiển thị
> và gọi API; Controller mỏng điều phối request; Model chứa toàn bộ
> suy diễn chuyên gia và truy cập MySQL.**

---

## 12. File nguồn cần đối chiếu

| Layer | File chính |
|---|---|
| Entry | `app.py` |
| Controller | `controllers/*.py` |
| Model | `models/*.py` |
| View | `templates/*.html`, `static/js/main.js` |
| Knowledge / Data | `rulebase/rules.json`, MySQL qua `models/database.py` |
```
