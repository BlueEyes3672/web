# Báo cáo chuyên đề

## Hệ chuyên gia tư vấn lựa chọn laptop dựa trên suy diễn tiến

> Bản Markdown tối ưu chuyển Word (Antigravity): không dùng Mermaid/LaTeX; hình mô tả bằng chữ + sơ đồ ASCII; bảng Markdown giữ nguyên. Sau khi convert, nên đặt lại caption Hình/Bảng và chèn Mục lục Word từ Heading.

---

## MỤC LỤC

MỞ ĐẦU

CHƯƠNG 1. TỔNG QUAN VỀ HỆ CHUYÊN GIA

CHƯƠNG 2. CƠ SỞ TRI THỨC VÀ CƠ CHẾ SUY DIỄN

CHƯƠNG 3. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG

CHƯƠNG 4. XÂY DỰNG CHƯƠNG TRÌNH

CHƯƠNG 5. ĐÁNH GIÁ VÀ HƯỚNG PHÁT TRIỂN

TÀI LIỆU THAM KHẢO

PHỤ LỤC A. ĐỐI CHIẾU NỘI DUNG BÁO CÁO VỚI MÃ NGUỒN

*(Sau khi sang Word: chèn Mục lục tự động từ Heading 1 / Heading 2.)*

### Danh mục hình vẽ

- Hình 1.1. Sơ đồ nguyên lý hệ thống
- Hình 2.1. Lưu đồ suy diễn tiến và tạo khuyến nghị
- Hình 3.1. Kiến trúc MVC và luồng dữ liệu
- Hình 3.2. Quy trình xây dựng và kiểm chứng tập luật
- Hình 3.3. Sơ đồ dữ liệu bảng laptops trong MySQL

### Danh mục bảng

- Bảng 2.1. Phân biệt dữ liệu, tri thức và dữ kiện
- Bảng 3.1. Dữ liệu đầu vào của hệ thống
- Bảng 3.2. Danh sách 13 luật đang được cài đặt
- Bảng 3.3. Cấu trúc bảng laptops
- Bảng 3.4. Phân bố catalog laptop theo category (seed)
- Bảng 4.1. Công nghệ và công cụ
- Bảng 4.2. Route HTML của hệ thống
- Bảng 4.3. REST API của hệ thống
- Bảng 4.4. Heuristic xác định winner khi so sánh
- Bảng 4.5. Kịch bản kiểm thử đề xuất

---

## MỞ ĐẦU

### 1. Tính cấp thiết của đề tài

Thị trường laptop có nhiều dòng sản phẩm với cấu hình, mục đích sử dụng và mức giá khác nhau. Người dùng phổ thông thường khó chuyển các nhu cầu như học tập, văn phòng, lập trình, thiết kế hoặc chơi game thành tiêu chí kỹ thuật và danh sách sản phẩm phù hợp. Vì vậy, việc xây dựng một hệ chuyên gia có khả năng mô hình hóa tri thức tư vấn, suy luận theo luật và giải thích kết quả là cần thiết.

Đề tài xây dựng ứng dụng Web tư vấn laptop dựa trên suy diễn tiến. Mã nguồn hiện tại tổ chức theo mô hình MVC, cung cấp REST API, sử dụng MySQL để lưu danh mục laptop và sử dụng tệp `rulebase/rules.json` để lưu tri thức IF–THEN [1].

### 2. Mục tiêu và nhiệm vụ

- Xây dựng hệ chuyên gia tư vấn laptop dựa trên suy diễn tiến.
- Thiết kế tập luật IF–THEN có hệ số tin cậy và nội dung giải thích.
- Phân tách rõ dữ kiện người dùng, Working Memory, Rule Base và dữ liệu laptop.
- Xây dựng ứng dụng Web theo MVC, cung cấp chức năng tư vấn, liệt kê và so sánh laptop.
- Lưu danh mục laptop bằng MySQL, trả dữ liệu qua REST API và giao diện Web.
- Đánh giá tính đúng đắn, khả năng giải thích, ưu điểm và hạn chế của hệ thống.

### 3. Đối tượng và phạm vi nghiên cứu

Đối tượng nghiên cứu gồm biểu diễn tri thức bằng luật IF–THEN, Working Memory, suy diễn tiến, giải quyết xung đột, hệ số tin cậy, truy vấn dữ liệu và xếp hạng ứng viên. Phiên bản hiện tại hỗ trợ năm nhóm nhu cầu: Gaming, Văn phòng, Lập trình, Đồ họa/Thiết kế và Học tập [1].

Dữ liệu đầu vào của chức năng tư vấn gồm `purpose`, `budget`, `ram`, `gpu`, `screen`, `battery` và `brand`. Hệ thống trả về một laptop đề xuất, tối đa ba phương án kế tiếp, danh sách luật đã kích hoạt và độ tin cậy tổng hợp. Danh mục sản phẩm phiên bản seed khoảng 25 laptop trên MySQL. Chức năng so sánh hai máy tồn tại song song nhưng không đi qua Rule Base [1].

### 4. Phương pháp nghiên cứu

- Nghiên cứu giáo trình và tài liệu về hệ chuyên gia [2], [3].
- Phân tích toàn bộ cấu trúc, mô-đun và dữ liệu trong kho mã nguồn [1].
- Đối chiếu điều kiện và kết luận của từng luật với biểu mẫu và bộ suy diễn.
- Xây dựng sơ đồ, bảng biểu và kịch bản kiểm thử dựa trên chức năng hiện có.

