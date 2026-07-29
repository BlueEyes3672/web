# LaptopExpertSystem

Hệ chuyên gia tư vấn laptop (Forward Chaining) — **MVC thuần** + **REST API** + **MySQL** catalog.

```
FE (fetch) → REST API → Flask Controller → Model → MySQL → JSON → FE render
```

## Chạy nhanh (member mới) — 1 lệnh

```bash
cd ~/web
bash setup.sh
```

Tự tạo `.venv`, cài dependency, bật MySQL (Docker hoặc local), seed, rồi chạy Flask. Mở http://127.0.0.1:5000

Chỉ setup (không chạy app): `SETUP_ONLY=1 bash setup.sh`

Biến môi trường MySQL (mặc định khớp docker-compose): `MYSQL_HOST`, `MYSQL_PORT`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_DATABASE`.

## MVC

| Layer | Path | Responsibility |
|-------|------|----------------|
| **View** | `templates/`, `static/` | HTML/CSS; `fetch`; render — không inference, không SQL |
| **Controller** | `controllers/` | Validate shape; **một** Model entry / action; HTML hoặc JSON |
| **Model** | `models/` | Rules, CF, filter, compare, PyMySQL |
| **Data** | MySQL `laptops` + `rulebase/rules.json` | Catalog vs knowledge IF-THEN |

| Use case | Entry |
|----------|--------|
| List | `Database.get_all_laptops()` |
| Tư vấn | `InferenceEngine.run(facts)` |
| So sánh | `Database.compare_laptops(a, b)` |
| Health | `Database.ping()` |

## REST API

Envelope thành công:

```json
{ "success": true, "data": { } }
```

Envelope lỗi:

```json
{ "success": false, "error": "Missing purpose or budget" }
```

| Method | Path | Model entry |
|--------|------|-------------|
| GET | `/api/health` | `Database.ping()` |
| GET | `/api/laptops` | `Database.get_all_laptops()` |
| POST | `/api/recommend` | `InferenceEngine.run(facts)` |
| POST | `/api/compare` | `Database.compare_laptops(a, b)` |

### Example — health

```bash
curl -s http://127.0.0.1:5000/api/health
```

### Example Request — recommend

```http
POST /api/recommend
Content-Type: application/json

{
  "purpose": "Gaming",
  "budget": "30",
  "ram": "16GB",
  "gpu": "Rời",
  "brand": "ASUS",
  "screen": "15.6",
  "battery": "Không quan trọng"
}
```

```bash
curl -s -X POST http://127.0.0.1:5000/api/recommend \
  -H "Content-Type: application/json" \
  -d '{"purpose":"Gaming","budget":"30","ram":"16GB","gpu":"Rời","brand":"ASUS","screen":"15.6","battery":"Không quan trọng"}'
```

### Example Response — recommend

```json
{
  "success": true,
  "data": {
    "recommended": { "id": "tuf-a15", "name": "ASUS TUF A15", "brand": "ASUS", "price": 29.9 },
    "runners": [],
    "explanation": { "reasons": [], "fired_rules": [] },
    "confidence_percent": 95,
    "facts": { "purpose": "Gaming", "budget": "30" }
  }
}
```

### Example — compare

```bash
curl -s -X POST http://127.0.0.1:5000/api/compare \
  -H "Content-Type: application/json" \
  -d '{"laptop_a":"tuf-a15","laptop_b":"katana-15"}'
```

## Ghi chú

- FE dùng `fetch` + `sessionStorage` cho trang `/result` (refresh có thể mất dữ liệu session).
- Rules expert vẫn ở `rulebase/rules.json` — không đưa vào MySQL.
- `knowledge/laptops.json` chỉ dùng để **seed**; runtime catalog = MySQL.
