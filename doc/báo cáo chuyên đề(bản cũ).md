bìa

MỤC LỤC

MỞ ĐẦU................................................................4

CHƯƠNG 1. TỔNG QUAN VỀ HỆ CHUYÊN GIA..................................5

CHƯƠNG 2. CƠ SỞ TRI THỨC VÀ CƠ CHẾ SUY DIỄN...........................7

CHƯƠNG 3. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG..............................10

CHƯƠNG 4. XÂY DỰNG CHƯƠNG TRÌNH.......................................16

CHƯƠNG 5. ĐÁNH GIÁ VÀ HƯỚNG PHÁT TRIỂN................................20

TÀI LIỆU THAM KHẢO....................................................22

PHỤ LỤC A. ĐỐI CHIẾU NỘI DUNG BÁO CÁO VỚI MÃ NGUỒN....................23

DANH MỤC HÌNH VẼ

Hình 1.1. Sơ đồ nguyên lý hệ thống

Hình 2.1. Lưu đồ suy diễn tiến và tạo khuyến nghị

Hình 3.1. Kiến trúc MVC và luồng dữ liệu

Hình 3.2. Quy trình xây dựng và kiểm chứng tập luật

Hình 3.3. Sơ đồ dữ liệu bảng laptops trong MySQL

DANH MỤC BẢNG

Bảng 2.1. Phân biệt dữ liệu, tri thức và dữ kiện

Bảng 3.1. Dữ liệu đầu vào của hệ thống

Bảng 3.2. Danh sách 13 luật đang được cài đặt

Bảng 3.3. Cấu trúc bảng laptops

Bảng 4.1. Công nghệ và công cụ

Bảng 4.2. REST API của hệ thống

Bảng 4.3. Kịch bản kiểm thử đề xuất

MỞ ĐẦU1. Tính cấp thiết của đề tài

Thị trường laptop có nhiều dòng sản phẩm với cấu hình, mục đích sử dụng và mức giá khác nhau. Người dùng phổ thông thường khó chuyển các nhu cầu như học tập, văn phòng, lập trình, thiết kế hoặc chơi game thành tiêu chí kỹ thuật và danh sách sản phẩm phù hợp. Vì vậy, việc xây dựng một hệ chuyên gia có khả năng mô hình hóa tri thức tư vấn, suy luận theo luật và giải thích kết quả là cần thiết.

Đề tài xây dựng ứng dụng Web tư vấn laptop dựa trên suy diễn tiến. Mã nguồn hiện tại tổ chức theo mô hình MVC, cung cấp REST API, sử dụng MySQL để lưu danh mục laptop và sử dụng tệp rulebase/rules.json để lưu tri thức IF-THEN [1].

2. Mục tiêu và nhiệm vụ

Xây dựng hệ chuyên gia tư vấn laptop dựa trên suy diễn tiến.

Thiết kế tập luật IF–THEN có hệ số tin cậy và nội dung giải thích.

Phân tách rõ dữ kiện người dùng, Working Memory, Rule Base và dữ liệu laptop.

Xây dựng ứng dụng Web theo MVC, cung cấp chức năng tư vấn, liệt kê và so sánh laptop.

Lưu danh mục laptop bằng MySQL, trả dữ liệu qua REST API và giao diện Web.

Đánh giá tính đúng đắn, khả năng giải thích, ưu điểm và hạn chế của hệ thống.

3. Đối tượng và phạm vi nghiên cứu

Đối tượng nghiên cứu gồm biểu diễn tri thức bằng luật IF-THEN, Working Memory, suy diễn tiến, giải quyết xung đột, hệ số tin cậy, truy vấn dữ liệu và xếp hạng ứng viên. Phiên bản hiện tại hỗ trợ năm nhóm nhu cầu: Gaming, Văn phòng, Lập trình, Đồ họa/Thiết kế và Học tập [1].

Dữ liệu đầu vào của chức năng tư vấn gồm purpose, budget, ram, gpu, screen, battery và brand. Hệ thống trả về một laptop đề xuất, tối đa ba phương án kế tiếp, danh sách luật đã kích hoạt và độ tin cậy tổng hợp [1].

4. Phương pháp nghiên cứu