---

## CHƯƠNG 1. TỔNG QUAN VỀ HỆ CHUYÊN GIA

### 1.1. Khái niệm hệ chuyên gia

Hệ chuyên gia là một chương trình máy tính thuộc lĩnh vực trí tuệ nhân tạo (AI), được xây dựng nhằm mô phỏng quá trình suy luận và ra quyết định của chuyên gia trong một lĩnh vực chuyên môn cụ thể. Thay vì học từ dữ liệu như nhiều hệ thống AI hiện đại, hệ chuyên gia hoạt động dựa trên cơ sở tri thức được xây dựng từ kinh nghiệm và kiến thức của chuyên gia, thường biểu diễn dưới dạng luật hoặc các phương pháp biểu diễn tri thức khác. Khi nhận dữ liệu đầu vào từ người dùng, hệ thống sử dụng bộ máy suy diễn để đối chiếu các luật trong cơ sở tri thức nhằm đưa ra kết luận hoặc lời khuyên phù hợp.

### 1.2. Đặc điểm của hệ chuyên gia

- Miền tri thức được giới hạn rõ ràng.
- Tri thức tách khỏi cơ chế suy luận.
- Có khả năng suy luận từ dữ kiện ban đầu.
- Có thể giải thích các luật đã dẫn đến kết quả.
- Cho kết quả nhất quán khi dữ kiện và tập luật không thay đổi.

### 1.3. Thành phần của hệ chuyên gia

#### 1.3.1. Cơ sở tri thức

Trong đề tài, cơ sở tri thức gồm Rule Base và danh mục laptop. Rule Base chứa 13 luật IF–THEN trong tệp JSON. Danh mục laptop được lưu trong bảng `laptops` của MySQL; tệp `knowledge/laptops.json` chỉ được dùng để seed dữ liệu ban đầu [1].

#### 1.3.2. Bộ máy suy diễn

Bộ máy suy diễn chịu trách nhiệm xử lý và suy luận dựa trên tri thức đã lưu. Khi người dùng nhập dữ liệu, bộ máy đối chiếu với các luật để xác định luật phù hợp và đưa ra kết luận hoặc khuyến nghị. Trong mã nguồn, thành phần này là lớp `InferenceEngine` [1].

#### 1.3.3. Bộ nhớ làm việc

Bộ nhớ làm việc lưu dữ liệu của phiên hiện tại: thông tin người dùng cung cấp và kết quả trung gian trong quá trình suy luận. Thành phần này giúp bộ máy suy diễn có đủ dữ liệu để đối chiếu với cơ sở tri thức. Trong mã nguồn, thành phần này là lớp `WorkingMemory` [1].

#### 1.3.4. Mô-đun giải thích

Mô-đun giải thích trình bày cơ sở của kết luận. `ExplanationFacility` tạo `reasons`, `fired_rules`, `confidence`, `working_memory` và tên laptop đề xuất. Nhờ đó giao diện trình bày lý do thay vì chỉ trả một tên sản phẩm [1].

#### 1.3.5. Giao diện người dùng

Giao diện dùng HTML, CSS và JavaScript. View thu nhận lựa chọn, gọi API bằng `fetch` và hiển thị dữ liệu; không thực hiện suy diễn hoặc truy vấn SQL [1].

**Hình 1.1. Sơ đồ nguyên lý hệ thống**

Luồng nguyên lý (vẽ lại bằng SmartArt/hình trong Word nếu cần):

1. Giao diện người dùng gửi dữ kiện vào Working Memory.
2. Inference Engine đọc Rule Base và Working Memory; cập nhật lại Working Memory khi luật kích hoạt.
3. Inference Engine truy vấn danh mục laptop (MySQL).
4. Explanation Facility tạo lý do và độ tin cậy.
5. Kết quả (đề xuất + giải thích) trả về giao diện người dùng.

```
[Giao diện] ---> [Working Memory] <--> [Inference Engine] <--- [Rule Base]
                         |                    |
                         |                    v
                         |              [MySQL Catalog]
                         |                    |
                         v                    v
              [Explanation Facility] ---> [Giao diện]
```

### 1.4. Vai trò và ứng dụng

Hệ chuyên gia giúp lưu giữ tri thức, hỗ trợ ra quyết định, rút ngắn thời gian xử lý và tạo kết quả nhất quán. Các ứng dụng phổ biến gồm chẩn đoán, hỗ trợ kỹ thuật, tư vấn tài chính, cấu hình thiết bị và lựa chọn sản phẩm [2], [3]. Đề tài thuộc nhóm tư vấn lựa chọn sản phẩm (laptop).

### 1.5. Kết luận chương

Chương này trình bày khái niệm, đặc điểm, thành phần cơ bản và vai trò của hệ chuyên gia, đồng thời ánh xạ từng thành phần sang mã nguồn đề tài. Các chương tiếp theo đi sâu vào cơ sở tri thức, cơ chế suy diễn và thiết kế hệ thống tư vấn laptop.

---

## CHƯƠNG 2. CƠ SỞ TRI THỨC VÀ CƠ CHẾ SUY DIỄN

### 2.1. Phân biệt dữ liệu, tri thức và dữ kiện

**Bảng 2.1. Phân biệt dữ liệu, tri thức và dữ kiện**

| Khái niệm | Nghĩa trong đề tài | Ví dụ / vị trí |
|---|---|---|
| Dữ liệu | Catalog sản phẩm | Bảng MySQL `laptops` |
| Tri thức | Luật suy luận của chuyên gia | `rulebase/rules.json` |
| Dữ kiện | Facts phiên làm việc | Form người dùng + kết luận THEN trong Working Memory |

Việc tách ba khái niệm giúp tránh nhầm lẫn giữa dữ liệu sản phẩm và tri thức suy luận. MySQL không thay thế Rule Base; mỗi phần giữ một trách nhiệm khác nhau [1].

### 2.2. Biểu diễn luật sản xuất

Mỗi luật trong `rules.json` gồm năm trường: `id`, `if`, `then`, `cf` và `explain`. Phần `if` chứa điều kiện, phần `then` chứa facts mới, `cf` là hệ số tin cậy và `explain` là thông điệp giải thích [1].

Ví dụ luật R6:

```json
{
  "id": "R6",
  "if": { "purpose": "Gaming", "gpu": "Rời" },
  "then": { "category": "Gaming", "need_gpu": "high" },
  "cf": 0.95,
  "explain": "Gaming + GPU rời → ưu tiên RTX dòng 40"
}
```

### 2.3. Bộ nhớ làm việc và phép so khớp

Working Memory chuẩn hóa mọi giá trị thành chuỗi. Phương thức `matches` kiểm tra tất cả cặp khóa–giá trị trong phần `if` của luật. Phương thức `update_from_then` bổ sung hoặc ghi đè facts từ phần `then`. Kết luận của luật trước có thể trở thành điều kiện của vòng suy diễn sau [1].

### 2.4. Suy diễn tiến

Quá trình suy diễn bắt đầu từ facts do người dùng cung cấp. Ở mỗi vòng, hệ thống tìm tất cả luật chưa kích hoạt có phần IF khớp, chọn một luật theo cơ chế giải quyết xung đột, cập nhật bộ nhớ và lặp lại. Mỗi luật chỉ kích hoạt tối đa một lần nhờ `fired_ids` [1].

**Hình 2.1. Lưu đồ suy diễn tiến và tạo khuyến nghị**

Các bước tuần tự:

1. Nhận facts từ form.
2. Tạo Working Memory.
3. Nạp `rules.json`.
4. Lặp: còn luật khớp chưa fire?
   - Có: ConflictResolver chọn 1 luật → cập nhật THEN vào Working Memory → quay lại bước 4.
   - Không: sang bước 5.
5. Tổng hợp CF trung bình.
6. `Database.find` theo category, budget, brand.
7. Xếp hạng ứng viên.
8. `ExplanationFacility` xây giải thích.
9. Trả `recommended`, `runners`, `explanation`.

```
Facts → Working Memory → Nạp luật
         ↓
    [Có luật khớp?] --Có--> Chọn luật (xung đột) → Cập nhật WM ─┐
         | Không                                              |
         ↓                                                    |
    CF trung bình ←───────────────────────────────────────────┘
         ↓
    Truy vấn MySQL → Xếp hạng → Giải thích → Kết quả
```

### 2.5. Giải quyết xung đột

Khi nhiều luật cùng khớp, chương trình ưu tiên luật có nhiều điều kiện IF hơn; nếu bằng nhau, ưu tiên luật có CF cao hơn; nếu vẫn bằng nhau, giữ thứ tự khai báo sớm hơn (sắp xếp ổn định của Python). Code hiện tại không có trường `Priority` riêng [1].

### 2.6. Hệ số tin cậy

CF của từng luật biểu thị mức độ tin cậy của tri thức. Sau khi suy diễn, chương trình lấy trung bình cộng CF của các luật đã kích hoạt. Nếu không có luật nào, DEFAULT_CF = 0,5. Giá trị hiển thị được chuyển thành phần trăm.

Công thức tổng hợp đang cài đặt:

**CF_result = (CF1 + CF2 + … + CFn) / n**

Trong đó n là số luật đã kích hoạt. Đây là **trung bình số học**, không phải công thức kết hợp Certainty Factor kiểu MYCIN (kết hợp CF1 ⊕ CF2). Báo cáo nêu rõ điểm này để tránh hiểu nhầm với lý thuyết CF đầy đủ trong giáo trình [1].

CF tổng hợp khác với điểm xếp hạng laptop; điểm xếp hạng chỉ dùng để sắp thứ tự ứng viên sau khi truy vấn dữ liệu.

### 2.7. Lọc và xếp hạng

Bộ suy diễn lấy `category` từ Working Memory, chuyển `budget` thành số thực và lấy `brand` từ dữ kiện ban đầu. `Database.find` lọc theo category, ngân sách tối đa (`price <= budget`) và thương hiệu (bỏ qua khi brand là “Không quan trọng”).

**Cơ chế fallback (đúng với mã nguồn):**

1. Nếu lọc có `brand` mà tập kết quả rỗng → gọi lại `find` **không theo brand**.
2. Nếu sau suy diễn vẫn không có ứng viên theo category (+ budget/brand) → `InferenceEngine` gọi lại `find(budget=budget)` — **chỉ theo ngân sách**, bỏ category.

Hàm xếp hạng cộng điểm khi khớp `prefer_brand`, khi `need_gpu = high` và GPU có chuỗi `RTX`, sau đó ưu tiên giá thấp hơn và tên máy. Tối đa ba máy kế tiếp (`MAX_RUNNERS = 3`).

### 2.8. Kết luận chương