Nghiên cứu giáo trình và tài liệu về hệ chuyên gia [2], [3].

Phân tích toàn bộ cấu trúc, mô-đun và dữ liệu trong kho mã nguồn [1].

Đối chiếu điều kiện và kết luận của từng luật với biểu mẫu và bộ suy diễn.

Xây dựng sơ đồ, bảng biểu và kịch bản kiểm thử dựa trên chức năng hiện có.

CHƯƠNG 1: TỔNG QUAN HỆ CHUYÊN GIA

1.1 Khái niệm hệ chuyên gia

Hệ chuyên gia là một chương trình máy tính thuộc lĩnh vực trí tuệ nhân tạo-AI , được xây dựng nhằm mô phỏng quá trình suy luận và ra quyết định của chuyên gia trong một lĩnh vực chuyên môn cụ thể. Thay vì học từ dữ liệu như nhiều hệ thống AI hiện đại, hệ chuyên gia hoạt động dựa trên cơ sở tri thức được xây dựng từ kinh nghiệm và kiến thức của các chuyên gia và biểu diễn dưới dạng các luật hoặc các phương pháp biểu diễn tri thức khác. Khi nhận dữ liệu đầu vào từ người dùng, hệ thống sử dụng bộ máy suy diễn để đối chiếu các luật trong cơ sở tri thức nhằm đưa ra kết luận hoặc lời khuyên phù hợp.

1.2 Đặc điểm của hệ chuyên gia

Miền tri thức được giới hạn rõ ràng.

Tri thức tách khỏi cơ chế suy luận.

Có khả năng suy luận từ dữ kiện ban đầu.

Có thể giải thích các luật đã dẫn đến kết quả.

Cho kết quả nhất quán khi dữ kiện và tập luật không thay đổi.

1.3 Thành phần của hệ chuyên gia1.3.1 Cơ sở tri thức

Trong đề tài, cơ sở tri thức gồm Rule Base và danh mục laptop. Rule Base chứa 13 luật IF-THEN trong tệp JSON. Danh mục laptop được lưu trong bảng laptops của MySQL; tệp knowledge/laptops.json chỉ được dùng để seed dữ liệu ban đầu [1].

1.3.2 Bộ máy suy diễn

Bộ máy suy diễn là thành phần chịu trách nhiệm xử lý và suy luận dựa trên các tri thức đã được lưu trữ trong cơ sở tri thức. Khi người dùng nhập dữ liệu đầu vào, bộ máy suy diễn sẽ đối chiếu các thông tin này với các luật hiện có để xác định luật phù hợp và đưa ra kết luận hoặc khuyến nghị. Đây được xem là "bộ não" của hệ chuyên gia, quyết định khả năng giải quyết vấn đề của toàn bộ hệ thống.1.3.3 Bộ nhớ làm việc

Bộ nhớ làm việc là nơi lưu trữ các dữ liệu của phiên làm việc hiện tại, bao gồm các thông tin do người dùng cung cấp và các kết quả trung gian được tạo ra trong quá trình suy luận. Dữ liệu trong bộ nhớ làm việc chỉ tồn tại trong quá trình hệ thống hoạt động và sẽ được cập nhật khi có thông tin mới. Thành phần này giúp bộ máy suy diễn có đủ dữ liệu để thực hiện việc đối chiếu với cơ sở tri thức.

1.3.4 Mô-đun giải thích

Mô-đun giải thích có chức năng trình bày cơ sở của kết luận mà hệ chuyên gia đưa ra. Thành phần này có thể giải thích các luật đã được áp dụng hoặc lý do dẫn đến kết quả cuối cùng, giúp người dùng hiểu rõ quá trình suy luận và tăng mức độ tin cậy đối với hệ thống. ExplanationFacility tạo reasons, fired_rules, confidence, working_memory và tên laptop đề xuất. Nhờ đó, giao diện có thể trình bày lý do thay vì chỉ trả một tên sản phẩm [1].

1.3.5 Giao diện người dùng

Giao diện sử dụng HTML, CSS và JavaScript. View chịu trách nhiệm thu nhận lựa chọn, gọi API bằng fetch và hiển thị dữ liệu; không thực hiện suy diễn hoặc truy vấn SQL [1].