Chương 2 đã làm rõ cách biểu diễn luật, Working Memory, suy diễn tiến, xung đột, CF và bước lọc–xếp hạng. Đây là nền tảng lý thuyết để thiết kế và cài đặt hệ thống ở các chương sau.

---

## CHƯƠNG 3. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG

### 3.1. Phân tích yêu cầu

#### 3.1.1. Yêu cầu chức năng

- Thu nhận các tiêu chí chọn laptop từ biểu mẫu Web.
- Đưa ra một laptop đề xuất và tối đa ba phương án kế tiếp.
- Hiển thị lý do, luật đã kích hoạt và độ tin cậy.
- Liệt kê toàn bộ laptop trong cơ sở dữ liệu.
- So sánh hai laptop theo mã sản phẩm.
- Kiểm tra trạng thái kết nối MySQL qua API health.

#### 3.1.2. Yêu cầu phi chức năng

- Giao diện dễ sử dụng và phản hồi nhanh.
- Phân tách View, Controller, Model và Data.
- Luật có thể sửa độc lập với bộ suy diễn.
- Truy vấn SQL dùng tham số để giảm nguy cơ lỗi và chèn lệnh.
- Dữ liệu tiếng Việt sử dụng utf8mb4.

### 3.2. Kiến trúc MVC

Kho mã nguồn tổ chức theo mô hình **MVC chuẩn**:

| Layer | Vị trí | Trách nhiệm |
|---|---|---|
| **View** | `templates/`, `static/` | Hiển thị; `main.js` chỉ `fetch` API và render DOM |
| **Controller** | `controllers/` | Nhận request, validate, chọn View hoặc gọi Model |
| **Model** | `models/` | Suy diễn, CF, lọc, so sánh, truy cập MySQL |
| **Data** | MySQL, `rules.json` | Catalog và tri thức |

**Quy tắc phụ thuộc một chiều:** View → Controller → Model → Data.

Có hai nhóm Controller:

1. **HTML Controller** (`recommendation_controller`, `comparison_controller`): chỉ `render_template` — không gọi Model.
2. **API Controller** (`api_controller`): validate JSON → gọi một Model entry → `jsonify`.

Giao tiếp Frontend ↔ Backend dùng mô hình **HTML shell + JSON API**: trang kết quả/so sánh là khung DOM; dữ liệu nghiệp vụ đi qua `/api/*`. Điều này vẫn đúng MVC vì JS thuộc View, không chứa suy diễn hay SQL [1].

**Hình 3.1. Kiến trúc MVC và luồng dữ liệu**

Ba tầng và hướng gọi:

- **View:** `templates` (HTML shell) và `static/js/main.js` (fetch + render DOM).
- **Controller:** HTML Controllers trả trang; `api_controller` nhận JSON và gọi Model.
- **Model:** `InferenceEngine`, `Database` — đọc MySQL và `rules.json`.

```
VIEW                         CONTROLLER                    MODEL
templates  <--- render ---  HTML Controllers
main.js    --- fetch JSON --> api_controller ---run/find--> InferenceEngine / Database
                                                                  |
                                                                  v
                                                         MySQL + rules.json
```

### 3.3. Dữ liệu đầu vào

Để đưa ra khuyến nghị phù hợp, hệ thống thu thập các thuộc tính phản ánh nhu cầu người dùng và đưa vào Working Memory dưới dạng facts.

**Bảng 3.1. Dữ liệu đầu vào của hệ thống**

| Trường | Ý nghĩa | Bắt buộc tại API |
|---|---|---|
| `purpose` | Nhu cầu sử dụng | Có |
| `budget` | Ngân sách tối đa (triệu) | Có |
| `ram` | Dung lượng RAM mong muốn | Không |
| `gpu` | GPU rời / không | Không |
| `screen` | Kích thước màn hình | Không |
| `battery` | Yêu cầu pin | Không |
| `brand` | Thương hiệu ưu tiên | Không |

`purpose` và `budget` là hai trường bắt buộc ở API. Các trường còn lại vẫn được chuẩn hóa thành chuỗi và đưa vào facts, nhưng luật chỉ sử dụng những trường xuất hiện trong phần IF [1].

### 3.4. Xây dựng tập luật

Tập luật lưu trong `rulebase/rules.json`. Phiên bản hiện tại có **13 luật**: nhóm phân loại theo `purpose` và nhóm bổ sung ưu tiên theo GPU, ngân sách, pin, RAM hoặc thương hiệu [1].

**Hình 3.2. Quy trình xây dựng và kiểm chứng tập luật**

1. Xác định nhu cầu tư vấn.
2. Chốt thuộc tính form (facts).
3. Soạn luật: IF, THEN, CF, explain.
4. Đối chiếu giá trị với giao diện / API.
5. Chạy kịch bản suy diễn.
6. Điều chỉnh luật nếu lệch → quay lại bước 4.

```
Nhu cầu → Thuộc tính form → Soạn luật → Đối chiếu UI
                                              ↑         |
                                              |         v
                                         Sửa luật ← Kiểm thử suy diễn
```

#### 3.4.1. Nguyên tắc xây dựng

- Tên thuộc tính và giá trị phải trùng với dữ liệu giao diện gửi tới API.
- Kết luận THEN phải tạo facts có ý nghĩa cho bước lọc, xếp hạng hoặc giải thích.
- Mỗi luật có thông điệp `explain` rõ ràng.
- CF nằm trong khoảng từ 0 đến 1.
- Luật tổng quát và luật đặc thù có thể cùng kích hoạt qua nhiều vòng suy diễn.

#### 3.4.2. Danh sách tập luật

**Bảng 3.2. Danh sách 13 luật đang được cài đặt**

| ID | IF (tóm tắt) | THEN (tóm tắt) | CF |
|---|---|---|---|
| R1 | purpose=Gaming | category=Gaming | 0.90 |
| R2 | purpose=Văn phòng | category=Office | 0.88 |
| R3 | purpose=Lập trình | category=Programming | 0.87 |
| R4 | purpose=Đồ họa/Thiết kế | category=Design | 0.90 |
| R5 | purpose=Học tập | category=Student | 0.86 |
| R6 | Gaming + gpu=Rời | Gaming, need_gpu=high | 0.95 |
| R7 | Gaming + budget=30 | Gaming, budget_band=mid | 0.92 |
| R8 | Văn phòng + battery=Cần lâu | Office, prefer_battery=high | 0.91 |
| R9 | Lập trình + ram=16GB | Programming, prefer_ram=16GB | 0.90 |
| R10 | Đồ họa + gpu=Rời | Design, need_gpu=high | 0.94 |
| R11 | Học tập + budget=15 | Student, budget_band=entry | 0.89 |
| R12 | brand=ASUS + Gaming | Gaming, prefer_brand=ASUS | 0.93 |
| R13 | Gaming + budget=25 | Gaming, budget_band=value | 0.88 |

#### 3.4.3. Đánh giá độ bao phủ của tập luật

Tập luật bao phủ năm `purpose` chính nhưng mức chi tiết chưa đồng đều. Gaming có nhiều luật tinh chỉnh hơn các nhóm khác. `screen` chưa xuất hiện trong luật nào. `prefer_battery`, `prefer_ram` và `budget_band` được tạo ra nhưng chưa được hàm xếp hạng sử dụng; hiện chỉ `prefer_brand` và `need_gpu` tác động trực tiếp đến điểm [1].

**Lệch giữa giá trị form và điều kiện luật (budget):** Biểu mẫu Web gửi các mức ngân sách dạng chuỗi `"15"`, `"20"`, `"25"`, `"30"`, `"40"`, `"99"`. Trong khi đó, luật gắn budget chỉ khớp đúng `"15"` (R11), `"25"` (R13) và `"30"` (R7). Các mức `"20"`, `"40"`, `"99"` **không kích hoạt** luật ngân sách chuyên biệt (vẫn có thể kích hoạt luật theo `purpose` như R1–R5). Đây là hạn chế bao phủ thực tế của phiên bản hiện tại, cần nêu rõ khi đánh giá.

### 3.5. Thiết kế cơ sở dữ liệu

MySQL lưu danh mục laptop trong bảng `laptops`. Tệp JSON trong thư mục `knowledge` dùng để seed; runtime truy vấn MySQL thông qua PyMySQL [1].

Phiên bản seed hiện tại có **25 laptop**, phân bố không đều theo category (Gaming nhiều hơn Design).

**Bảng 3.4. Phân bố catalog laptop theo category (seed)**

| Category | Số lượng (seed) |
|---|---|
| Gaming | 9 |
| Office | 6 |
| Student | 4 |
| Programming | 4 |
| Design | 2 |
| **Tổng** | **25** |

**Hình 3.3. Sơ đồ dữ liệu bảng laptops trong MySQL**

```
laptops
├── id (PK, VARCHAR)
├── name, brand, cpu, gpu, ram, ssd
├── screen (DECIMAL), battery (INT)
├── price (DECIMAL, đơn vị triệu VNĐ)
├── category
├── image, link
```

**Bảng 3.3. Cấu trúc bảng laptops**

| Cột | Kiểu | Ghi chú |
|---|---|---|
| id | VARCHAR(64) | Khóa chính |
| name | VARCHAR(255) | Tên sản phẩm |
| brand | VARCHAR(64) | Thương hiệu |
| cpu, gpu | VARCHAR | Cấu hình |
| ram, ssd | VARCHAR | Bộ nhớ |
| screen | DECIMAL(4,1) | Inch |
| battery | INT | Giờ (ước lượng) |
| price | DECIMAL(6,2) | Triệu VNĐ |
| category | VARCHAR(64) | Gaming, Office, … |
| image, link | VARCHAR(512) | Media / URL |

### 3.6. Thiết kế mô-đun và giải thích

Các mô-đun Model chính: `InferenceEngine`, `WorkingMemory`, `RuleLoader`, `ConflictResolver`, `Database`, `ExplanationFacility`, `Laptop`.

Mô-đun giải thích trả về danh sách `reasons`, thông tin `fired_rules` (id, explain, conditions, cf), toàn bộ Working Memory, `confidence` và tên laptop đề xuất — đủ để View trình bày cơ sở của kết quả [1].

**Phân biệt hai chức năng nghiệp vụ trong Model:**

1. **Tư vấn (recommend):** đi qua Rule Base + suy diễn tiến + xếp hạng — đây là lõi hệ chuyên gia.
2. **So sánh (compare):** `Database.compare_laptops` so sánh trực tiếp hai bản ghi catalog theo heuristic (GPU/RAM/SSD/pin/giá). **Không** gọi `InferenceEngine`, **không** kích hoạt luật IF–THEN. Đây là chức năng hỗ trợ người dùng, không phải suy diễn chuyên gia.

### 3.7. Kết luận chương