Hình 1.1. Sơ đồ nguyên lý hệ thống

1.4. Vai trò và ứng dụng

Hệ chuyên gia giúp lưu giữ tri thức, hỗ trợ ra quyết định, rút ngắn thời gian xử lý và tạo kết quả nhất quán. Các ứng dụng phổ biến gồm chẩn đoán, hỗ trợ kỹ thuật, tư vấn tài chính, cấu hình thiết bị và lựa chọn sản phẩm [2], [3].

1.5 Kết luận chương

Qua chương này, báo cáo đã trình bày những nội dung tổng quan về hệ chuyên gia, bao gồm khái niệm, đặc điểm, các thành phần cơ bản, vai trò và những lĩnh vực ứng dụng phổ biến. Những nội dung này giúp làm rõ nguyên lý hoạt động của hệ chuyên gia cũng như cơ sở để xây dựng các hệ thống hỗ trợ ra quyết định trong các lĩnh vực chuyên môn.

Trên cơ sở đó, các chương tiếp theo sẽ tập trung vào việc xây dựng cơ sở tri thức, thiết kế tập luật suy diễn và phát triển hệ chuyên gia tư vấn lựa chọn laptop, làm nền tảng cho quá trình xây dựng và đánh giá hệ thống.

CHƯƠNG 2: CƠ SỞ TRI THỨC VÀ LUẬT SUY DIỄN

2.1 Phân biệt dữ liệu, tri thức và dữ kiện

Việc tách ba khái niệm trên giúp tránh nhầm lẫn giữa dữ liệu sản phẩm và tri thức suy luận. MySQL không thay thế Rule Base; mỗi phần giữ một trách nhiệm khác nhau [1].

2.2 Biểu diễn luật sản xuất

Mỗi luật trong rules.json gồm năm trường: id, if, then, cf và explain. Phần if chứa điều kiện, phần then chứa facts mới, cf là hệ số tin cậy và explain là thông điệp giải thích [1].

{

"id": "R6",

"if": {"purpose": "Gaming", "gpu": "Rời"},

"then": {"category": "Gaming", "need_gpu": "high"},

"cf": 0.95,

"explain": "Gaming + GPU rời → ưu tiên RTX dòng 40"

}

2.3. Bộ nhớ làm việc và phép so khớp

Bộ nhớ làm việc chuẩn hóa mọi giá trị thành chuỗi. Phương thức matches kiểm tra tất cả cặp khóa–giá trị trong phần if của luật. Phương thức update_from_then bổ sung hoặc ghi đè facts từ phần then. Nhờ đó, kết luận của luật trước có thể trở thành điều kiện của vòng suy diễn sau.

2.4. Suy diễn tiến

Quá trình suy diễn bắt đầu từ facts do người dùng cung cấp. Ở mỗi vòng, hệ thống tìm tất cả luật chưa kích hoạt có phần IF khớp, chọn một luật theo cơ chế giải quyết xung đột, cập nhật bộ nhơ· và lặp lại. Mỗi luật chỉ kích hoạt tối đa một lần nhờ fired_ids [1].

Hình 2.1. Lưu đồ suy diễn tiến và tạo khuyến nghị

2.5. Giải quyết xung đột

Khi nhiều luật cùng khớp, chương trình ưu tiên luật có nhiều điều kiện IF hơn; nếu bằng nhau, ưu tiên luật có CF cao hơn; nếu vẫn bằng nhau, giữ thứ tự khai báo sớm hơn. Code hiện tại không có trường Priority riêng, vì vậy báo cáo không mô tả Priority như một tiêu chí đang được cài đặt.

2.6. Hệ số tin cậy

CF của từng luật biểu thị mức độ tin cậy của tri thức. Sau khi suy diễn, chương trình lấy trung bình cộng CF của các luật đã kích hoạt. Nếu không có luật nào, DEFAULT_CF bằng 0,5. Giá trị hiển thị được chuyển thành phần trăm.

Công thức tổng hợp được sử dụng:

CF_result = (CF₁ + CF₂ + ... + CFₙ) / n

Trong đó n là số luật đã kích hoạt. CF này khác với điểm xếp hạng laptop; điểm xếp hạng chỉ dùng để sắp thứ tự các ứng viên sau khi truy vấn dữ liệu.