Chương 3 đã xác định yêu cầu, kiến trúc MVC, dữ liệu đầu vào, 13 luật, cấu trúc MySQL và phân biệt tư vấn luật với so sánh heuristic. Chương 4 trình bày cách hiện thực các thành phần này.

---

## CHƯƠNG 4. XÂY DỰNG CHƯƠNG TRÌNH

### 4.1. Lựa chọn ngôn ngữ và công cụ

Hệ thống được xây dựng dưới dạng ứng dụng Web (Flask), không phải CLI. Python phù hợp để hiện thực thuật toán suy diễn và tích hợp Web API.

**Bảng 4.1. Công nghệ và công cụ**

| Thành phần | Công nghệ |
|---|---|
| Backend Web | Flask 3.x |
| Truy cập DB | PyMySQL |
| CSDL | MySQL 8 (Docker Compose) |
| View | Jinja2 templates, HTML/CSS/JS |
| Tri thức | JSON (`rules.json`) |
| Seed dữ liệu | `knowledge/laptops.json` + `database/seed.py` |

**Quy trình triển khai ngắn (theo mã nguồn):**

1. Khởi động MySQL bằng `docker-compose` (mount `database/schema.sql` để tạo DB/bảng lần đầu).
2. Cài phụ thuộc Python (`Flask`, `PyMySQL`) theo `requirements.txt`.
3. Chạy `python database/seed.py` để nạp/cập nhật catalog từ `knowledge/laptops.json`.
4. Chạy `python app.py` để mở ứng dụng Web.

Cấu hình kết nối MySQL lấy từ biến môi trường hoặc mặc định trong `config.py` (khớp docker-compose: user/password `laptop`, database `laptop_expert`).

### 4.2. Cấu trúc chương trình

Cấu trúc thư mục ánh xạ trực tiếp sang MVC (xem §3.2). `app.py` đăng ký ba blueprint: recommendation, comparison và api. Không có layer `services/` riêng — orchestration tư vấn nằm trong `InferenceEngine` (Model dày, Controller mỏng) [1].

**Bảng 4.2. Route HTML của hệ thống**

| Method | Path | Controller | Template | Ghi chú |
|---|---|---|---|---|
| GET | `/` | recommendation | `index.html` | Form tư vấn |
| GET | `/result` | recommendation | `result.html` | Shell kết quả (data từ sessionStorage) |
| GET | `/compare` | comparison | `compare.html` | Shell so sánh (data qua API) |

Các route HTML **không** gọi Model; dữ liệu nghiệp vụ chỉ đi qua REST API.

### 4.3. Bộ máy suy diễn

`InferenceEngine.run` thực hiện toàn bộ workflow tư vấn: tạo Working Memory, nạp luật, suy diễn tiến, tổng hợp CF, lấy category, phân tích budget, truy vấn ứng viên, xếp hạng và xây dựng giải thích [1].

Các bước chính trong `run`:

1. `WorkingMemory(facts)`
2. `RuleLoader.load()`
3. `_forward_chain(...)`
4. `_aggregate_cf(...)`
5. `Database.find(...)` (có fallback theo budget)
6. `_rank_laptops(...)` → recommended + runners
7. `ExplanationFacility.build(...)`

### 4.4. Cài đặt suy diễn tiến

Ở mỗi vòng, tập ứng viên được lọc bằng:

- Luật chưa có trong `fired_ids`
- `working_memory.matches(rule["if"])`

Sau đó `ConflictResolver.resolve` chọn một luật, `update_from_then` cập nhật facts, luật được đưa vào danh sách đã fire. Khi không còn ứng viên, vòng lặp dừng [1].

### 4.5. Cài đặt giải quyết xung đột

Tiêu chí sắp xếp (ưu tiên giảm dần):

1. Số điều kiện trong `if` (nhiều hơn thì ưu tiên)
2. Giá trị `cf` (cao hơn thì ưu tiên)
3. Thứ tự khai báo sớm hơn khi hai tiêu chí trên bằng nhau

### 4.6. Cài đặt truy vấn và xếp hạng

`Database.find` xây dựng điều kiện `category = %s`, `price <= %s` và `brand = %s` khi các giá trị tương ứng tồn tại. Tham số được truyền riêng cho `cursor.execute`.

Fallback đúng code (xem thêm §2.7): bỏ brand nếu rỗng kết quả; trong `InferenceEngine`, nếu vẫn rỗng thì tìm lại chỉ theo `budget`.

Điểm xếp hạng (ý tưởng):

```text
brand_bonus = 1 nếu khớp prefer_brand else 0
gpu_bonus   = 1 nếu need_gpu=high và "RTX" ∈ gpu else 0
score       = (brand_bonus + gpu_bonus, -price, name)
```

### 4.7. REST API và giao tiếp Frontend

API dùng envelope thống nhất: `{ "success": true, "data": ... }` khi thành công và `{ "success": false, "error": "..." }` khi lỗi. `/api/recommend` yêu cầu `Content-Type: application/json` và bắt buộc có `purpose` cùng `budget` [1].

**Bảng 4.3. REST API của hệ thống**

| Method | Path | Model entry | Mục đích |
|---|---|---|---|
| GET | `/api/health` | `Database.ping()` | Kiểm tra app + MySQL |
| GET | `/api/laptops` | `Database.get_all_laptops()` | Danh sách catalog |
| POST | `/api/recommend` | `InferenceEngine.run(facts)` | Tư vấn (hệ chuyên gia) |
| POST | `/api/compare` | `Database.compare_laptops(a, b)` | So sánh heuristic (không qua luật) |

**Cách Frontend hoạt động (`static/js/main.js`):**

1. **Tư vấn:** form trên `/` → `POST /api/recommend` → lưu `data` vào `sessionStorage` (khóa `les_recommend_result`) → chuyển `/result` → JS đọc storage và render DOM.
2. **So sánh:** trang `/compare` → `GET /api/laptops` đổ select → `POST /api/compare` → render bảng tại chỗ.
3. **Health:** `/api/health` phục vụ kiểm tra vận hành; giao diện chính hiện không gọi endpoint này.

**Hạn chế phía View liên quan sessionStorage:** trang `/result` không gọi lại API. Nếu người dùng mở `/result` trực tiếp, xóa dữ liệu trình duyệt, hoặc (tùy trình duyệt) mất phiên tab, giao diện có thể hiện trạng thái trống dù backend vẫn hoạt động bình thường. Đây là lựa chọn triển khai client, không phải lỗi suy diễn.

View không thực hiện suy diễn hay SQL; mọi nghiệp vụ đi qua Controller API rồi tới Model [1].

### 4.8. Chức năng so sánh hai laptop (không dùng Rule Base)

So sánh là chức năng hỗ trợ song song với tư vấn. `Database.compare_laptops` lấy hai bản ghi theo `id`, từ chối nếu thiếu máy hoặc hai `id` trùng nhau, rồi dựng các hàng thuộc tính kèm `winner` (`"a"`, `"b"` hoặc rỗng khi hòa / không chấm).

**Bảng 4.4. Heuristic xác định winner khi so sánh**

| Thuộc tính | Cách xác định winner trong code |
|---|---|
| CPU | Chỉ hiển thị, không chấm thắng |
| GPU | Điểm cứng: chuỗi chứa 4070 > 4060 > 4050 > M2 > còn lại = 0 |
| RAM | So sánh số GB trích từ chuỗi |
| SSD | So sánh dung lượng (1TB quy về 1000) |
| Pin | Số giờ lớn hơn thắng |
| Giá | Giá thấp hơn thắng |
| Màn hình | Không có trong bảng so sánh hiện tại |

GPU ngoài các chuỗi trên (ví dụ card tích hợp thông thường) thường nhận điểm 0. So sánh **không** đọc `rules.json` và **không** cập nhật Working Memory.

### 4.9. Minh họa quá trình suy diễn

#### 4.9.1. Trường hợp Gaming, GPU rời, ASUS, ngân sách 30 triệu

Facts đầu vào (ví dụ): `purpose = Gaming`, `budget = 30`, `ram = 16GB`, `gpu = Rời`, `battery = Không quan trọng`, `brand = ASUS`.

Ở vòng đầu, các luật R1, R6, R7 và R12 có thể cùng khớp. R6 có hai điều kiện và CF 0,95 nên được chọn trước; sau đó R12, R7 và R1 vẫn có thể lần lượt kích hoạt vì mỗi luật chỉ bị loại khi đã fire. Working Memory cuối có thể chứa `category = Gaming`, `need_gpu = high`, `prefer_brand = ASUS`, `budget_band = mid`. Hàm xếp hạng cộng điểm cho thương hiệu ASUS và GPU có chuỗi RTX [1].

#### 4.9.2. Trường hợp Văn phòng cần pin lâu

R8 có hai điều kiện nên được ưu tiên trước R2; sau đó R2 vẫn có thể kích hoạt. Working Memory có `category = Office` và `prefer_battery = high`. Tuy nhiên, `prefer_battery` chưa được dùng trong hàm `score`, vì vậy phiên bản hiện tại chưa cộng điểm trực tiếp theo dung lượng pin [1].

### 4.10. Kiểm thử