2.7. Lọc và xếp hạng

Bộ suy diễn lấy category từ Working Memory, chuyển budget thành số thực và lấy brand từ dữ kiện ban đầu. Database.find lọc theo category, ngân sách và thương hiệu. Nếu không có kết quả, hệ thống nới điều kiện bằng cách tìm lại chỉ theo ngân sách.

Hàm xếp hạng hiện tại sử dụng hai ưu tiên: cộng điểm nếu laptop đúng thương hiệu ưu tiên và cộng điểm nếu need_gpu = high và tên GPU chứa RTX. Khi bằng điểm, hệ thống ưu tiên giá thấp hơn và sau đó dùng tên máy để ổn định thứ tự.

2.8. Kết luận chương

Chương 2 đã trình bày đúng cơ chế hiện có trong mã nguồn, không bổ sung Priority hoặc các tiêu chí CPU/RAM/SSD vào bộ suy diễn khi chương trình chưa cài đặt chúng.

CHƯƠNG 3: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG

3.1 Phân tích yêu cầu

3.1.1 Yêu cầu chức năng

Thu nhận các tiêu chí chọn laptop từ biểu mẫu Web.

Đưa ra một laptop đề xuất và tối đa ba phương án kế tiếp.

Hiển thị lý do, luật đã kích hoạt và độ tin cậy.

Liệt kê toàn bộ laptop trong cơ sở dữ liệu.

So sánh hai laptop theo mã sản phẩm.

Kiểm tra trạng thái kết nối MySQL qua API health.

3.1.2 Yêu cầu phi chức năng

Giao diện dễ sử dụng và phản hồi nhanh.

Phân tách View, Controller, Model và Data.

Luật có thể sửa độc lập với bộ suy diễn.

Truy vấn SQL dùng tham số để giảm nguy cơ lỗi và chèn lệnh.

Dữ liệu tiếng Việt sử dụng utf8mb4.

3.2  Kiến trúc MVC

Kho mã nguồn tổ chức View trong templates và static; Controller trong controllers; Model trong models; Data gồm MySQL và rules.json. README quy định View không suy diễn và không SQL; Controller kiểm tra hình dạng dữ liệu; Model chứa rules, CF, filter, compare và PyMySQL [1].

Hình 3.1. Kiến trúc MVC và luồng dữ liệu

3.3 Dữ liệu đầu vào 	Để hệ chuyên gia đưa ra khuyến nghị phù hợp, trước tiên hệ chuyên gia cần thu thập dữ liệu mà người dùng cung cấp. Các dữ liệu này phản ánh nhu cầu thực tế và được lưu dưới dạng các thuộc tính trong cơ sở tri thức. Việc xác định đầy đủ và rõ ràng các thuộc tính đầu vào giúp quá trình suy diễn diễn ra chính xác, đồng thời tạo điều kiện thuận lợi cho việc mở rộng hệ thống trong tương lai.

-Bảng dưới đây mô tả các thuộc tính đầu vào của hệ thống:

purpose và budget là hai trường bắt buộc ở API. Các trường còn lại vẫn được chuẩn hóa thành chuỗi và đưa vào facts, nhưng luật chỉ sử dụng những trường xuất hiện trong phần IF [1].

3.4 Xây dựng tập luật

Tập luật của hệ thống được lưu trong rulebase/rules.json. Phiên bản mã nguồn được khảo sát có 13 luật. Các luật gồm nhóm phân loại theo purpose và nhóm bổ sung ưu tiên theo GPU, ngân sách, pin, RAM hoặc thương hiệu. Bảng 3.2 trình bày chính xác các trường if, then, cf và explain đang được cài đặt; đây là danh sách của phiên bản hiện tại, không phải khẳng định rằng miền tri thức đã bao phủ mọi trường hợp [1].

Hình 3.2. Quy trình xây dựng và kiểm chứng tập luật

3.4.1 Nguyên tắc xây dựng

Tên thuộc tính và giá trị phải trùng với dữ liệu giao diện gửi tới API.

Kết luận THEN phải tạo facts có ý nghĩa cho bước lọc, xếp hạng hoặc giải thích.