Báo cáo không khẳng định các ca sau đã được chạy nếu chưa có log kiểm thử trong kho mã nguồn. Kho mã hiện **không có thư mục tests/** tự động. Đây là bộ kịch bản đề xuất khi nghiệm thu.

**Bảng 4.5. Kịch bản kiểm thử đề xuất**

| ID | Mục tiêu | Đầu vào / thao tác | Kỳ vọng |
|---|---|---|---|
| T1 | API health | GET `/api/health` | `success`, database ok (khi MySQL chạy) |
| T2 | Recommend tối thiểu | POST chỉ purpose + budget | Có `recommended` hoặc null hợp lệ + explanation |
| T3 | Gaming + GPU rời | Như §4.9.1 | Fire R6 (và có thể R1/R7/R12); category Gaming |
| T4 | Văn phòng + pin lâu | Như §4.9.2 | Fire R8; category Office |
| T5 | Budget không khớp luật | budget = 20 hoặc 40 hoặc 99 | Không fire R7/R11/R13; vẫn có thể fire luật purpose |
| T6 | Thiếu purpose/budget | POST thiếu field | `success=false` |
| T7 | Compare | Hai id khác nhau | Bảng rows + winner |
| T8 | Compare trùng id | Cùng một id | Báo lỗi |
| T9 | List laptops | GET `/api/laptops` | Khoảng 25 máy (sau seed) |
| T10 | Trang result trống | Mở `/result` không qua form | Empty state phía View |

---

## CHƯƠNG 5. ĐÁNH GIÁ VÀ HƯỚNG PHÁT TRIỂN

### 5.1. Kết quả đạt được

- Xây dựng được ứng dụng Web Flask theo mô hình MVC.
- Tách Rule Base khỏi thuật toán suy diễn.
- Hiện thực Working Memory, suy diễn tiến và giải quyết xung đột.
- Kết nối MySQL để lưu danh mục laptop (seed khoảng 25 máy).
- Cung cấp API tư vấn, liệt kê, so sánh và health.
- Tạo dữ liệu giải thích gồm luật đã kích hoạt và confidence.
- Bổ sung chức năng so sánh hai laptop bằng heuristic catalog (tách khỏi Rule Base).

### 5.2. Ưu điểm

- Trách nhiệm giữa View, Controller, Model và Data được phân tách rõ.
- Luật có cấu trúc dữ liệu dễ đọc và chỉnh sửa.
- Mỗi luật có CF và thông điệp giải thích.
- Truy vấn dùng tham số, tránh nối trực tiếp dữ liệu người dùng vào SQL.
- Có cơ chế fallback khi không tìm thấy ứng viên theo category và brand.
- Frontend giao tiếp qua REST JSON, phù hợp mở rộng client.

### 5.3. Hạn chế

- Tập 13 luật còn hẹp; nhóm Gaming chi tiết hơn các nhóm khác; catalog Design chỉ có 2 máy trong seed.
- `screen` chưa tham gia luật; một số facts THEN (`prefer_battery`, `prefer_ram`, `budget_band`) chưa tác động xếp hạng.
- Một số mức budget trên form (`20`, `40`, `99`) không khớp luật ngân sách chuyên biệt.
- CF tổng hợp bằng trung bình số học, không phải công thức kết hợp MYCIN.
- `knowledge/cpu_gpu.json` chưa được InferenceEngine / so sánh sử dụng.
- So sánh GPU dùng điểm cứng hẹp (chủ yếu dòng RTX 40 / M2).
- Trang kết quả phụ thuộc `sessionStorage` phía trình duyệt.
- Chưa có bộ test tự động, chưa có auth/admin quản trị luật hay catalog.

### 5.4. Hướng phát triển

- Mở rộng cấu trúc điều kiện luật để hỗ trợ toán tử số và khoảng ngân sách (khắc phục lệch token budget).
- Bổ sung luật cho màn hình, pin, RAM và các thương hiệu khác; nối `prefer_*` vào hàm xếp hạng.
- Xây dựng bảng điểm CPU/GPU và mô hình xếp hạng đa tiêu chí (dùng `cpu_gpu.json`).
- Thêm giao diện quản trị luật và kiểm tra trùng lặp/xung đột.
- Bổ sung test tự động cho Model và API.
- Cải thiện trang kết quả (truyền id phiên phía server thay vì chỉ `sessionStorage`).
- Ghi nhận phản hồi người dùng để đánh giá chất lượng khuyến nghị.

### 5.5. Kết luận chung

Đề tài đã hiện thực chuỗi xử lý từ thu nhận dữ kiện, suy diễn theo luật, giải quyết xung đột, truy vấn MySQL, xếp hạng đến giải thích kết quả trên ứng dụng Web MVC. Báo cáo phân biệt rõ chức năng đã được cài đặt với các đề xuất phát triển, qua đó bảo đảm nội dung có thể đối chiếu trực tiếp với kho mã nguồn.

---

## TÀI LIỆU THAM KHẢO

[1] Kho mã nguồn dự án LaptopExpertSystem (Flask, MySQL, `rulebase/rules.json`, `models/`, `controllers/`, `static/js/main.js`).

[2] Tài liệu / giáo trình về hệ chuyên gia và suy diễn dựa trên luật (tham khảo học phần Trí tuệ nhân tạo / Hệ chuyên gia của cơ sở đào tạo).

[3] Tài liệu tham khảo bổ sung về biểu diễn tri thức IF–THEN, Working Memory và Certainty Factor trong hệ chuyên gia.

*(Có thể bổ sung tên giáo trình, tác giả, năm xuất bản cụ thể theo yêu cầu giảng viên.)*

---

## PHỤ LỤC A. ĐỐI CHIẾU NỘI DUNG BÁO CÁO VỚI MÃ NGUỒN

| Nội dung báo cáo | File / thành phần mã nguồn |
|---|---|
| Application factory, đăng ký blueprint | `app.py` |
| Cấu hình đường dẫn, MySQL | `config.py` |
| Hằng số domain, FORM_FIELDS, DEFAULT_CF | `constants.py` |
| HTML `/`, `/result` | `controllers/recommendation_controller.py` |
| HTML `/compare` | `controllers/comparison_controller.py` |
| REST `/api/*` | `controllers/api_controller.py` |
| Suy diễn tiến, CF, ranking | `models/inference.py` |
| Working Memory | `models/working_memory.py` |
| Nạp luật | `models/rule_loader.py` |
| Giải quyết xung đột | `models/conflict.py` |
| Giải thích kết quả | `models/explanation.py` |
| MySQL + so sánh | `models/database.py` |
| Entity laptop | `models/laptop.py` |
| 13 luật IF–THEN | `rulebase/rules.json` |
| Schema bảng laptops | `database/schema.sql` |
| Seed catalog | `database/seed.py`, `knowledge/laptops.json` |
| View JS (fetch + DOM) | `static/js/main.js` |
| Templates | `templates/*.html` |
| Docker MySQL | `docker-compose.yml` |
| Heuristic so sánh GPU/RAM/SSD | `models/database.py` (`compare_laptops`, `_gpu_score`, …) |
| Seed 25 laptop | `knowledge/laptops.json` |