Mỗi luật có thông điệp explain rõ ràng.

CF nằm trong khoảng từ 0 đến 1.

Luật tổng quát và luật đặc thù có thể cùng kích hoạt qua nhiều vòng suy diễn.

3.4.2 Danh sách tập luật

3.4.3 Đánh giá độ bao phủ của tập luật

Tập luật bao phủ năm purpose chính nhưng mức chi tiết chưa đồng đều. Gaming có nhiều luật tinh chỉnh hơn các nhóm khác. screen chưa xuất hiện trong luật nào. prefer_battery, prefer_ram và budget_band được tạo ra nhưng chưa được hàm xếp hạng sử dụng; hiện chỉ prefer_brand và need_gpu tác động trực tiếp đến điểm. Các giới hạn này được giữ nguyên trong báo cáo để phản ánh trung thực mã nguồn [1].

3.5 Thiết kế cơ sở dữ liệu

MySQL lưu danh mục laptop trong bảng laptops. Tệp JSON trong thư mục knowledge được dùng để seed; runtime truy vấn MySQL thông qua PyMySQL [1].

Hình 3.3. Sơ đồ dữ liệu bảng laptops trong MySQL

3.6 Thiết kế mô-đun và giải thích

Mô-đun giải thích trả về danh sách reasons, thông tin fired_rules gồm id, explain, conditions và cf, toàn bộ Working Memory, confidence và tên laptop được đề xuất. Đây là dữ liệu để View trình bày cơ sở của kết quả [1].

3.7 Kết luận chương

Chương 3 đã xác định yêu cầu, kiến trúc, dữ liệu đầu vào, 13 luật đang được cài đặt và cấu trúc MySQL. Chương 4 trình bày cách hiện thực các thành phần này.

CHƯƠNG 4: XÂY DỰNG CHƯƠNG TRÌNH

4.1. Lựa chọn ngôn ngữ và công cụ

Để xây dựng hệ chuyên gia tư vấn lựa chọn laptop, nhóm sử dụng ngôn ngữ lập trình Python do đây là ngôn ngữ có cú pháp đơn giản, dễ phát triển các thuật toán suy diễn và hỗ trợ tốt việc xây dựng các ứng dụng trí tuệ nhân tạo.

Trong giai đoạn hiện tại, chương trình được xây dựng dưới dạng giao diện dòng lệnh (Command Line Interface – CLI) nhằm tập trung kiểm chứng tính chính xác của cơ chế suy diễn. Trong tương lai, chương trình có thể được phát triển thành giao diện đồ họa (GUI) bằng Tkinter, PyQt hoặc giao diện Web bằng Flask/Django.

4.2 Cấu trúc chương trính

4.3 Bộ máy suy diễn

InferenceEngine.run thực hiện toàn bộ workflow của chức năng tư vấn: tạo Working Memory, nạp luật, suy diễn tiến, tổng hợp CF, lấy category, phân tích budget, truy vấn ứng viên, xếp hạng và xây dựng giải thích [1].

working_memory = WorkingMemory(facts)

rules = self._rule_loader.load()

fired_rules = self._forward_chain(working_memory, rules)

confidence = self._aggregate_cf(fired_rules)

candidates = self._database.find(category=category, budget=budget, brand=brand)

ranked = self._rank_laptops(candidates, working_memory)

4.4 Cài đặt suy diễn tiến

candidates = [

rule for rule in rules

if rule.get("id") not in fired_ids

and working_memory.matches(rule.get("if", {}))

]

selected = self._conflict.resolve(candidates)

working_memory.update_from_then(selected.get("then", {}))

Thứ tự thực tế là: tìm ứng viên, giải quyết xung đột, sau đó mới kích hoạt luật và cập nhật facts. Khi không còn luật ứng viên, vòng lặp dừng [1].

4.5 Cài đặt giải quyết xung đột

return sorted(

candidates,

key=lambda rule: (

-len(rule.get("if", {})),

-float(rule.get("cf", 0.0)),

),

)[0]

Python sử dụng sắp xếp ổn định, nên luật khai báo trước được giữ lại khi hai tiêu chí trên bằng nhau [1].

4.6 Cài đặt truy vấn và xếp hạng

Database.find xây dựng điều kiện category = %s, price <= %s và brand = %s khi các giá trị tương ứng tồn tại. Tham số được truyền riêng cho cursor.execute. Hàm xếp hạng sử dụng prefer_brand, need_gpu, giá và tên máy [1].

brand_bonus = 1 if prefer_brand and laptop.brand == prefer_brand else 0

gpu_bonus = 1 if need_gpu and "RTX" in laptop.gpu else 0

return (brand_bonus + gpu_bonus, -laptop.price, laptop.name)

4.7 REST API

API sử dụng envelope success/data khi thành công và success/error khi lỗi. /api/recommend yêu cầu Content-Type application/json và bắt buộc có purpose cùng budget [1].

4.8 Minh họa quá trình suy diễn

4.8.1 Trường hợp Gaming, GPU rời, ASUS, ngân sách  30 triệu

Facts đầu vào: purpose = Gaming, budget = 30, ram = 16GB, gpu = Rời, screen = 15.6, battery = Không quan trọng, brand = ASUS.

Ở vòng đầu, các luật R1, R6, R7 và R12 cùng có thể khớp. R6 có hai điều kiện và CF 0,95 nên được chọn trước; sau đó R12, R7 và R1 vẫn có thể lần lượt kích hoạt vì mỗi luật chỉ bị loại khi đã được kích hoạt. Working Memory cuối cùng có category = Gaming, need_gpu = high, prefer_brand = ASUS và budget_band = mid. Hàm xếp hạng cộng điểm cho thương hiệu ASUS và GPU có chuỗi RTX [1].

4.8.2 Trường hợp Văn Phòng cần pin lâu

R8 có hai điều kiện nên được ưu tiên trước R2, sau đó R2 vẫn có thể kích hoạt. Working Memory có category = Office và prefer_battery = high. Tuy nhiên, prefer_battery chưa được sử dụng trong hàm score, vì vậy phiên bản hiện tại chưa cộng điểm trực tiếp theo dung lượng pin [1].

4.9 Kiểm thử

Báo cáo không khẳng định các ca sau đã được chạy nếu chưa có log kiểm thử trong kho mã nguồn. Đây là bộ kịch bản cần thực hiện khi nghiệm thu chương trình.

CHƯƠNG 5: ĐÁNH GIÁ VÀ HƯỚNG PHÁT TRIỂN

5.1. Kết quả đạt được

Xây dựng được ứng dụng Web Flask theo mô hình MVC.

Tách Rule Base khỏi thuật toán suy diễn.

Hiện thực Working Memory, suy diễn tiến và giải quyết xung đột.

Kết nối MySQL để lưu danh mục laptop.

Cung cấp API tư vấn, liệt kê, so sánh và health.

Tạo dữ liệu giải thích gồm luật đã kích hoạt và confidence.

5.2 Ưu điểm

Trách nhiệm giữa View, Controller, Model và Data được phân tách rõ.

Luật có cấu trúc dữ liệu dễ đọc và chỉnh sửa.

Mỗi luật có CF và thông điệp giải thích.

Truy vấn dùng tham số, tránh nối trực tiếp dữ liệu người dùng vào SQL.

Có cơ chế fallback khi không tìm thấy ứng viên theo category và brand.

5.4. Hướng phát triển

Mở rộng cấu trúc điều kiện luật để hỗ trợ toán tử số và khoảng ngân sách.

Bổ sung luật cho màn hình, pin, RAM và các thương hiệu khác.

Xây dựng bảng điểm CPU/GPU và mô hình xếp hạng đa tiêu chí.

Thêm giao diện quản trị luật và kiểm tra trùng lặp/xung đột.

Bổ sung test tự động cho Model và API.

Ghi nhận phản hồi người dùng để đánh giá chất lượng khuyến nghị.

5.5. Kết luận chung

Đề tài đã hiện thực chuỗi xử lý từ thu nhận dữ kiện, suy diễn theo luật, giải quyết xung đột, truy vấn MySQL, xếp hạng đến giải thích kết quả. Báo cáo phân biệt rõ chức năng đã được cài đặt với các đề xuất phát triển, qua đó bảo đảm nội dung có thể đối chiếu trực tiếp với kho mã nguồn.