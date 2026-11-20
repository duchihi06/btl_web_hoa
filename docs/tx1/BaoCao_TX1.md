# TRANG BÌA

**TRƯỜNG**: [TÊN TRƯỜNG]

**BÁO CÁO**: BÀI KIỂM TRA THƯỜNG XUYÊN 1 – KIỂM THỬ ĐƠN VỊ

**HỌC PHẦN**: Kiểm thử phần mềm (IT6084) – Năm học 2026

**ĐỐI TƯỢNG KIỂM THỬ**: Website bán hoa "Tiệm Hoa Nhóm 18" – Hàm `checkout()` (`app.py`)

**SINH VIÊN THỰC HIỆN**: [HỌ VÀ TÊN] – [MSSV] – [LỚP]

**GIẢNG VIÊN HƯỚNG DẪN**: [TÊN GIẢNG VIÊN]

**THỜI GIAN**: [NGÀY/THÁNG/NĂM]

---

# MỤC LỤC

- Bảng đối chiếu yêu cầu đề bài (Bảng 1)
- 1. Giới thiệu và môi trường kiểm thử
  - 1.1. Mục tiêu và phạm vi kiểm thử
  - 1.2. Cấu hình môi trường kiểm thử thực tế
  - 1.3. Phương pháp cô lập dữ liệu và môi trường khi kiểm thử
- 2. Đối tượng kiểm thử và điều kiện đầu vào (Yêu cầu 1)
  - 2.1. Chữ ký hàm, vai trò nghiệp vụ và các phụ thuộc
  - 2.2. Phân tích điều kiện đầu vào, miền giá trị và giá trị biên
  - 2.3. Đầu ra mong đợi và tác dụng phụ
- 3. Phân tích cấu trúc điều khiển (Yêu cầu 2)
  - 3.1. Mã nguồn hàm `checkout()` kèm số dòng thực tế
  - 3.2. Bảng nút và bảng cạnh của đồ thị luồng điều khiển (CFG)
  - 3.3. Sơ đồ đồ thị luồng điều khiển (CFG)
  - 3.4. Tính toán độ phức tạp Cyclomatic V(G)
  - 3.5. Danh sách các đường cơ bản độc lập
- 4. Thiết kế test case (Yêu cầu 3)
  - 4.1. Chiến lược thiết kế và danh sách chi tiết 18 test case
  - 4.2. Bảng liên kết test case với điều kiện/nhánh và đường cơ bản (SP3)
- 5. Mã nguồn unit test (Yêu cầu 4, SP1)
  - 5.1. Cấu trúc thư mục kiểm thử và quy ước đặt tên
  - 5.2. Mã nguồn `tests/conftest.py`
  - 5.3. Mã nguồn `tests/test_checkout.py`
  - 5.4. Hướng dẫn thực thi lại bộ unit test
- 6. Kết quả thực thi test (Yêu cầu 4 và 5, SP2)
  - 6.1. Lệnh chạy và kết quả đầu ra nguyên văn của `pytest`
  - 6.2. Bảng tổng hợp kết quả thực thi unit test
  - 6.3. Phân tích các ca kiểm thử thất bại và danh mục lỗi phát hiện được
  - 6.4. Minh họa kiểm thử tự động trên trình duyệt (Tài liệu bổ sung)
- 7. Báo cáo bao phủ mã và nhận xét (Yêu cầu 5, SP4)
  - 7.1. Lệnh đo và kết quả bao phủ mã từ terminal
  - 7.2. Phân tích số liệu độ bao phủ mã ở hai mức (toàn file `app.py` và vùng đối tượng kiểm thử)
  - 7.3. Đối chiếu số lượng test case với độ phức tạp V(G)
  - 7.4. Phân tích các dòng lệnh và nhánh chưa được bao phủ
  - 7.5. Nhận xét về mức độ đạt được, hạn chế của độ bao phủ mã, tính nhất quán nghiệp vụ và kiểm thử đột biến
- 8. Kết luận và hướng cải thiện
  - 8.1. Tóm tắt kết quả kiểm thử
  - 8.2. Đề xuất cải thiện mã nguồn
- Phụ lục A: Cây thư mục nộp bài và hướng dẫn chạy lại unit test
- Phụ lục B: Hướng dẫn chạy lại phần minh họa trình duyệt

---

# BẢNG ĐỐI CHIẾU YÊU CẦU ĐỀ BÀI

Bảng 1 trình bày sự ánh xạ giữa 5 yêu cầu chuyên môn, 4 sản phẩm bắt buộc của đề bài (kèm phần minh họa bổ sung) với các mục tương ứng trong báo cáo và các tệp tin bàn giao.

**Bảng 1. Bảng đối chiếu các yêu cầu và sản phẩm của đề bài**

| Yêu cầu / Sản phẩm của đề | Mục trong báo cáo | File nộp kèm |
| :--- | :--- | :--- |
| Yêu cầu 1: Xác định đối tượng cần kiểm thử và các điều kiện đầu vào quan trọng | Mục 1.1, Mục 2 (2.1, 2.2, 2.3), Bảng 3, Bảng 4 | `docs/tx1/02_doi_tuong.md`, `app.py` (dòng 256–283) |
| Yêu cầu 2: Phân tích cấu trúc điều khiển của ít nhất một phương thức có logic xử lý phù hợp | Mục 3 (3.1 – 3.5), Bảng 5, Bảng 6, Bảng 7, Hình 1 | `docs/tx1/03_cfg.md`, `docs/tx1/final/img/cfg.png` |
| Yêu cầu 3: Thiết kế test case hướng tới bao phủ câu lệnh và nhánh; áp dụng kiểm thử đường dẫn cơ bản | Mục 4 (4.1, 4.2), Bảng 8, Bảng 9, Bảng 10 | `docs/tx1/04_testcases.md` |
| Yêu cầu 4: Viết và chạy tối thiểu 6 unit test bằng framework phù hợp với ngôn ngữ của dự án | Mục 5 (5.1 – 5.4), Mục 6 (6.1, 6.2), Bảng 11 | `tests/conftest.py`, `tests/test_checkout.py`, `pytest.ini` |
| Yêu cầu 5: Báo cáo kết quả thực thi và nhận xét về mức độ bao phủ đạt được | Mục 6 (6.1 – 6.3), Mục 7 (7.1 – 7.5), Bảng 11, Bảng 12, Bảng 14, Bảng 15, Bảng 16 | `docs/tx1/05_ket_qua_test.txt`, `docs/tx1/06_coverage.txt`, `docs/tx1/06_coverage_tomtat.md`, `docs/tx1/07_nhan_xet.md` |
| Sản phẩm 1 (SP1): Mã nguồn unit test | Mục 5 (5.2, 5.3) | `tests/conftest.py`, `tests/test_checkout.py` |
| Sản phẩm 2 (SP2): Kết quả thực thi test | Mục 6 (6.1, 6.2, 6.3), Bảng 11, Bảng 12, Hình 2 | `docs/tx1/05_ket_qua_test.txt` |
| Sản phẩm 3 (SP3): Bảng liên kết test case với các điều kiện hoặc nhánh cần kiểm tra | Mục 4.2, Bảng 9, Bảng 10 | `docs/tx1/04_testcases.md` |
| Sản phẩm 4 (SP4): Báo cáo bao phủ mã | Mục 7 (7.1 – 7.5), Bảng 14, Bảng 15, Bảng 16, Hình 11, Hình 12, Hình 13 | `docs/tx1/06_coverage.txt`, `docs/tx1/final/coverage.json`, `docs/tx1/htmlcov/index.html`, `docs/tx1/07_nhan_xet.md` |
| Minh họa kiểm thử trình duyệt (tài liệu bổ sung, ngoài 4 sản phẩm bắt buộc) | Mục 6.4, Bảng 13, Hình 3 – Hình 10, Phụ lục B | `tests_browser/test_checkout_browser.py`, `docs/tx1/final/ket_qua_browser.txt`, các ảnh chụp minh họa |

---

# 1. GIỚI THIỆU VÀ MÔI TRƯỜNG KIỂM THỬ

## 1.1. Mục tiêu và phạm vi kiểm thử
Báo cáo trình bày quá trình phân tích, thiết kế, cài đặt và đánh giá kết quả kiểm thử đơn vị (Unit Testing) cho hệ thống website thương mại điện tử "Tiệm Hoa Nhóm 18" được xây dựng bằng ngôn ngữ Python (Flask framework) và hệ quản trị cơ sở dữ liệu SQLite.

- **Đối tượng kiểm thử chính**: Phương thức xử lý đặt hàng `checkout()` nằm tại dòng 256–283 trong tệp nguồn `app.py`.
- **Các hàm phụ trợ trực tiếp được kiểm thử bao phủ mở rộng**: Decorator kiểm tra đăng nhập `@login_required` (`app.py`, dòng 124–131) và hàm truy vấn chi tiết giỏ hàng `get_cart_items()` (`app.py`, dòng 111–122).
- **Mục tiêu kiểm thử**: Đạt độ bao phủ câu lệnh (Statement Coverage – C0) và độ bao phủ nhánh (Branch Coverage – C1) tối đa trên vùng mã đối tượng kiểm thử theo phương pháp kiểm thử đường dẫn cơ bản (Basis Path Testing), đồng thời phát hiện các khiếm khuyết về logic nghiệp vụ, toàn vẹn dữ liệu và an toàn thông tin.

## 1.2. Cấu hình môi trường kiểm thử thực tế
Quá trình thực thi kiểm thử và đo độ bao phủ mã được tiến hành trên môi trường ảo (`venv`) của dự án với thông số phiên bản thực tế được trình bày tại Bảng 2.

**Bảng 2. Cấu hình môi trường kiểm thử thực tế**

| Thành phần môi trường | Phiên bản / Thông số thực tế | Vai trò trong dự án |
| :--- | :--- | :--- |
| Hệ điều hành | Windows 10/11 64-bit (`win32`) | Nền tảng thực thi kiểm thử |
| Trình thông dịch Python | Python `3.14.6` (MSC v.1944 64 bit AMD64) | Môi trường chạy ứng dụng và kiểm thử |
| Web Framework | Flask `3.1.3` | Cung cấp ngữ cảnh ứng dụng, `test_client` và định tuyến |
| Cơ sở dữ liệu | SQLite3 (thư viện chuẩn `sqlite3`) | Lưu trữ dữ liệu người dùng, sản phẩm và đơn hàng |
| Framework kiểm thử đơn vị | `pytest` `9.2.0` (kèm `pluggy` `1.7.0`) | Quản lý fixture, thực thi test case và kiểm tra `assert` |
| Công cụ đo độ bao phủ mã | `pytest-cov` `7.1.0` / `coverage` `7.17.0` | Đo độ bao phủ câu lệnh, nhánh và xuất báo cáo HTML/JSON |
| Công cụ minh họa trình duyệt | `selenium` `4.52.0` (Google Chrome) | Chạy minh họa bổ sung trên giao diện web (ngoài phạm vi SP1–SP4) |

## 1.3. Phương pháp cô lập dữ liệu và môi trường khi kiểm thử
Để đảm bảo tính độc lập giữa các ca kiểm thử và tuân thủ nguyên tắc không làm thay đổi cơ sở dữ liệu thật (`shop.db`), hệ thống sử dụng hai fixture trong tệp `tests/conftest.py`:
1. **Fixture `test_db(tmp_path, monkeypatch)`**: Sử dụng fixture `tmp_path` của `pytest` để khởi tạo một tệp cơ sở dữ liệu SQLite tạm thời (`test_shop.db`) trong thư mục tạm của hệ điều hành cho từng hàm kiểm thử. Tiếp đó, fixture `monkeypatch` thực hiện ghi đè thuộc tính `app.DB_PATH` trỏ sang đường dẫn tệp tạm này trước khi gọi `init_db()` tạo cấu trúc bảng (`users`, `products`, `orders`) và chèn bản ghi khách hàng mẫu (`user_id = 1`).
2. **Fixture `client(test_db)`**: Kích hoạt chế độ `app.config["TESTING"] = True`, tắt kiểm tra CSRF và khởi tạo đối tượng `app.test_client()` để giả lập các yêu cầu HTTP `GET`/`POST` kèm giao dịch phiên (`session_transaction`) ngay trong bộ nhớ mà không cần mở cổng mạng.

Ngoài ra, dự án có tệp `tests/test_smoke.py` chứa 2 hàm smoke test dùng để xác nhận môi trường `pytest` hoạt động và kiểm tra khả năng nạp đối tượng hàm `checkout` từ `app.py`.

---

# 2. ĐỐI TƯỢNG KIỂM THỬ VÀ ĐIỀU KIỆN ĐẦU VÀO (YÊU CẦU 1)

## 2.1. Chữ ký hàm, vai trò nghiệp vụ và các phụ thuộc
Hàm `checkout()` được định nghĩa tại dòng 256–283 của tệp `app.py` với chữ ký như sau:

```python
@app.route("/checkout", methods=["GET", "POST"])
@login_required
def checkout():
```

**Vai trò nghiệp vụ**: Hàm `checkout()` là điểm xử lý trung tâm chuyển đổi giỏ hàng của khách hàng thành đơn đặt hàng chính thức:
- Khi nhận yêu cầu `GET /checkout`: Kiểm tra giỏ hàng; nếu giỏ hàng có sản phẩm hợp lệ thì hiển thị trang xác nhận thanh toán (`checkout.html`) kèm danh sách mặt hàng và tổng tiền.
- Khi nhận yêu cầu `POST /checkout`: Thu thập và cắt khoảng trắng hai đầu (`.strip()`) của ba trường thông tin nhận hàng (`receiver`, `phone`, `address`). Nếu thiếu bất kỳ trường nào thì phát thông báo lỗi và hiển thị lại biểu mẫu thanh toán. Nếu đầy đủ cả ba trường thì tạo bản chụp dữ liệu mặt hàng (snapshot JSON), ghi bản ghi đơn hàng mới vào bảng `orders` với trạng thái mặc định `'Chờ xử lý'`, xóa giỏ hàng khỏi `session` và chuyển hướng sang trang lịch sử đơn hàng (`/orders`).

**Các thành phần phụ thuộc**:
- Decorator `@login_required` (dòng 124–131): Kiểm tra khóa `"user_id"` trong `session`; nếu chưa đăng nhập thì chuyển hướng về `/login`.
- Hàm `get_cart_items()` (dòng 111–122): Đọc `session.get("cart", {})`, truy vấn bảng `products` theo từng mã sản phẩm `pid` và tính tổng tiền `total = sum(price * qty)`.
- Hàm `get_db()` (dòng 37–41): Cung cấp kết nối SQLite gắn với đối tượng `g` của Flask.
- Ngữ cảnh Flask (`request`, `session`, `flash`, `redirect`, `url_for`, `render_template`).

## 2.2. Phân tích điều kiện đầu vào, miền giá trị và giá trị biên
Toàn bộ dữ liệu đầu vào của `checkout()` được tiếp nhận qua `session`, `request` và trạng thái bảng `products` trong cơ sở dữ liệu. Bảng 3 tổng hợp các điều kiện đầu vào, miền giá trị hợp lệ, miền không hợp lệ và các giá trị biên quan trọng.

**Bảng 3. Bảng phân tích các điều kiện đầu vào của hàm checkout()**

| Đầu vào | Miền hợp lệ | Miền không hợp lệ | Giá trị biên |
| :--- | :--- | :--- | :--- |
| `session['user_id']` (Số nguyên) | ID người dùng tồn tại trong bảng `users` (`user_id >= 1`) | Không tồn tại khóa `'user_id'` trong `session` (`None`), hoặc `user_id` không tồn tại trong bảng `users` (`999999`) | `user_id = 1` (biên hợp lệ tối thiểu); không có `'user_id'` (chưa đăng nhập); `user_id = 999999` (khóa ngoại không tồn tại) |
| `session['cart']` (Từ điển `{pid: qty}`) | Từ điển không rỗng, `pid` tồn tại trong bảng `products` và số lượng `qty >= 1` | Từ điển rỗng `{}`, `pid` không tồn tại trong bảng `products` (`"9999"`), hoặc số lượng `qty <= 0` | `cart = {}` (0 mặt hàng); `cart = {"1": 1}` (1 mặt hàng, số lượng 1); `cart = {"1": 0}` (biên số lượng 0); `cart = {"1": -2}` (số lượng âm) |
| `request.method` (Chuỗi ký tự) | `"GET"`, `"POST"` | Các phương thức HTTP khác (`PUT`, `DELETE` bị Flask chặn với mã 405) | `"GET"` (hiển thị trang); `"POST"` (gửi biểu mẫu đặt hàng) |
| `request.form['receiver']` (Chuỗi ký tự) | Chuỗi khác rỗng sau khi `.strip()` (độ dài `>= 1` ký tự), không chứa mã kịch bản độc hại | Chuỗi rỗng `""`, chuỗi chỉ chứa khoảng trắng `"   "`, hoặc chuỗi chứa thẻ HTML/JavaScript (`<script>...`) | `""` (0 ký tự); `"   "` (toàn khoảng trắng, sau `.strip()` còn 0 ký tự); `" B "` (sau `.strip()` còn đúng 1 ký tự `"B"`) |
| `request.form['phone']` (Chuỗi ký tự) | Chuỗi chữ số điện thoại hợp lệ (10 chữ số theo quy tắc nghiệp vụ; trong code hiện tại chỉ kiểm tra độ dài sau `.strip() >= 1`) | Chuỗi rỗng `""`, chuỗi toàn khoảng trắng `"    "`, chuỗi chứa chữ cái `"so_dien_thoai_sai"`, hoặc chuỗi quá ngắn `"123"` | `""` (0 ký tự); `"    "` (toàn khoảng trắng); `" 9 "` (1 ký tự sau `.strip()` – biên theo code); `"123"` (3 chữ số – biên lỗi theo nghiệp vụ) |
| `request.form['address']` (Chuỗi ký tự) | Chuỗi địa chỉ nhận hàng có độ dài sau `.strip() >= 1` ký tự | Chuỗi rỗng `""`, chuỗi chỉ chứa khoảng trắng `"   "` | `""` (0 ký tự); `" X "` (sau `.strip()` còn đúng 1 ký tự `"X"`) |
| Bản ghi bảng `products` (SQLite Row) | Tồn tại bản ghi sản phẩm có `id = pid` và `price > 0` | Bản ghi sản phẩm đã bị xóa hoặc không tồn tại (`product is None`) | Giỏ có 1 loại hoa (`{"1": 2}`); giỏ có nhiều loại hoa (`{"1": 1, "2": 3}`); mã sản phẩm `"9999"` không có trong bảng `products` |

## 2.3. Đầu ra mong đợi và tác dụng phụ
Các kết quả trả về và tác dụng phụ của hàm `checkout()` ứng với từng trạng thái đầu vào được quy định tại Bảng 4.

**Bảng 4. Đầu ra mong đợi và tác dụng phụ của hàm checkout()**

| Tình huống xử lý | Phản hồi HTTP / Điều hướng | Thông báo Flash (`session['_flashes']`) | Thay đổi CSDL (`orders`) và `session['cart']` |
| :--- | :--- | :--- | :--- |
| Chưa đăng nhập (`'user_id' not in session`) | HTTP `302 Found` chuyển hướng tới `/login` | `("error", "Vui lòng đăng nhập để tiếp tục.")` | Không ghi vào bảng `orders`; giữ nguyên `session` |
| Giỏ hàng rỗng hoặc mọi `pid` trong giỏ đều không tồn tại trong DB (`items == []`) | HTTP `302 Found` chuyển hướng tới `/cart` | `("error", "Giỏ hàng đang trống.")` | Không ghi vào bảng `orders`; giữ nguyên `session['cart']` |
| Yêu cầu `GET` khi giỏ hàng có sản phẩm hợp lệ | HTTP `200 OK` hiển thị template `checkout.html` kèm `items` và `total` | Không phát sinh thông báo mới | Không ghi vào bảng `orders`; giữ nguyên `session['cart']` |
| Yêu cầu `POST` nhưng thiếu `receiver`, `phone` hoặc `address` (sau `.strip()`) | HTTP `200 OK` hiển thị lại `checkout.html` kèm `items` và `total` | `("error", "Vui lòng điền đầy đủ thông tin nhận hàng.")` | Không ghi vào bảng `orders`; giữ nguyên `session['cart']` |
| Yêu cầu `POST` hợp lệ đầy đủ thông tin | HTTP `302 Found` chuyển hướng tới `/orders` | `("success", "Đặt hàng thành công!")` | Thêm 1 bản ghi vào bảng `orders` (`status = 'Chờ xử lý'`), gọi `db.commit()`; xóa `session['cart']` bằng `session.pop("cart", None)` |
| Gọi trực tiếp `checkout()` ngoài ngữ cảnh Flask Request | Phát sinh ngoại lệ `RuntimeError` | Không áp dụng | Không thay đổi CSDL |

---

# 3. PHÂN TÍCH CẤU TRÚC ĐIỀU KHIỂN (YÊU CẦU 2)

## 3.1. Mã nguồn hàm `checkout()` kèm số dòng thực tế
Qua xác minh trực tiếp tệp `app.py`, phương thức `checkout()` nằm chính xác từ dòng 256 đến dòng 283:

```python
256: @app.route("/checkout", methods=["GET", "POST"])
257: @login_required
258: def checkout():
259:     items, total = get_cart_items()
260:     if not items:
261:         flash("Giỏ hàng đang trống.", "error")
262:         return redirect(url_for("cart"))
263: 
264:     if request.method == "POST":
265:         receiver = request.form.get("receiver", "").strip()
266:         phone = request.form.get("phone", "").strip()
267:         address = request.form.get("address", "").strip()
268: 
269:         if not receiver or not phone or not address:
270:             flash("Vui lòng điền đầy đủ thông tin nhận hàng.", "error")
271:         else:
272:             detail = [{"name": it["product"]["name"], "quantity": it["quantity"], "price": it["product"]["price"]} for it in items]
273:             db = get_db()
274:             db.execute(
275:                 "INSERT INTO orders (user_id, detail, total, receiver, phone, address, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
276:                 (session["user_id"], json.dumps(detail, ensure_ascii=False), total, receiver, phone, address, datetime.now().strftime("%d/%m/%Y %H:%M"))
277:             )
278:             db.commit()
279:             session.pop("cart", None)
280:             flash("Đặt hàng thành công!", "success")
281:             return redirect(url_for("orders"))
282: 
283:     return render_template("checkout.html", items=items, total=total)
```

## 3.2. Bảng nút và bảng cạnh của đồ thị luồng điều khiển (CFG)
Để xây dựng Đồ thị luồng điều khiển (Control Flow Graph – CFG) chính xác phục vụ kiểm thử hộp trắng, biểu thức điều kiện ghép `if not receiver or not phone or not address:` tại dòng 269 được phân rã thành 3 nút vị từ đơn (Nút 6, Nút 7, Nút 8) theo đúng cơ chế đánh giá đoản mạch (short-circuit evaluation) của ngôn ngữ Python. Đồng thời, ba điểm thoát `return` (dòng 262, 281, 283) được gom về một nút thoát ảo (`Nút Exit`).

Bảng 5 liệt kê 12 nút (`N = 12`) và Bảng 6 liệt kê 16 cạnh có hướng (`E = 16`) của đồ thị CFG.

**Bảng 5. Bảng nút của đồ thị luồng điều khiển (CFG) hàm checkout()**

| Số nút | Dòng code trong `app.py` | Phân loại nút | Nội dung câu lệnh / Biểu thức điều kiện |
| :---: | :---: | :---: | :--- |
| Nút 1 | 258 – 259 | Khối tuần tự | Khởi đầu hàm; gọi `items, total = get_cart_items()` |
| Nút 2 | 260 | Điểm quyết định (P1) | `if not items:` (Kiểm tra danh sách mặt hàng rỗng) |
| Nút 3 | 261 – 262 | Khối tuần tự | `flash("Giỏ hàng đang trống.", "error")` và `return redirect(url_for("cart"))` |
| Nút 4 | 264 | Điểm quyết định (P2) | `if request.method == "POST":` |
| Nút 5 | 265 – 267 | Khối tuần tự | Đọc dữ liệu biểu mẫu và gọi `.strip()` cho `receiver`, `phone`, `address` |
| Nút 6 | 269 (a) | Điểm quyết định (P3) | `not receiver` (Điều kiện đơn thứ nhất tại dòng 269) |
| Nút 7 | 269 (b) | Điểm quyết định (P4) | `not phone` (Điều kiện đơn thứ hai tại dòng 269, chỉ xét khi Nút 6 Sai) |
| Nút 8 | 269 (c) | Điểm quyết định (P5) | `not address` (Điều kiện đơn thứ ba tại dòng 269, chỉ xét khi Nút 7 Sai) |
| Nút 9 | 270 | Khối tuần tự | `flash("Vui lòng điền đầy đủ thông tin nhận hàng.", "error")` |
| Nút 10 | 283 | Khối tuần tự | `return render_template("checkout.html", items=items, total=total)` |
| Nút 11 | 272 – 281 | Khối tuần tự | Tạo `detail`, thực thi `INSERT INTO orders`, `db.commit()`, `session.pop("cart", None)`, `flash("Đặt hàng thành công!", "success")`, `return redirect(url_for("orders"))` |
| Nút Exit | – | Nút thoát ảo | Điểm kết thúc chung hợp nhất các lệnh `return` ở Nút 3, Nút 10 và Nút 11 |

**Bảng 6. Bảng cạnh của đồ thị luồng điều khiển (CFG) hàm checkout()**

| Mã cạnh | Từ nút | Đến nút | Nhãn nhánh | Ý nghĩa chuyển điều khiển |
| :---: | :---: | :---: | :---: | :--- |
| `e1` | Nút 1 | Nút 2 | Tuần tự | Lấy xong dữ liệu giỏ hàng, chuyển sang kiểm tra `not items` |
| `e2` | Nút 2 | Nút 3 | Đúng (`True`) | Giỏ hàng rỗng (`items == []`), chuyển vào khối báo lỗi giỏ trống |
| `e3` | Nút 2 | Nút 4 | Sai (`False`) | Giỏ hàng có sản phẩm (`items != []`), chuyển sang kiểm tra phương thức HTTP |
| `e4` | Nút 3 | Nút Exit | Tuần tự | Kết thúc hàm sau khi trả về phản hồi chuyển hướng `/cart` |
| `e5` | Nút 4 | Nút 5 | Đúng (`True`) | Phương thức là `POST`, tiến hành trích xuất dữ liệu từ `request.form` |
| `e6` | Nút 4 | Nút 10 | Sai (`False`) | Phương thức không phải `POST` (tức `GET`), chuyển xuống hiển thị `checkout.html` |
| `e7` | Nút 5 | Nút 6 | Tuần tự | Cắt khoảng trắng xong, bắt đầu kiểm tra điều kiện đơn `not receiver` |
| `e8` | Nút 6 | Nút 9 | Đúng (`True`) | `receiver` rỗng, đoản mạch biểu thức `or` và nhảy thẳng vào khối báo lỗi Nút 9 |
| `e9` | Nút 6 | Nút 7 | Sai (`False`) | `receiver` khác rỗng, chuyển sang kiểm tra điều kiện thứ hai `not phone` |
| `e10` | Nút 7 | Nút 9 | Đúng (`True`) | `phone` rỗng, đoản mạch biểu thức `or` và nhảy vào khối báo lỗi Nút 9 |
| `e11` | Nút 7 | Nút 8 | Sai (`False`) | `phone` khác rỗng, chuyển sang kiểm tra điều kiện thứ ba `not address` |
| `e12` | Nút 8 | Nút 9 | Đúng (`True`) | `address` rỗng, biểu thức điều kiện nhận giá trị Đúng và vào Nút 9 |
| `e13` | Nút 8 | Nút 11 | Sai (`False`) | Cả 3 trường `receiver`, `phone`, `address` đều khác rỗng, chuyển vào khối lưu đơn Nút 11 |
| `e14` | Nút 9 | Nút 10 | Tuần tự | Sau khi phát thông báo lỗi thiếu thông tin, chương trình rơi xuống dòng 283 để hiển thị lại form |
| `e15` | Nút 10 | Nút Exit | Tuần tự | Kết thúc hàm sau khi trả về giao diện `checkout.html` |
| `e16` | Nút 11 | Nút Exit | Tuần tự | Kết thúc hàm sau khi lưu đơn hàng và chuyển hướng về `/orders` |

## 3.3. Sơ đồ đồ thị luồng điều khiển (CFG)
Hình 1 biểu diễn trực quan đồ thị luồng điều khiển của hàm `checkout()`, trong đó các nút điểm quyết định (Nút 2, 4, 6, 7, 8) được ký hiệu bằng hình thoi, các khối lệnh tuần tự (Nút 1, 3, 5, 9, 10, 11) được ký hiệu bằng hình chữ nhật bo góc, và nút kết thúc (`Nút Exit`) được ký hiệu bằng hình elip.

![Hình 1. Đồ thị luồng điều khiển (CFG) của hàm checkout()](img/cfg.png)

*Hình 1. Đồ thị luồng điều khiển (CFG) của hàm checkout() (Tệp ảnh: `docs/tx1/final/img/cfg.png`)*

Sơ đồ cấu trúc dạng văn bản tương đương của Hình 1:
```text
[Nút 1: items, total = get_cart_items()]
       | (e1)
       v
  <Nút 2: not items> --- (e2: Đúng) ---> [Nút 3: flash lỗi, redirect('/cart')]
       |                                         | (e4)
   (e3: Sai)                                     |
       v                                         |
  <Nút 4: method == 'POST'> -- (e6: Sai - GET) --+----------------------------+
       |                                         |                            |
   (e5: Đúng)                                    |                            |
       v                                         |                            |
[Nút 5: Lấy & strip receiver, phone, address]    |                            |
       | (e7)                                    |                            |
       v                                         |                            |
  <Nút 6: not receiver> --- (e8: Đúng) ----------+--> [Nút 9: flash lỗi]      |
       |                                         |           | (e14)          |
   (e9: Sai)                                     |           v                |
       v                                         |    [Nút 10: render         |
  <Nút 7: not phone> ------ (e10: Đúng) ---------+     checkout.html] <-------+
       |                                         |           | (e15)
   (e11: Sai)                                    |           |
       v                                         |           |
  <Nút 8: not address> ---- (e12: Đúng) ---------+           |
       |                                         |           |
   (e13: Sai)                                    |           |
       v                                         |           |
[Nút 11: INSERT orders, commit, pop cart,        |           |
         flash success, redirect('/orders')]     |           |
       | (e16)                                   |           |
       v                                         v           v
     (==================== Nút Exit: Kết thúc hàm ====================)
```

## 3.4. Tính toán độ phức tạp Cyclomatic V(G)
Độ phức tạp Cyclomatic `V(G)` của McCabe đo số lượng đường dẫn tuyến tính độc lập trong đồ thị luồng điều khiển của một phương thức, từ đó xác định cận dưới số lượng ca kiểm thử cần thiết để đạt bao phủ nhánh 100%.

1. **Cách 1 – Tính theo số cạnh (`E`) và số nút (`N`)**:
   - Công thức: `V(G) = E - N + 2`
   - Thay số từ Bảng 5 (`N = 12`) và Bảng 6 (`E = 16`):
     `V(G) = 16 - 12 + 2 = 6`
2. **Cách 2 – Tính theo số điểm quyết định nhị phân (`P`)**:
   - Công thức: `V(G) = P + 1`
   - Đồ thị có `P = 5` nút vị từ rẽ nhánh nhị phân gồm: Nút 2 (`not items`), Nút 4 (`request.method == "POST"`), Nút 6 (`not receiver`), Nút 7 (`not phone`) và Nút 8 (`not address`).
   - Thay số: `V(G) = 5 + 1 = 6`

**Kết luận**: Hai phương pháp tính đều cho kết quả khớp tuyệt đối là **`V(G) = 6`**, khẳng định tính chính xác của bảng nút và bảng cạnh đã xây dựng.

## 3.5. Danh sách các đường cơ bản độc lập
Với `V(G) = 6`, tập hợp 6 đường cơ bản độc lập tuyến tính (`P1` đến `P6`) đi từ `Nút 1` đến `Nút Exit` được xác định tại Bảng 7. Mỗi đường cơ bản giới thiệu ít nhất một cạnh mới chưa từng xuất hiện ở các đường trước đó.

**Bảng 7. Danh sách 6 đường cơ bản độc lập (P1 – P6) của hàm checkout()**

| Ký hiệu đường | Dãy nút đi qua trên CFG | Dãy cạnh đi qua | Cạnh mới được phủ | Điều kiện đầu vào kích hoạt đường cơ bản |
| :---: | :--- | :--- | :---: | :--- |
| **P1** | `1 -> 2 -> 3 -> Exit` | `e1, e2, e4` | `e1, e2, e4` | Đã đăng nhập; giỏ hàng trống (`items == []`) |
| **P2** | `1 -> 2 -> 4 -> 10 -> Exit` | `e1, e3, e6, e15` | `e3, e6, e15` | Đã đăng nhập; giỏ hàng có hoa (`items != []`); `request.method == "GET"` |
| **P3** | `1 -> 2 -> 4 -> 5 -> 6 -> 9 -> 10 -> Exit` | `e1, e3, e5, e7, e8, e14, e15` | `e5, e7, e8, e14` | Đã đăng nhập; `items != []`; `method == "POST"`; `receiver.strip() == ""` |
| **P4** | `1 -> 2 -> 4 -> 5 -> 6 -> 7 -> 9 -> 10 -> Exit` | `e1, e3, e5, e7, e9, e10, e14, e15` | `e9, e10` | Đã đăng nhập; `items != []`; `method == "POST"`; `receiver.strip() != ""`; `phone.strip() == ""` |
| **P5** | `1 -> 2 -> 4 -> 5 -> 6 -> 7 -> 8 -> 9 -> 10 -> Exit` | `e1, e3, e5, e7, e9, e11, e12, e14, e15` | `e11, e12` | Đã đăng nhập; `items != []`; `method == "POST"`; `receiver.strip() != ""`; `phone.strip() != ""`; `address.strip() == ""` |
| **P6** | `1 -> 2 -> 4 -> 5 -> 6 -> 7 -> 8 -> 11 -> Exit` | `e1, e3, e5, e7, e9, e11, e13, e16` | `e13, e16` | Đã đăng nhập; `items != []`; `method == "POST"`; cả 3 trường `receiver`, `phone`, `address` đều khác rỗng sau khi `.strip()` |

---

# 4. THIẾT KẾ TEST CASE (YÊU CẦU 3)

## 4.1. Chiến lược thiết kế và danh sách chi tiết 18 test case
Để đảm bảo chất lượng kiểm thử toàn diện cả về mặt cấu trúc hộp trắng lẫn nghiệp vụ hộp đen, chiến lược thiết kế test case kết hợp 4 kỹ thuật:
- **Kiểm thử đường dẫn cơ bản (Basis Path Testing)**: Thiết kế các ca kiểm thử `TC01, TC02, TC03, TC05, TC07, TC08` tương ứng với 6 đường cơ bản `P1–P6` nhằm đạt độ bao phủ câu lệnh (C0 – tỷ lệ câu lệnh thực thi được chạy ít nhất một lần) và độ bao phủ nhánh (C1 – tỷ lệ nhánh rẽ Đúng/Sai tại mọi điểm quyết định được duyệt qua) đạt 100% trên thân hàm `checkout()`.
- **Phân tích giá trị biên (Boundary Value Analysis)**: Bổ sung `TC04, TC06, TC09, TC10` để kiểm tra biên của thao tác cắt khoảng trắng `.strip()` (chuỗi chỉ gồm khoảng trắng đưa về độ dài `0`, chuỗi có độ dài biên tối thiểu `1` ký tự sau khi cắt khoảng trắng) và giỏ hàng chứa nhiều mặt hàng.
- **Kiểm thử săn lỗi nghiệp vụ và an toàn thông tin (Defect Hunting)**: Thiết kế `TC11–TC16` dựa trên đặc tả nghiệp vụ thực tế (định dạng và độ dài số điện thoại, ràng buộc số lượng dương, làm sạch dữ liệu đầu vào, ràng buộc khóa ngoại `user_id`) để phát hiện các lỗi do thiếu câu lệnh kiểm tra trong mã nguồn hiện tại.
- **Kiểm thử bổ sung nhánh ở hàm phụ trợ trực tiếp**: Thiết kế `TC17` và `TC18` để phủ kín nhánh chưa đăng nhập của decorator `@login_required` (dòng 127–129) và nhánh mã sản phẩm không tồn tại trong cơ sở dữ liệu của hàm `get_cart_items()` (dòng 118 -> 116).

Bảng 8 trình bày chi tiết toàn bộ 18 test case (`TC01–TC18`) theo đúng cấu trúc 8 cột chuẩn.

**Bảng 8. Danh sách chi tiết 18 test case kiểm thử hàm checkout()**

| Mã TC | Test case (Mô tả kịch bản và dữ liệu nhập) | Mục đích | Kết quả mong đợi | Kết quả thực tế | Trạng thái lỗi | Đường cơ bản | Câu lệnh / Nhánh được phủ |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| **TC01** | Khách hàng đã đăng nhập (`session['user_id'] = 1`), giỏ hàng rỗng (`session['cart'] = {}`), gửi yêu cầu `GET /checkout`. | Kiểm tra rào chắn từ chối thanh toán khi giỏ hàng không có sản phẩm. | Trả về HTTP `302` chuyển hướng về `/cart`; flash lỗi `"Giỏ hàng đang trống."`; bảng `orders` không phát sinh bản ghi mới. | Trả về HTTP `302` chuyển hướng về `/cart`; flash lỗi `"Giỏ hàng đang trống."`. (`PASSED`) | Không có lỗi | `P1` | Dòng 258–262; Nút 2 (`not items` = Đúng), cạnh `e1, e2, e4` |
| **TC02** | Khách hàng đã đăng nhập (`user_id = 1`), giỏ hàng có 2 bó Hoa hồng đỏ (`cart = {'1': 2}`, đơn giá 350.000 đ), gửi yêu cầu `GET /checkout`. | Kiểm tra hiển thị giao diện trang thanh toán và tính tổng tiền giỏ hàng với phương thức `GET`. | Trả về HTTP `200`, hiển thị `checkout.html` có tên `"Hoa hồng đỏ"`, tổng tiền `"700.000"`; `session['cart']` giữ nguyên `{'1': 2}`. | Trả về HTTP `200`, HTML chứa `"Hoa hồng đỏ"` và `"700.000"`; giỏ hàng giữ nguyên. (`PASSED`) | Không có lỗi | `P2` | Dòng 258–260, 264, 283; Nút 2 (Sai), Nút 4 (`POST` = Sai), cạnh `e3, e6, e15` |
| **TC03** | Khách hàng đã đăng nhập (`user_id = 1`), giỏ hàng `{'1': 1}`, gửi `POST /checkout` với `receiver = ""`, `phone = "0912345678"`, `address = "Số 1 Đại Cồ Việt, Hà Nội"`. | Kiểm tra nhánh bắt lỗi khi bỏ trống trường tên người nhận (`receiver`). | Trả về HTTP `200`, hiển thị lại form kèm thông báo `"Vui lòng điền đầy đủ thông tin nhận hàng."`; bảng `orders` có `0` bản ghi. | Trả về HTTP `200`, hiển thị đúng thông báo lỗi; bảng `orders` có `0` bản ghi. (`PASSED`) | Không có lỗi | `P3` | Dòng 258–260, 264–270, 283; Nút 4 (Đúng), Nút 6 (`not receiver` = Đúng), cạnh `e5, e7, e8, e14` |
| **TC04** | Khách hàng đã đăng nhập (`user_id = 1`), giỏ hàng `{'1': 1}`, gửi `POST /checkout` với giá trị biên `receiver = "   "` (chỉ gồm khoảng trắng), `phone = "0912345678"`, `address = "Số 1 Đại Cồ Việt, Hà Nội"`. | Kiểm tra xử lý biên của `.strip()` khi tên người nhận chỉ toàn khoảng trắng. | Phương thức `.strip()` đưa `receiver` về `""`; trả về HTTP `200`, báo lỗi thiếu thông tin nhận hàng; không tạo đơn trong CSDL. | Trả về HTTP `200`, báo lỗi thiếu thông tin nhận hàng; bảng `orders` có `0` bản ghi. (`PASSED`) | Không có lỗi | `P3` | Dòng 265 (`receiver.strip()`), 269–270, 283; Nút 6 (`not receiver` = Đúng) |
| **TC05** | Khách hàng đã đăng nhập (`user_id = 1`), giỏ hàng `{'1': 1}`, gửi `POST /checkout` với `receiver = "Nguyễn Văn A"`, `phone = ""` (để trống), `address = "Số 1 Đại Cồ Việt, Hà Nội"`. | Kiểm tra nhánh bắt lỗi khi có tên người nhận nhưng để trống số điện thoại (`phone`). | Trả về HTTP `200`, hiển thị lại form kèm thông báo `"Vui lòng điền đầy đủ thông tin nhận hàng."`; bảng `orders` có `0` bản ghi. | Trả về HTTP `200`, hiển thị đúng thông báo lỗi; bảng `orders` có `0` bản ghi. (`PASSED`) | Không có lỗi | `P4` | Dòng 264–270, 283; Nút 6 (Sai), Nút 7 (`not phone` = Đúng), cạnh `e9, e10` |
| **TC06** | Khách hàng đã đăng nhập (`user_id = 1`), giỏ hàng `{'1': 1}`, gửi `POST /checkout` với `receiver = "Nguyễn Văn A"`, giá trị biên `phone = "    "` (chỉ gồm khoảng trắng), `address = "Số 1 Đại Cồ Việt, Hà Nội"`. | Kiểm tra xử lý biên của `.strip()` khi số điện thoại chỉ chứa khoảng trắng. | Phương thức `.strip()` đưa `phone` về `""`; trả về HTTP `200`, báo lỗi thiếu thông tin nhận hàng; không tạo đơn trong CSDL. | Trả về HTTP `200`, báo lỗi thiếu thông tin nhận hàng; bảng `orders` có `0` bản ghi. (`PASSED`) | Không có lỗi | `P4` | Dòng 266 (`phone.strip()`), 269–270, 283; Nút 6 (Sai), Nút 7 (`not phone` = Đúng) |
| **TC07** | Khách hàng đã đăng nhập (`user_id = 1`), giỏ hàng `{'1': 1}`, gửi `POST /checkout` với `receiver = "Nguyễn Văn A"`, `phone = "0912345678"`, `address = ""` (để trống địa chỉ). | Kiểm tra nhánh bắt lỗi khi có tên và SĐT nhưng để trống địa chỉ nhận hàng (`address`). | Trả về HTTP `200`, hiển thị lại form kèm thông báo `"Vui lòng điền đầy đủ thông tin nhận hàng."`; bảng `orders` có `0` bản ghi. | Trả về HTTP `200`, hiển thị đúng thông báo lỗi; bảng `orders` có `0` bản ghi. (`PASSED`) | Không có lỗi | `P5` | Dòng 264–270, 283; Nút 6 (Sai), Nút 7 (Sai), Nút 8 (`not address` = Đúng), cạnh `e11, e12` |
| **TC08** | Khách hàng đã đăng nhập (`user_id = 1`), giỏ hàng `{'1': 2}`, gửi `POST /checkout` hợp lệ với `receiver = "Nguyễn Văn A"`, `phone = "0987654321"`, `address = "123 Đường Láng, Hà Nội"`. | Kiểm tra luồng chính đặt hàng thành công, lưu snapshot JSON vào CSDL và xóa giỏ hàng. | Trả về HTTP `302` chuyển hướng tới `/orders`; bảng `orders` có 1 bản ghi (`total = 700000`, `status = 'Chờ xử lý'`); `session['cart']` bị xóa (`None`); flash `"Đặt hàng thành công!"`. | Trả về HTTP `302` tới `/orders`; CSDL lưu đúng bản ghi `total = 700000`; `session['cart']` là `None`. (`PASSED`) | Không có lỗi | `P6` | Dòng 258–260, 264–269, 272–281; Nút 6, 7, 8 đều Sai, Nút 11, cạnh `e13, e16` |
| **TC09** | Khách hàng đã đăng nhập (`user_id = 1`), giỏ hàng `{'1': 1}`, gửi `POST /checkout` với các chuỗi biên 1 ký tự kèm khoảng trắng: `receiver = " B "`, `phone = " 9 "`, `address = " X "`. | Kiểm tra biên độ dài tối thiểu (`1` ký tự sau `.strip()`) của biểu thức điều kiện dòng 269 và xác nhận dữ liệu lưu đã cắt khoảng trắng. | Trả về HTTP `302` tới `/orders`; bản ghi trong bảng `orders` lưu chính xác `receiver = "B"`, `phone = "9"`, `address = "X"`. | Trả về HTTP `302` tới `/orders`; CSDL lưu `receiver = "B"`, `phone = "9"`, `address = "X"`. (`PASSED`) | Cần kiểm tra thêm (mâu thuẫn nghiệp vụ độ dài SĐT với TC12) | `P6` | Dòng 265–269, 272–281; Nút 6, 7, 8 đều Sai |
| **TC10** | Khách hàng đã đăng nhập (`user_id = 1`), giỏ hàng có 2 loại hoa (`cart = {'1': 1, '2': 3}`: 1x350.000 + 3x280.000 = 1.190.000 đ), gửi `POST /checkout` với `receiver = "Trần Thị B"`, `phone = "0901234567"`, `address = "456 Cầu Giấy, Hà Nội"`. | Kiểm tra vòng lặp tổng hợp `detail` JSON và tính tổng tiền `total` khi giỏ hàng có nhiều mặt hàng. | Trả về HTTP `302` tới `/orders`; bảng `orders` lưu `total = 1190000` và chuỗi JSON `detail` chứa đủ 2 phần tử sản phẩm. | Trả về HTTP `302` tới `/orders`; CSDL lưu đúng `total = 1190000` và `len(detail) == 2`. (`PASSED`) | Không có lỗi | `P6` | Dòng 116–121 (`get_cart_items`), dòng 272–281 (`checkout`) |
| **TC11** | Khách hàng đã đăng nhập (`user_id = 1`), giỏ hàng `{'1': 1}`, gửi `POST /checkout` với `receiver = "Lê Văn C"`, `phone = "so_dien_thoai_sai"` (chứa chữ cái), `address = "Hà Nội"`. | Săn lỗi xác thực định dạng số điện thoại khi người dùng nhập chữ cái. | Từ chối tạo đơn hàng, trả về HTTP `200` hiển thị thông báo lỗi định dạng số điện thoại; không lưu vào bảng `orders`. | Hàm vẫn trả về HTTP `302` chuyển hướng `/orders` và lưu đơn hàng có `phone = "so_dien_thoai_sai"` vào CSDL. (`FAILED` – `AssertionError: assert 302 == 200`) | Có lỗi (`BUG-01`) | `P6` | Dòng 269, 272–281 (đi nhầm vào nhánh `else` Nút 11 do thiếu kiểm tra định dạng SĐT) |
| **TC12** | Khách hàng đã đăng nhập (`user_id = 1`), giỏ hàng `{'1': 1}`, gửi `POST /checkout` với `receiver = "Lê Văn C"`, `phone = "123"` (chỉ có 3 chữ số), `address = "Hà Nội"`. | Săn lỗi kiểm tra độ dài số điện thoại khi người dùng nhập chuỗi số quá ngắn. | Từ chối tạo đơn hàng, trả về HTTP `200` báo lỗi độ dài số điện thoại không hợp lệ; không lưu vào bảng `orders`. | Hàm vẫn trả về HTTP `302` chuyển hướng `/orders` và lưu đơn hàng với `phone = "123"` vào CSDL. (`FAILED` – `AssertionError: assert 302 == 200`) | Có lỗi (`BUG-02`) | `P6` | Dòng 269, 272–281 (đi nhầm vào Nút 11 do thiếu kiểm tra độ dài SĐT) |
| **TC13** | Khách hàng đã đăng nhập (`user_id = 1`), giỏ hàng chứa số lượng âm (`cart = {'1': -2}`), gửi `POST /checkout` với `receiver = "Kẻ Gian"`, `phone = "0912345678"`, `address = "Hà Nội"`. | Săn lỗi logic nghiệp vụ nghiêm trọng khi giỏ hàng trong session có số lượng âm. | Từ chối thanh toán, không cho phép tạo đơn hàng có số lượng âm hoặc tổng tiền âm (`order is None`). | Hàm vẫn tạo đơn hàng trong bảng `orders` với số lượng `-2` và **tổng tiền âm `total = -700000` đ**. (`FAILED` – `AssertionError: assert <sqlite3.Row> is None`) | Có lỗi (`BUG-03`) | `P6` | Dòng 116–122 (`get_cart_items`), dòng 260, 272–281 (`checkout`) |
| **TC14** | Khách hàng đã đăng nhập (`user_id = 1`), giỏ hàng chứa số lượng bằng không (`cart = {'1': 0}`), gửi `POST /checkout` với `receiver = "Khách Test"`, `phone = "0912345678"`, `address = "Hà Nội"`. | Săn lỗi logic nghiệp vụ khi giỏ hàng có mặt hàng mang số lượng bằng `0`. | Từ chối thanh toán, không tạo đơn hàng rỗng có `quantity = 0` và `total = 0` (`order is None`). | Hàm vẫn tạo bản ghi đơn hàng trong bảng `orders` với `quantity = 0` và `total = 0`. (`FAILED` – `AssertionError: assert (1, 1, ..., 0, ...) is None`) | Có lỗi (`BUG-04`) | `P6` | Dòng 116–122 (`get_cart_items`), dòng 260, 272–281 (`checkout`) |
| **TC15** | Khách hàng đã đăng nhập (`user_id = 1`), giỏ hàng `{'1': 1}`, gửi `POST /checkout` với `receiver = "<script>alert('XSS')</script>"`, `phone = "0912345678"`, `address = "Hà Nội"`. | Kiểm tra việc lọc/làm sạch thẻ kịch bản HTML (`<script>`) trong dữ liệu nhận hàng trước khi lưu vào CSDL. | Chuỗi đầu vào được loại bỏ hoặc mã hóa thẻ `<script>` trước khi ghi vào cột `receiver` của bảng `orders`. | Bảng `orders` lưu nguyên văn chuỗi `"<script>alert('XSS')</script>"` vào cột `receiver`. (`FAILED` – `AssertionError: assert '<script>' not in "<script>..."`) | Cần kiểm tra thêm (`BUG-05`: lưu nguyên văn vào CSDL, nhưng template có autoescape) | `P6` | Dòng 265, 272–281 (`checkout`) |
| **TC16** | Phiên làm việc chứa mã người dùng không tồn tại trong bảng `users` (`session['user_id'] = 999999`), giỏ hàng `{'1': 1}`, gửi `POST /checkout` với `receiver = "Khách Mồ Côi"`, `phone = "0912345678"`, `address = "Hà Nội"`. | Săn lỗi toàn vẹn tham chiếu khóa ngoại khi `user_id` trong session không tồn tại trong bảng `users`. | Hệ thống kiểm tra sự tồn tại của `user_id` trong bảng `users` và từ chối tạo đơn hàng mồ côi (`order is None`). | Hàm vẫn chèn bản ghi đơn hàng gắn với `user_id = 999999` vào bảng `orders`. (`FAILED` – `AssertionError: assert (1, 999999, ...) is None`) | Có lỗi (`BUG-06`) | `P6` | Dòng 127–130 (`login_required`), dòng 274–278 (`checkout`) |
| **TC17** | Khách hàng chưa đăng nhập (`session` rỗng, không có khóa `'user_id'`), gửi yêu cầu `GET /checkout`. | Kiểm tra nhánh chặn truy cập trái phép của decorator `@login_required` trước khi vào `checkout()`. | Trả về HTTP `302` chuyển hướng về `/login`; flash thông báo `"Vui lòng đăng nhập để tiếp tục."`. | Trả về HTTP `302` chuyển hướng về `/login`; flash đúng thông báo yêu cầu đăng nhập. (`PASSED`) | Không có lỗi | Ngoại lệ trước `P1` (`@login_required`) | Dòng 127–129 (`login_required`: nhánh `if "user_id" not in session:` = Đúng, nhánh `127 -> 128`) |
| **TC18** | Khách hàng đã đăng nhập (`user_id = 1`), giỏ hàng chứa mã sản phẩm không tồn tại trong bảng `products` (`cart = {'9999': 2}`), gửi yêu cầu `GET /checkout`. | Kiểm tra nhánh `if product:` nhận giá trị Sai trong `get_cart_items()` và sự kết hợp với nhánh `P1` trong `checkout()`. | Hàm `get_cart_items()` bỏ qua mã `"9999"` và trả về `items = []`; hàm `checkout()` trả về HTTP `302` chuyển hướng về `/cart` kèm flash `"Giỏ hàng đang trống."`. | Trả về HTTP `302` chuyển hướng về `/cart` kèm flash `"Giỏ hàng đang trống."`. (`PASSED`) | Không có lỗi | `get_cart_items` (`118 -> 116`) + `P1` | Dòng 116–118 (`if product:` = Sai, nhánh `118 -> 116`) và dòng 260–262 (Nút 2 Đúng -> Nút 3) |

## 4.2. Bảng liên kết test case với điều kiện/nhánh và đường cơ bản (SP3)
Bảng 9 trình bày ma trận truy vết giữa toàn bộ các điểm quyết định (5 điểm quyết định nội bộ của `checkout()` và 3 điểm quyết định ở hai hàm phụ trợ `@login_required`, `get_cart_items()`) với 18 test case. Mọi nhánh Đúng (`True`) và Sai (`False`) đều được phủ bởi ít nhất một test case, không có ô nào bị bỏ trống.

**Bảng 9. Ma trận truy vết các điểm quyết định và nhánh Đúng/Sai theo test case (SP3)**

| STT | Điểm quyết định (Biểu thức vị từ) | Vị trí dòng code (`app.py`) | Nút trên CFG | Test case phủ nhánh Đúng (`True`) | Test case phủ nhánh Sai (`False`) |
| :---: | :--- | :---: | :---: | :--- | :--- |
| 1 | `if not items:` | Dòng 260 | Nút 2 | `TC01, TC18` | `TC02, TC03, TC04, TC05, TC06, TC07, TC08, TC09, TC10, TC11, TC12, TC13, TC14, TC15, TC16` |
| 2 | `if request.method == "POST":` | Dòng 264 | Nút 4 | `TC03, TC04, TC05, TC06, TC07, TC08, TC09, TC10, TC11, TC12, TC13, TC14, TC15, TC16` | `TC02` |
| 3 | `not receiver` | Dòng 269 (a) | Nút 6 | `TC03, TC04` | `TC05, TC06, TC07, TC08, TC09, TC10, TC11, TC12, TC13, TC14, TC15, TC16` |
| 4 | `not phone` | Dòng 269 (b) | Nút 7 | `TC05, TC06` | `TC07, TC08, TC09, TC10, TC11, TC12, TC13, TC14, TC15, TC16` |
| 5 | `not address` | Dòng 269 (c) | Nút 8 | `TC07` | `TC08, TC09, TC10, TC11, TC12, TC13, TC14, TC15, TC16` |
| 6 | `if "user_id" not in session:` (trong `login_required`) | Dòng 127 | Phụ trợ trước Nút 1 | `TC17` | `TC01, TC02, TC03, TC04, TC05, TC06, TC07, TC08, TC09, TC10, TC11, TC12, TC13, TC14, TC15, TC16, TC18` |
| 7 | `for pid, qty in cart.items():` (trong `get_cart_items`) | Dòng 116 | Phụ trợ trong Nút 1 | `TC02 – TC16, TC18` (đi vào thân vòng lặp `116 -> 117`) | `TC01 – TC16, TC18` (thoát vòng lặp `116 -> 122`) |
| 8 | `if product:` (trong `get_cart_items`) | Dòng 118 | Phụ trợ trong Nút 1 | `TC02, TC03, TC04, TC05, TC06, TC07, TC08, TC09, TC10, TC11, TC12, TC13, TC14, TC15, TC16` (`118 -> 119`) | `TC18` (`118 -> 116`) |

Bảng 10 tổng hợp sự liên kết giữa 6 đường cơ bản độc lập (`P1–P6`) cùng các nhánh phụ trợ với các test case tương ứng.

**Bảng 10. Bảng ánh xạ giữa đường cơ bản độc lập và test case**

| Đường cơ bản / Nhánh phụ trợ | Dãy nút trên CFG | Test case kiểm thử đường chuẩn & biên (`PASSED`) | Test case săn lỗi đi qua đường dẫn (`FAILED`) | Tổng số TC |
| :---: | :--- | :--- | :--- | :---: |
| **P1** (Giỏ hàng rỗng) | `1 -> 2 -> 3 -> Exit` | `TC01, TC18` | Không có | 2 |
| **P2** (Xem trang thanh toán `GET`) | `1 -> 2 -> 4 -> 10 -> Exit` | `TC02` | Không có | 1 |
| **P3** (`POST` thiếu tên người nhận) | `1 -> 2 -> 4 -> 5 -> 6 -> 9 -> 10 -> Exit` | `TC03, TC04` | Không có | 2 |
| **P4** (`POST` thiếu số điện thoại) | `1 -> 2 -> 4 -> 5 -> 6 -> 7 -> 9 -> 10 -> Exit` | `TC05, TC06` | Không có | 2 |
| **P5** (`POST` thiếu địa chỉ nhận hàng) | `1 -> 2 -> 4 -> 5 -> 6 -> 7 -> 8 -> 9 -> 10 -> Exit` | `TC07` | Không có | 1 |
| **P6** (`POST` đủ 3 trường thông tin) | `1 -> 2 -> 4 -> 5 -> 6 -> 7 -> 8 -> 11 -> Exit` | `TC08, TC09, TC10` | `TC11, TC12, TC13, TC14, TC15, TC16` | 9 |
| **Phụ trợ `@login_required`** | Nhánh `127 -> 128–129` (thoát sớm trước Nút 1) | `TC17` | Không có | 1 |

---

# 5. MÃ NGUỒN UNIT TEST (YÊU CẦU 4, SP1)

## 5.1. Cấu trúc thư mục kiểm thử và quy ước đặt tên
Mã nguồn kiểm thử đơn vị được đặt trong thư mục `tests/` và cấu hình qua tệp `pytest.ini` (`pythonpath = .`, `testpaths = tests`):
- `tests/conftest.py`: Định nghĩa các fixture dùng chung (`test_db`, `client`).
- `tests/test_checkout.py`: Chứa 19 hàm kiểm thử dạng hàm thuần Python (không dùng `unittest`), gồm 18 hàm ứng với `TC01–TC18` theo quy ước đặt tên `test_tcNN_<mô_tả_ngắn>` (khớp 1–1 với Bảng 8 và Bảng 9, không gộp test, không dùng `parametrize`) và 1 hàm kiểm tra ngoại lệ `test_checkout_called_outside_request_context_raises_runtime_error` sử dụng `pytest.raises(RuntimeError, match="Working outside of request context")`.
- `tests/test_smoke.py`: Chứa 2 hàm smoke test kiểm tra môi trường ban đầu.

## 5.2. Mã nguồn `tests/conftest.py`

```python
# -*- coding: utf-8 -*-
"""
Pytest fixtures dùng chung cho toàn bộ test suite.
Tuân thủ nghiêm ngặt quy tắc bài kiểm tra TX1:
- CHỈ dùng pytest và pytest fixtures.
- Tuyệt đối KHÔNG import thư viện unittest dưới mọi hình thức.
- Sử dụng fixture tmp_path để tạo cơ sở dữ liệu SQLite file tạm cô lập cho từng test.
- Sử dụng fixture monkeypatch để tráo biến DB_PATH sang CSDL tạm, bảo vệ 100% CSDL thật shop.db.
- Mỗi test case hoàn toàn độc lập, không phụ thuộc thứ tự chạy.
"""
import os
import sqlite3
import pytest

import app as my_app
from app import app, init_db


@pytest.fixture
def test_db(tmp_path, monkeypatch):
    """
    Fixture tạo CSDL SQLite tạm trong thư mục tmp_path của pytest.
    Khởi tạo đầy đủ cấu trúc bảng (users, products, orders) và nạp dữ liệu mẫu.
    Mỗi hàm test nhận một file CSDL hoàn toàn mới, cô lập và sạch sẽ.
    """
    db_file = os.path.join(tmp_path, "test_shop.db")
    monkeypatch.setattr(my_app, "DB_PATH", db_file)
    init_db()

    # Nạp sẵn tài khoản khách hàng mẫu (user_id = 1) để phục vụ test checkout
    conn = sqlite3.connect(db_file)
    conn.execute(
        "INSERT OR IGNORE INTO users (id, username, password, fullname, role) VALUES (?, ?, ?, ?, ?)",
        (1, "khachhang_test", "pbkdf2:sha256:fakehash123", "Nguyễn Văn Test", "customer")
    )
    conn.commit()
    conn.close()

    return db_file


@pytest.fixture
def client(test_db):
    """
    Fixture cung cấp Flask test client với cấu hình TESTING = True.
    """
    app.config["TESTING"] = True
    app.config["SECRET_KEY"] = "test-secret-key-nhom-18"
    app.config["WTF_CSRF_ENABLED"] = False
    with app.test_client() as test_client:
        yield test_client
```

## 5.3. Mã nguồn `tests/test_checkout.py`

```python
# -*- coding: utf-8 -*-
"""
Test Suite cho hàm checkout() trong app.py.
Tuân thủ nghiêm ngặt các quy tắc kiểm thử TX1:
- CHỈ sử dụng pytest, KHÔNG import thư viện unittest dưới mọi hình thức.
- Mỗi test case trong bảng đặc tả ứng với đúng 1 hàm test dạng hàm thuần: test_tcNN_<mô_tả_ngắn>.
- Không gom nhiều TC vào 1 hàm và không dùng parametrize để khớp 1-1 với bảng truy vết.
- Kiểm tra giá trị bằng assert; kiểm tra exception bằng pytest.raises(..., match=...).
- Dữ liệu/DB tạm được cung cấp độc lập qua pytest fixture (tmp_path, monkeypatch).
- Docstring mỗi test ghi rõ: TC ID, nhánh/đường cơ bản được phủ.
- Bộ test gồm 3 nhóm:
  + TC01 - TC10: Bao phủ toàn bộ các đường cơ bản CFG (P1..P6) và giá trị biên.
  + TC11 - TC16 (bug_hunting): Săn tìm và chứng minh các lỗi logic, xác thực và bảo mật thực tế.
  + TC17 - TC18: Bổ sung ở Bước 8 để phủ 100% nhánh của @login_required và get_cart_items().
"""
import json
import sqlite3
import pytest

from app import checkout


# ==============================================================================
# NHÓM 1: CÁC TEST CASE KIỂM THỬ ĐƯỜNG CƠ BẢN (P1 ĐẾN P6) VÀ GIÁ TRỊ BIÊN
# ==============================================================================

def test_tc01_cart_empty_redirect_to_cart(client):
    """
    TC ID: TC01
    Nhánh/Đường cơ bản: P1 (Nút 1 -> Nút 2 [Đúng] -> Nút 3 -> Exit)
    Mô tả: Khách hàng truy cập checkout khi giỏ hàng rỗng (session['cart'] = {}).
    Kỳ vọng: HTTP 302 chuyển hướng về /cart, phát thông báo lỗi 'Giỏ hàng đang trống.'.
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {}

    response = client.get("/checkout")

    # Kiểm tra chuyển hướng về trang giỏ hàng
    assert response.status_code == 302
    assert response.headers["Location"] == "/cart"

    # Kiểm tra thông báo flash trong session
    with client.session_transaction() as sess:
        flashes = sess.get("_flashes", [])
        assert any("Giỏ hàng đang trống." in msg for cat, msg in flashes)


def test_tc02_get_checkout_page_with_items(client):
    """
    TC ID: TC02
    Nhánh/Đường cơ bản: P2 (Nút 1 -> Nút 2 [Sai] -> Nút 4 [Sai] -> Nút 10 -> Exit)
    Mô tả: Khách hàng truy cập checkout bằng phương thức GET khi giỏ hàng có hoa.
    Kỳ vọng: HTTP 200 render template checkout.html, hiển thị đúng tên hoa, số lượng và tổng tiền; giỏ hàng giữ nguyên.
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {"1": 2}  # 2 x 350.000 = 700.000 đ

    response = client.get("/checkout")

    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert "Hoa hồng đỏ" in html
    assert "700.000" in html

    # Giỏ hàng không bị xóa khi chỉ xem trang GET
    with client.session_transaction() as sess:
        assert sess.get("cart") == {"1": 2}


def test_tc03_post_empty_receiver_shows_error(client, test_db):
    """
    TC ID: TC03
    Nhánh/Đường cơ bản: P3 (Nút 1 -> Nút 2 [Sai] -> Nút 4 [Đúng] -> Nút 5 -> Nút 6 [Đúng] -> Nút 9 -> Nút 10 -> Exit)
    Mô tả: Gửi POST đặt hàng nhưng để trống tên người nhận (receiver = '').
    Kỳ vọng: HTTP 200 render lại form, flash lỗi thiếu thông tin, CSDL không thêm đơn hàng mới.
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {"1": 1}

    response = client.post("/checkout", data={
        "receiver": "",
        "phone": "0912345678",
        "address": "Số 1 Đại Cồ Việt, Hà Nội"
    })

    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert "Vui lòng điền đầy đủ thông tin nhận hàng." in html

    # Kiểm tra CSDL không có đơn hàng nào bị chèn
    conn = sqlite3.connect(test_db)
    orders = conn.execute("SELECT * FROM orders").fetchall()
    conn.close()
    assert len(orders) == 0


def test_tc04_post_receiver_whitespace_only_shows_error(client, test_db):
    """
    TC ID: TC04
    Nhánh/Đường cơ bản: P3 (Nút 1 -> Nút 2 [Sai] -> Nút 4 [Đúng] -> Nút 5 -> Nút 6 [Đúng] -> Nút 9 -> Nút 10 -> Exit)
    Mô tả: Giá trị biên: gửi POST với tên người nhận chỉ gồm khoảng trắng ('   ').
    Kỳ vọng: .strip() biến chuỗi thành rỗng, Nút 6 đánh giá True -> HTTP 200, flash lỗi, không ghi DB.
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {"1": 1}

    response = client.post("/checkout", data={
        "receiver": "   ",
        "phone": "0912345678",
        "address": "Số 1 Đại Cồ Việt, Hà Nội"
    })

    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert "Vui lòng điền đầy đủ thông tin nhận hàng." in html

    conn = sqlite3.connect(test_db)
    orders = conn.execute("SELECT * FROM orders").fetchall()
    conn.close()
    assert len(orders) == 0


def test_tc05_post_empty_phone_shows_error(client, test_db):
    """
    TC ID: TC05
    Nhánh/Đường cơ bản: P4 (Nút 1 -> Nút 2 [Sai] -> Nút 4 [Đúng] -> Nút 5 -> Nút 6 [Sai] -> Nút 7 [Đúng] -> Nút 9 -> Nút 10 -> Exit)
    Mô tả: Gửi POST có tên hợp lệ nhưng để trống số điện thoại (phone = '').
    Kỳ vọng: Nút 6 Sai, Nút 7 Đúng -> HTTP 200 render lại form, flash lỗi thiếu thông tin, không ghi DB.
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {"1": 1}

    response = client.post("/checkout", data={
        "receiver": "Nguyễn Văn A",
        "phone": "",
        "address": "Số 1 Đại Cồ Việt, Hà Nội"
    })

    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert "Vui lòng điền đầy đủ thông tin nhận hàng." in html

    conn = sqlite3.connect(test_db)
    orders = conn.execute("SELECT * FROM orders").fetchall()
    conn.close()
    assert len(orders) == 0


def test_tc06_post_phone_whitespace_only_shows_error(client, test_db):
    """
    TC ID: TC06
    Nhánh/Đường cơ bản: P4 (Nút 1 -> Nút 2 [Sai] -> Nút 4 [Đúng] -> Nút 5 -> Nút 6 [Sai] -> Nút 7 [Đúng] -> Nút 9 -> Nút 10 -> Exit)
    Mô tả: Giá trị biên: gửi POST với số điện thoại chỉ gồm khoảng trắng ('    ').
    Kỳ vọng: phone.strip() thành rỗng, Nút 7 đánh giá True -> HTTP 200, flash lỗi, không ghi DB.
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {"1": 1}

    response = client.post("/checkout", data={
        "receiver": "Nguyễn Văn A",
        "phone": "    ",
        "address": "Số 1 Đại Cồ Việt, Hà Nội"
    })

    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert "Vui lòng điền đầy đủ thông tin nhận hàng." in html

    conn = sqlite3.connect(test_db)
    orders = conn.execute("SELECT * FROM orders").fetchall()
    conn.close()
    assert len(orders) == 0


def test_tc07_post_empty_address_shows_error(client, test_db):
    """
    TC ID: TC07
    Nhánh/Đường cơ bản: P5 (Nút 1 -> Nút 2 [Sai] -> Nút 4 [Đúng] -> Nút 5 -> Nút 6 [Sai] -> Nút 7 [Sai] -> Nút 8 [Đúng] -> Nút 9 -> Nút 10 -> Exit)
    Mô tả: Gửi POST có tên và SĐT hợp lệ nhưng để trống địa chỉ giao hàng (address = '').
    Kỳ vọng: Nút 6 Sai, Nút 7 Sai, Nút 8 Đúng -> HTTP 200 render lại form, flash lỗi, không ghi DB.
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {"1": 1}

    response = client.post("/checkout", data={
        "receiver": "Nguyễn Văn A",
        "phone": "0912345678",
        "address": ""
    })

    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert "Vui lòng điền đầy đủ thông tin nhận hàng." in html

    conn = sqlite3.connect(test_db)
    orders = conn.execute("SELECT * FROM orders").fetchall()
    conn.close()
    assert len(orders) == 0


def test_tc08_post_valid_checkout_success(client, test_db):
    """
    TC ID: TC08
    Nhánh/Đường cơ bản: P6 (Nút 1 -> Nút 2 [Sai] -> Nút 4 [Đúng] -> Nút 5 -> Nút 6 [Sai] -> Nút 7 [Sai] -> Nút 8 [Sai] -> Nút 11 -> Exit)
    Mô tả: Gửi POST đặt hàng thành công đầy đủ thông tin hợp lệ (1 mặt hàng).
    Kỳ vọng: HTTP 302 redirect /orders, CSDL chèn 1 bản ghi vào orders, detail snapshot đúng, session cart bị xóa, flash thành công.
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {"1": 2}  # 2 x 350.000 = 700.000 đ

    response = client.post("/checkout", data={
        "receiver": "Nguyễn Văn A",
        "phone": "0987654321",
        "address": "123 Đường Láng, Hà Nội"
    })

    assert response.status_code == 302
    assert response.headers["Location"] == "/orders"

    # Kiểm tra dữ liệu được lưu chính xác vào CSDL
    conn = sqlite3.connect(test_db)
    conn.row_factory = sqlite3.Row
    order = conn.execute("SELECT * FROM orders WHERE user_id = 1").fetchone()
    conn.close()

    assert order is not None
    assert order["total"] == 700000
    assert order["receiver"] == "Nguyễn Văn A"
    assert order["phone"] == "0987654321"
    assert order["address"] == "123 Đường Láng, Hà Nội"
    assert order["status"] == "Chờ xử lý"

    detail = json.loads(order["detail"])
    assert len(detail) == 1
    assert detail[0]["name"] == "Hoa hồng đỏ"
    assert detail[0]["quantity"] == 2
    assert detail[0]["price"] == 350000

    # Kiểm tra session giỏ hàng đã bị làm sạch và flash success
    with client.session_transaction() as sess:
        assert sess.get("cart") is None
        flashes = sess.get("_flashes", [])
        assert any("Đặt hàng thành công!" in msg for cat, msg in flashes)


def test_tc09_post_single_char_boundary_success(client, test_db):
    """
    TC ID: TC09
    Nhánh/Đường cơ bản: P6 (Nút 1 -> Nút 2 [Sai] -> Nút 4 [Đúng] -> Nút 5 -> Nút 6 [Sai] -> Nút 7 [Sai] -> Nút 8 [Sai] -> Nút 11 -> Exit)
    Mô tả: Giá trị biên: gửi POST với receiver, phone, address đều có đúng 1 ký tự sau strip (' B ', ' 9 ', ' X ').
    Kỳ vọng: Độ dài >= 1 ký tự, cả 3 vị từ đều đánh giá False -> đặt hàng thành công, HTTP 302, CSDL lưu giá trị đã strip.
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {"1": 1}

    response = client.post("/checkout", data={
        "receiver": " B ",
        "phone": " 9 ",
        "address": " X "
    })

    assert response.status_code == 302
    assert response.headers["Location"] == "/orders"

    conn = sqlite3.connect(test_db)
    conn.row_factory = sqlite3.Row
    order = conn.execute("SELECT * FROM orders WHERE user_id = 1").fetchone()
    conn.close()

    assert order is not None
    assert order["receiver"] == "B"
    assert order["phone"] == "9"
    assert order["address"] == "X"


def test_tc10_post_multiple_items_success(client, test_db):
    """
    TC ID: TC10
    Nhánh/Đường cơ bản: P6 (Nút 1 -> Nút 2 [Sai] -> Nút 4 [Đúng] -> Nút 5 -> Nút 6 [Sai] -> Nút 7 [Sai] -> Nút 8 [Sai] -> Nút 11 -> Exit)
    Mô tả: Đặt hàng thành công với giỏ hàng có nhiều mặt hàng (1x Hoa hồng đỏ 350k + 3x Hoa hướng dương 280k = 1.190k).
    Kỳ vọng: HTTP 302, total lưu đúng 1190000, detail chứa đủ snapshot của 2 mặt hàng, session cart bị xóa.
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {"1": 1, "2": 3}

    response = client.post("/checkout", data={
        "receiver": "Trần Thị B",
        "phone": "0901234567",
        "address": "456 Cầu Giấy, Hà Nội"
    })

    assert response.status_code == 302
    assert response.headers["Location"] == "/orders"

    conn = sqlite3.connect(test_db)
    conn.row_factory = sqlite3.Row
    order = conn.execute("SELECT * FROM orders WHERE user_id = 1").fetchone()
    conn.close()

    assert order is not None
    assert order["total"] == 1190000

    detail = json.loads(order["detail"])
    assert len(detail) == 2
    assert detail[0]["name"] == "Hoa hồng đỏ" and detail[0]["quantity"] == 1
    assert detail[1]["name"] == "Hoa hướng dương" and detail[1]["quantity"] == 3


# ==============================================================================
# NHÓM 2: CÁC TEST CASE SĂN LỖI SAI & LỖ HỔNG BẢO MẬT (BUG HUNTING)
# ==============================================================================

@pytest.mark.bug_hunting
def test_tc11_bug_phone_contains_letters(client, test_db):
    """
    TC ID: TC11 (BUG-01)
    Nhánh/Đường cơ bản: P6 (bị đi nhầm vào P6 do thiếu validation số điện thoại)
    Mô tả: SĂN LỖI: Nhập số điện thoại chứa chữ cái ('so_dien_thoai_sai').
    Đặc tả nghiệp vụ: Hệ thống phải phát hiện số điện thoại không hợp lệ, từ chối tạo đơn và hiển thị thông báo lỗi.
    Thực tế code hiện tại: Chỉ kiểm tra `not phone`, vì chuỗi có chữ nên hàm vẫn cho đặt hàng thành công (Bug validation).
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {"1": 1}

    response = client.post("/checkout", data={
        "receiver": "Lê Văn C",
        "phone": "so_dien_thoai_sai",
        "address": "Hà Nội"
    })

    # Theo đặc tả nghiệp vụ: không được tạo đơn thành công khi SĐT chứa chữ
    assert response.status_code == 200, (
        "LỖI PHÁT HIỆN (BUG-01): Hệ thống không kiểm tra định dạng số điện thoại, "
        "vẫn cho phép tạo đơn hàng thành công khi SĐT chứa chữ cái!"
    )

    conn = sqlite3.connect(test_db)
    order = conn.execute("SELECT * FROM orders WHERE phone = 'so_dien_thoai_sai'").fetchone()
    conn.close()
    assert order is None, "LỖI PHÁT HIỆN (BUG-01): Đơn hàng với SĐT chữ đã bị lưu vào CSDL!"


@pytest.mark.bug_hunting
def test_tc12_bug_phone_too_short(client, test_db):
    """
    TC ID: TC12 (BUG-02)
    Nhánh/Đường cơ bản: P6 (bị đi nhầm vào P6 do thiếu kiểm tra độ dài số điện thoại)
    Mô tả: SĂN LỖI: Nhập số điện thoại quá ngắn (chỉ có 3 chữ số '123').
    Đặc tả nghiệp vụ: Số điện thoại liên lạc giao hoa tại Việt Nam phải có 10 chữ số. Hệ thống phải từ chối SĐT quá ngắn.
    Thực tế code hiện tại: Không kiểm tra độ dài tối thiểu, cho phép lưu số điện thoại rác vào CSDL.
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {"1": 1}

    response = client.post("/checkout", data={
        "receiver": "Lê Văn C",
        "phone": "123",
        "address": "Hà Nội"
    })

    assert response.status_code == 200, (
        "LỖI PHÁT HIỆN (BUG-02): Hệ thống không kiểm tra độ dài số điện thoại, "
        "cho phép đặt hàng với số điện thoại chỉ có 3 chữ số!"
    )

    conn = sqlite3.connect(test_db)
    order = conn.execute("SELECT * FROM orders WHERE phone = '123'").fetchone()
    conn.close()
    assert order is None, "LỖI PHÁT HIỆN (BUG-02): Đơn hàng với SĐT 3 số đã bị lưu vào CSDL!"


@pytest.mark.bug_hunting
def test_tc13_bug_negative_cart_quantity(client, test_db):
    """
    TC ID: TC13 (BUG-03 - LỖI NGHIÊM TRỌNG)
    Nhánh/Đường cơ bản: P6 (bị lọt qua P6 do get_cart_items không chặn số lượng âm)
    Mô tả: SĂN LỖI: Giỏ hàng bị cài cắm số lượng âm (cart = {'1': -2}).
    Đặc tả nghiệp vụ: Số lượng hoa phải > 0, tổng tiền đơn hàng phải > 0. Hệ thống bắt buộc phải từ chối.
    Thực tế code hiện tại: 'if not items:' thấy danh sách có 1 phần tử nên vẫn cho qua, lưu đơn hàng với tổng tiền âm (-700.000 đ)!
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {"1": -2}

    client.post("/checkout", data={
        "receiver": "Kẻ Gian",
        "phone": "0912345678",
        "address": "Hà Nội"
    })

    conn = sqlite3.connect(test_db)
    conn.row_factory = sqlite3.Row
    order = conn.execute("SELECT * FROM orders WHERE receiver = 'Kẻ Gian'").fetchone()
    conn.close()

    # Theo đặc tả nghiệp vụ: không được phép tồn tại đơn hàng có tổng tiền âm
    assert order is None, (
        f"LỖI NGHIÊM TRỌNG (BUG-03): Hệ thống cho phép đặt đơn hàng với số lượng âm! "
        f"Tổng tiền đơn hàng trong DB bị âm: {order['total'] if order else 0} đ"
    )


@pytest.mark.bug_hunting
def test_tc14_bug_zero_cart_quantity(client, test_db):
    """
    TC ID: TC14 (BUG-04)
    Nhánh/Đường cơ bản: P6 (bị lọt qua P6)
    Mô tả: SĂN LỖI: Giỏ hàng có số lượng bằng 0 (cart = {'1': 0}).
    Đặc tả nghiệp vụ: Không thể đặt đơn hàng với 0 bó hoa và tổng tiền 0 đồng.
    Thực tế code hiện tại: Vẫn tạo đơn hàng 0 sản phẩm với total = 0 trong CSDL.
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {"1": 0}

    client.post("/checkout", data={
        "receiver": "Khách Test",
        "phone": "0912345678",
        "address": "Hà Nội"
    })

    conn = sqlite3.connect(test_db)
    order = conn.execute("SELECT * FROM orders WHERE total = 0").fetchone()
    conn.close()

    assert order is None, (
        "LỖI PHÁT HIỆN (BUG-04): Hệ thống cho phép tạo đơn hàng với 0 sản phẩm và tổng tiền 0 đồng!"
    )


@pytest.mark.bug_hunting
def test_tc15_bug_stored_xss_in_receiver(client, test_db):
    """
    TC ID: TC15 (BUG-05 - LỖ HỔNG AN NINH)
    Nhánh/Đường cơ bản: P6 (thiếu cơ chế sanitize dữ liệu đầu vào)
    Mô tả: SĂN LỖ HỔNG: Tấn công Stored XSS qua trường tên người nhận (<script>alert('XSS')</script>).
    Đặc tả an toàn: Dữ liệu người nhận phải được lọc bỏ hoặc mã hóa an toàn trước khi lưu vào CSDL.
    Thực tế code hiện tại: Lưu nguyên văn chuỗi script độc hại vào CSDL, gây nguy cơ thực thi mã độc trên trình duyệt Admin.
    """
    xss_payload = "<script>alert('XSS')</script>"
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {"1": 1}

    client.post("/checkout", data={
        "receiver": xss_payload,
        "phone": "0912345678",
        "address": "Hà Nội"
    })

    conn = sqlite3.connect(test_db)
    conn.row_factory = sqlite3.Row
    order = conn.execute("SELECT * FROM orders WHERE phone = '0912345678'").fetchone()
    conn.close()

    assert order is not None
    # Đặc tả an toàn: trong CSDL không được chứa nguyên văn thẻ <script>
    assert "<script>" not in order["receiver"], (
        "LỖ HỔNG BẢO MẬT (BUG-05): Hệ thống lưu nguyên văn mã XSS vào CSDL mà không qua hàm sanitize!"
    )


@pytest.mark.bug_hunting
def test_tc16_bug_orphan_order_invalid_user(client, test_db):
    """
    TC ID: TC16 (BUG-06)
    Nhánh/Đường cơ bản: P6 (thiếu kiểm tra ràng buộc toàn vẹn khóa ngoại user_id)
    Mô tả: SĂN LỖI: Session chứa user_id = 999999 (người dùng không tồn tại trong bảng users).
    Đặc tả toàn vẹn: Đơn hàng bắt buộc phải gắn với một khách hàng có thật. Hệ thống phải từ chối tạo đơn mồ côi.
    Thực tế code hiện tại: @login_required chỉ kiểm tra 'user_id' in session, checkout() lưu thẳng user_id mồ côi vào orders.
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 999999  # ID không có trong bảng users
        sess["cart"] = {"1": 1}

    client.post("/checkout", data={
        "receiver": "Khách Mồ Côi",
        "phone": "0912345678",
        "address": "Hà Nội"
    })

    conn = sqlite3.connect(test_db)
    order = conn.execute("SELECT * FROM orders WHERE user_id = 999999").fetchone()
    conn.close()

    # Đặc tả toàn vẹn CSDL: không được phép tạo đơn hàng cho user_id không tồn tại
    assert order is None, (
        "LỖI TOÀN VẸN CSDL (BUG-06): Hệ thống tạo đơn hàng cho user_id không tồn tại trong bảng users!"
    )


# ==============================================================================
# NHÓM 3: TEST CASE BỔ SUNG HOÀN THIỆN ĐỘ BAO PHỦ PHỤ THUỘC TRỰC TIẾP (BƯỚC 8)
# ==============================================================================

def test_tc17_unauthenticated_access_redirect_to_login(client):
    """
    TC ID: TC17
    Nhánh/Đường cơ bản: Decorator @login_required (dòng 127 -> 128-129: 'user_id' not in session [Đúng])
    Mô tả: Truy cập /checkout khi chưa đăng nhập (session không có khóa 'user_id').
    Kỳ vọng: HTTP 302 chuyển hướng về /login, phát thông báo lỗi 'Vui lòng đăng nhập để tiếp tục.'.
    """
    with client.session_transaction() as sess:
        sess.clear()

    response = client.get("/checkout")

    assert response.status_code == 302
    assert response.headers["Location"] == "/login"

    with client.session_transaction() as sess:
        flashes = sess.get("_flashes", [])
        assert any("Vui lòng đăng nhập để tiếp tục." in msg for cat, msg in flashes)


def test_tc18_cart_with_nonexistent_product_id_redirect_to_cart(client):
    """
    TC ID: TC18
    Nhánh/Đường cơ bản: get_cart_items() (nhánh 118 -> 116: if product [Sai]) kết hợp P1 (Nút 2 [Đúng] -> Nút 3)
    Mô tả: Truy cập /checkout khi session['cart'] chứa ID sản phẩm không tồn tại trong CSDL ({'9999': 2}).
    Kỳ vọng: get_cart_items() bỏ qua sản phẩm không tồn tại và trả về items rỗng; checkout() chuyển hướng HTTP 302 về /cart kèm flash 'Giỏ hàng đang trống.'.
    """
    with client.session_transaction() as sess:
        sess["user_id"] = 1
        sess["cart"] = {"9999": 2}

    response = client.get("/checkout")

    assert response.status_code == 302
    assert response.headers["Location"] == "/cart"

    with client.session_transaction() as sess:
        flashes = sess.get("_flashes", [])
        assert any("Giỏ hàng đang trống." in msg for cat, msg in flashes)


# ==============================================================================
# KIỂM TRA EXCEPTION VỚI PYTEST.RAISES(..., MATCH=...)
# ==============================================================================

def test_checkout_called_outside_request_context_raises_runtime_error():
    """
    Kiểm tra exception bằng pytest.raises(..., match=...):
    Khi gọi hàm checkout() trực tiếp dưới dạng hàm Python thuần mà không có Flask Request Context,
    hệ thống bắt buộc phải phát sinh ngoại lệ RuntimeError với thông điệp rõ ràng.
    """
    with pytest.raises(RuntimeError, match="Working outside of request context"):
        checkout()
```

## 5.4. Hướng dẫn thực thi lại bộ unit test
Từ thư mục gốc của dự án (`d:\KTPM\btl_web_hoa\btl_web_hoa`), sử dụng trình thông dịch Python trong môi trường ảo `venv` để thực thi các câu lệnh sau:
- Chạy toàn bộ bộ unit test (21 hàm kiểm thử):
  ```powershell
  .\venv\Scripts\python.exe -m pytest -v
  ```
- Chỉ chạy nhóm kiểm thử luồng cơ bản, giá trị biên, nhánh phụ trợ và ngoại lệ (bỏ qua 6 test săn lỗi):
  ```powershell
  .\venv\Scripts\python.exe -m pytest -v -m "not bug_hunting"
  ```

---

# 6. KẾT QUẢ THỰC THI TEST (YÊU CẦU 4 VÀ 5, SP2)

## 6.1. Lệnh chạy và kết quả đầu ra nguyên văn của `pytest`
Câu lệnh thực thi chính thức:
```powershell
.\venv\Scripts\python.exe -m pytest -v
```

Toàn bộ kết quả đầu ra nguyên văn được lưu tại tệp `docs/tx1/05_ket_qua_test.txt` (mã hóa UTF-8) như sau:

```text
============================= test session starts =============================
platform win32 -- Python 3.14.6, pytest-9.2.0, pluggy-1.7.0 -- D:\KTPM\btl_web_hoa\btl_web_hoa\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\KTPM\btl_web_hoa\btl_web_hoa
configfile: pytest.ini
testpaths: tests
plugins: cov-7.1.0
collecting ... collected 21 items

tests/test_checkout.py::test_tc01_cart_empty_redirect_to_cart PASSED     [  4%]
tests/test_checkout.py::test_tc02_get_checkout_page_with_items PASSED    [  9%]
tests/test_checkout.py::test_tc03_post_empty_receiver_shows_error PASSED [ 14%]
tests/test_checkout.py::test_tc04_post_receiver_whitespace_only_shows_error PASSED [ 19%]
tests/test_checkout.py::test_tc05_post_empty_phone_shows_error PASSED    [ 23%]
tests/test_checkout.py::test_tc06_post_phone_whitespace_only_shows_error PASSED [ 28%]
tests/test_checkout.py::test_tc07_post_empty_address_shows_error PASSED  [ 33%]
tests/test_checkout.py::test_tc08_post_valid_checkout_success PASSED     [ 38%]
tests/test_checkout.py::test_tc09_post_single_char_boundary_success PASSED [ 42%]
tests/test_checkout.py::test_tc10_post_multiple_items_success PASSED     [ 47%]
tests/test_checkout.py::test_tc11_bug_phone_contains_letters FAILED      [ 52%]
tests/test_checkout.py::test_tc12_bug_phone_too_short FAILED             [ 57%]
tests/test_checkout.py::test_tc13_bug_negative_cart_quantity FAILED      [ 61%]
tests/test_checkout.py::test_tc14_bug_zero_cart_quantity FAILED          [ 66%]
tests/test_checkout.py::test_tc15_bug_stored_xss_in_receiver FAILED      [ 71%]
tests/test_checkout.py::test_tc16_bug_orphan_order_invalid_user FAILED   [ 76%]
tests/test_checkout.py::test_tc17_unauthenticated_access_redirect_to_login PASSED [ 80%]
tests/test_checkout.py::test_tc18_cart_with_nonexistent_product_id_redirect_to_cart PASSED [ 85%]
tests/test_checkout.py::test_checkout_called_outside_request_context_raises_runtime_error PASSED [ 90%]
tests/test_smoke.py::test_smoke_import_checkout PASSED                   [ 95%]
tests/test_smoke.py::test_smoke_app_instance PASSED                      [100%]

================================== FAILURES ===================================
____________________ test_tc11_bug_phone_contains_letters _____________________

client = <FlaskClient <Flask 'app'>>
test_db = 'C:\\Users\\Admin\\AppData\\Local\\Temp\\pytest-of-Admin\\pytest-14\\test_tc11_bug_phone_contains_l0\\test_shop.db'

    @pytest.mark.bug_hunting
    def test_tc11_bug_phone_contains_letters(client, test_db):
        """
        TC ID: TC11 (BUG-01)
        Nhánh/Đường cơ bản: P6 (bị đi nhầm vào P6 do thiếu validation số điện thoại)
        Mô tả: SĂN LỖI: Nhập số điện thoại chứa chữ cái ('so_dien_thoai_sai').
        Đặc tả nghiệp vụ: Hệ thống phải phát hiện số điện thoại không hợp lệ, từ chối tạo đơn và hiển thị thông báo lỗi.
        Thực tế code hiện tại: Chỉ kiểm tra `not phone`, vì chuỗi có chữ nên hàm vẫn cho đặt hàng thành công (Bug validation).
        """
        with client.session_transaction() as sess:
            sess["user_id"] = 1
            sess["cart"] = {"1": 1}
    
        response = client.post("/checkout", data={
            "receiver": "Lê Văn C",
            "phone": "so_dien_thoai_sai",
            "address": "Hà Nội"
        })
    
        # Theo đặc tả nghiệp vụ: không được tạo đơn thành công khi SĐT chứa chữ
>       assert response.status_code == 200, (
            "LỖI PHÁT HIỆN (BUG-01): Hệ thống không kiểm tra định dạng số điện thoại, "
            "vẫn cho phép tạo đơn hàng thành công khi SĐT chứa chữ cái!"
        )
E       AssertionError: LỖI PHÁT HIỆN (BUG-01): Hệ thống không kiểm tra định dạng số điện thoại, vẫn cho phép tạo đơn hàng thành công khi SĐT chứa chữ cái!
E       assert 302 == 200
E        +  where 302 = <WrapperTestResponse streamed [302 FOUND]>.status_code

tests\test_checkout.py:344: AssertionError
________________________ test_tc12_bug_phone_too_short ________________________

client = <FlaskClient <Flask 'app'>>
test_db = 'C:\\Users\\Admin\\AppData\\Local\\Temp\\pytest-of-Admin\\pytest-14\\test_tc12_bug_phone_too_short0\\test_shop.db'

    @pytest.mark.bug_hunting
    def test_tc12_bug_phone_too_short(client, test_db):
        """
        TC ID: TC12 (BUG-02)
        Nhánh/Đường cơ bản: P6 (bị đi nhầm vào P6 do thiếu kiểm tra độ dài số điện thoại)
        Mô tả: SĂN LỖI: Nhập số điện thoại quá ngắn (chỉ có 3 chữ số '123').
        Đặc tả nghiệp vụ: Số điện thoại liên lạc giao hoa tại Việt Nam phải có 10 chữ số. Hệ thống phải từ chối SĐT quá ngắn.
        Thực tế code hiện tại: Không kiểm tra độ dài tối thiểu, cho phép lưu số điện thoại rác vào CSDL.
        """
        with client.session_transaction() as sess:
            sess["user_id"] = 1
            sess["cart"] = {"1": 1}
    
        response = client.post("/checkout", data={
            "receiver": "Lê Văn C",
            "phone": "123",
            "address": "Hà Nội"
        })
    
>       assert response.status_code == 200, (
            "LỖI PHÁT HIỆN (BUG-02): Hệ thống không kiểm tra độ dài số điện thoại, "
            "cho phép đặt hàng với số điện thoại chỉ có 3 chữ số!"
        )
E       AssertionError: LỖI PHÁT HIỆN (BUG-02): Hệ thống không kiểm tra độ dài số điện thoại, cho phép đặt hàng với số điện thoại chỉ có 3 chữ số!
E       assert 302 == 200
E        +  where 302 = <WrapperTestResponse streamed [302 FOUND]>.status_code

tests\test_checkout.py:374: AssertionError
____________________ test_tc13_bug_negative_cart_quantity _____________________

client = <FlaskClient <Flask 'app'>>
test_db = 'C:\\Users\\Admin\\AppData\\Local\\Temp\\pytest-of-Admin\\pytest-14\\test_tc13_bug_negative_cart_qu0\\test_shop.db'

    @pytest.mark.bug_hunting
    def test_tc13_bug_negative_cart_quantity(client, test_db):
        """
        TC ID: TC13 (BUG-03 - LỖI NGHIÊM TRỌNG)
        Nhánh/Đường cơ bản: P6 (bị lọt qua P6 do get_cart_items không chặn số lượng âm)
        Mô tả: SĂN LỖI: Giỏ hàng bị cài cắm số lượng âm (cart = {'1': -2}).
        Đặc tả nghiệp vụ: Số lượng hoa phải > 0, tổng tiền đơn hàng phải > 0. Hệ thống bắt buộc phải từ chối.
        Thực tế code hiện tại: 'if not items:' thấy danh sách có 1 phần tử nên vẫn cho qua, lưu đơn hàng với tổng tiền âm (-700.000 đ)!
        """
        with client.session_transaction() as sess:
            sess["user_id"] = 1
            sess["cart"] = {"1": -2}
    
        client.post("/checkout", data={
            "receiver": "Kẻ Gian",
            "phone": "0912345678",
            "address": "Hà Nội"
        })
    
        conn = sqlite3.connect(test_db)
        conn.row_factory = sqlite3.Row
        order = conn.execute("SELECT * FROM orders WHERE receiver = 'Kẻ Gian'").fetchone()
        conn.close()
    
        # Theo đặc tả nghiệp vụ: không được phép tồn tại đơn hàng có tổng tiền âm
>       assert order is None, (
            f"LỖI NGHIÊM TRỌNG (BUG-03): Hệ thống cho phép đặt đơn hàng với số lượng âm! "
            f"Tổng tiền đơn hàng trong DB bị âm: {order['total'] if order else 0} đ"
        )
E       AssertionError: LỖI NGHIÊM TRỌNG (BUG-03): Hệ thống cho phép đặt đơn hàng với số lượng âm! Tổng tiền đơn hàng trong DB bị âm: -700000 đ
E       assert <sqlite3.Row object at 0x0000021EEF3937C0> is None

tests\test_checkout.py:410: AssertionError
______________________ test_tc14_bug_zero_cart_quantity _______________________

client = <FlaskClient <Flask 'app'>>
test_db = 'C:\\Users\\Admin\\AppData\\Local\\Temp\\pytest-of-Admin\\pytest-14\\test_tc14_bug_zero_cart_quanti0\\test_shop.db'

    @pytest.mark.bug_hunting
    def test_tc14_bug_zero_cart_quantity(client, test_db):
        """
        TC ID: TC14 (BUG-04)
        Nhánh/Đường cơ bản: P6 (bị lọt qua P6)
        Mô tả: SĂN LỖI: Giỏ hàng có số lượng bằng 0 (cart = {'1': 0}).
        Đặc tả nghiệp vụ: Không thể đặt đơn hàng với 0 bó hoa và tổng tiền 0 đồng.
        Thực tế code hiện tại: Vẫn tạo đơn hàng 0 sản phẩm với total = 0 trong CSDL.
        """
        with client.session_transaction() as sess:
            sess["user_id"] = 1
            sess["cart"] = {"1": 0}
    
        client.post("/checkout", data={
            "receiver": "Khách Test",
            "phone": "0912345678",
            "address": "Hà Nội"
        })
    
        conn = sqlite3.connect(test_db)
        order = conn.execute("SELECT * FROM orders WHERE total = 0").fetchone()
        conn.close()
    
>       assert order is None, (
            "LỖI PHÁT HIỆN (BUG-04): Hệ thống cho phép tạo đơn hàng với 0 sản phẩm và tổng tiền 0 đồng!"
        )
E       AssertionError: LỖI PHÁT HIỆN (BUG-04): Hệ thống cho phép tạo đơn hàng với 0 sản phẩm và tổng tiền 0 đồng!
E       assert (1, 1, '[{"name": "Hoa hồng đỏ", "quantity": 0, "price": 350000}]', 0, 'Khách Test', '0912345678', ...) is None

tests\test_checkout.py:439: AssertionError
____________________ test_tc15_bug_stored_xss_in_receiver _____________________

client = <FlaskClient <Flask 'app'>>
test_db = 'C:\\Users\\Admin\\AppData\\Local\\Temp\\pytest-of-Admin\\pytest-14\\test_tc15_bug_stored_xss_in_re0\\test_shop.db'

    @pytest.mark.bug_hunting
    def test_tc15_bug_stored_xss_in_receiver(client, test_db):
        """
        TC ID: TC15 (BUG-05 - LỖ HỔNG AN NINH)
        Nhánh/Đường cơ bản: P6 (thiếu cơ chế sanitize dữ liệu đầu vào)
        Mô tả: SĂN LỖ HỔNG: Tấn công Stored XSS qua trường tên người nhận (<script>alert('XSS')</script>).
        Đặc tả an toàn: Dữ liệu người nhận phải được lọc bỏ hoặc mã hóa an toàn trước khi lưu vào CSDL.
        Thực tế code hiện tại: Lưu nguyên văn chuỗi script độc hại vào CSDL, gây nguy cơ thực thi mã độc trên trình duyệt Admin.
        """
        xss_payload = "<script>alert('XSS')</script>"
        with client.session_transaction() as sess:
            sess["user_id"] = 1
            sess["cart"] = {"1": 1}
    
        client.post("/checkout", data={
            "receiver": xss_payload,
            "phone": "0912345678",
            "address": "Hà Nội"
        })
    
        conn = sqlite3.connect(test_db)
        conn.row_factory = sqlite3.Row
        order = conn.execute("SELECT * FROM orders WHERE phone = '0912345678'").fetchone()
        conn.close()
    
        assert order is not None
        # Đặc tả an toàn: trong CSDL không được chứa nguyên văn thẻ <script>
>       assert "<script>" not in order["receiver"], (
            "LỖ HỔNG BẢO MẬT (BUG-05): Hệ thống lưu nguyên văn mã XSS vào CSDL mà không qua hàm sanitize!"
        )
E       AssertionError: LỖ HỔNG BẢO MẬT (BUG-05): Hệ thống lưu nguyên văn mã XSS vào CSDL mà không qua hàm sanitize!
E       assert '<script>' not in "<script>ale...S')</script>"
E         
E         '<script>' is contained here:
E           <script>alert('XSS')</script>
E         ? ++++++++

tests\test_checkout.py:471: AssertionError
___________________ test_tc16_bug_orphan_order_invalid_user ___________________

client = <FlaskClient <Flask 'app'>>
test_db = 'C:\\Users\\Admin\\AppData\\Local\\Temp\\pytest-of-Admin\\pytest-14\\test_tc16_bug_orphan_order_inv0\\test_shop.db'

    @pytest.mark.bug_hunting
    def test_tc16_bug_orphan_order_invalid_user(client, test_db):
        """
        TC ID: TC16 (BUG-06)
        Nhánh/Đường cơ bản: P6 (thiếu kiểm tra ràng buộc toàn vẹn khóa ngoại user_id)
        Mô tả: SĂN LỖI: Session chứa user_id = 999999 (người dùng không tồn tại trong bảng users).
        Đặc tả toàn vẹn: Đơn hàng bắt buộc phải gắn với một khách hàng có thật. Hệ thống phải từ chối tạo đơn mồ côi.
        Thực tế code hiện tại: @login_required chỉ kiểm tra 'user_id' in session, checkout() lưu thẳng user_id mồ côi vào orders.
        """
        with client.session_transaction() as sess:
            sess["user_id"] = 999999  # ID không có trong bảng users
            sess["cart"] = {"1": 1}
    
        client.post("/checkout", data={
            "receiver": "Khách Mồ Côi",
            "phone": "0912345678",
            "address": "Hà Nội"
        })
    
        conn = sqlite3.connect(test_db)
        order = conn.execute("SELECT * FROM orders WHERE user_id = 999999").fetchone()
        conn.close()
    
        # Đặc tả toàn vẹn CSDL: không được phép tạo đơn hàng cho user_id không tồn tại
>       assert order is None, (
            "LỖI TOÀN VẸN CSDL (BUG-06): Hệ thống tạo đơn hàng cho user_id không tồn tại trong bảng users!"
        )
E       AssertionError: LỖI TOÀN VẸN CSDL (BUG-06): Hệ thống tạo đơn hàng cho user_id không tồn tại trong bảng users!
E       assert (1, 999999, '[{"name": "Hoa hồng đỏ", "quantity": 1, "price": 350000}]', 350000, 'Khách Mồ Côi', '0912345678', ...) is None

tests\test_checkout.py:500: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_checkout.py::test_tc11_bug_phone_contains_letters - Asserti...
FAILED tests/test_checkout.py::test_tc12_bug_phone_too_short - AssertionError...
FAILED tests/test_checkout.py::test_tc13_bug_negative_cart_quantity - Asserti...
FAILED tests/test_checkout.py::test_tc14_bug_zero_cart_quantity - AssertionEr...
FAILED tests/test_checkout.py::test_tc15_bug_stored_xss_in_receiver - Asserti...
FAILED tests/test_checkout.py::test_tc16_bug_orphan_order_invalid_user - Asse...
======================== 6 failed, 15 passed in 5.54s =========================
```

**[CHÈN ẢNH 1: Ảnh chụp cửa sổ Terminal khi chạy lệnh pytest -v hiển thị danh sách 21 bài kiểm thử và dòng tổng kết 6 failed, 15 passed in 5.54s]**

*Hình 2. Kết quả thực thi bộ unit test trên cửa sổ Terminal*

## 6.2. Bảng tổng hợp kết quả thực thi unit test
Bảng 11 tổng hợp số liệu kết quả thực thi chính thức từ tệp `docs/tx1/05_ket_qua_test.txt`.

**Bảng 11. Tổng hợp kết quả thực thi bộ kiểm thử đơn vị (thư mục tests/)**

| Chỉ số thống kê | Giá trị thực tế | Ghi chú chi tiết |
| :--- | :---: | :--- |
| Tổng số hàm kiểm thử thu thập (`collected`) | **21** | Gồm 18 hàm `TC01–TC18`, 1 hàm kiểm tra ngoại lệ `RuntimeError` trong `tests/test_checkout.py` và 2 hàm smoke test trong `tests/test_smoke.py` |
| Số ca kiểm thử đạt (`PASSED`) | **15** | Gồm `TC01–TC10` (10 TC), `TC17–TC18` (2 TC), 1 test ngoại lệ `RuntimeError` và 2 smoke test |
| Số ca kiểm thử thất bại (`FAILED`) | **6** | Gồm `TC11–TC16` (nhóm `@pytest.mark.bug_hunting` phát hiện 6 lỗi phần mềm) |
| Số ca kiểm thử `XFAIL` / `SKIPPED` | **0** | Bộ test dùng `assert` trực tiếp để fail thật khi phát hiện lỗi, không ẩn lỗi bằng `xfail` |
| Tổng thời gian thực thi | **5.54 giây** | Trích xuất nguyên văn từ dòng `6 failed, 15 passed in 5.54s` |

## 6.3. Phân tích các ca kiểm thử thất bại và danh mục lỗi phát hiện được
Trong bộ kiểm thử, 6 test case từ `TC11` đến `TC16` được thiết kế với giá trị kỳ vọng suy dẫn trực tiếp từ quy tắc nghiệp vụ và an toàn dữ liệu. Bộ kiểm thử chủ động sử dụng lệnh `assert` thông thường (thay vì `@pytest.mark.xfail`) để cả 6 test hiển thị trạng thái `FAILED` tường minh trong báo cáo của `pytest`, đóng vai trò là bằng chứng thực nghiệm chứng minh mã nguồn `app.py` hiện tại có khiếm khuyết:

1. **`TC11` (`test_tc11_bug_phone_contains_letters` – `BUG-01`)**:
   - *Nguyên nhân fail*: Khi gửi `phone = "so_dien_thoai_sai"`, câu lệnh `if not receiver or not phone or not address:` (dòng 269) chỉ kiểm tra chuỗi rỗng nên đánh giá `not phone` là `False` và cho phép tạo đơn hàng thành công (trả về mã `302` thay vì `200`).
2. **`TC12` (`test_tc12_bug_phone_too_short` – `BUG-02`)**:
   - *Nguyên nhân fail*: Khi gửi `phone = "123"` (3 chữ số), hàm `checkout()` không kiểm tra độ dài tối thiểu (10 chữ số đối với số điện thoại Việt Nam) nên vẫn tạo đơn hàng và trả về mã `302`.
3. **`TC13` (`test_tc13_bug_negative_cart_quantity` – `BUG-03`)**:
   - *Nguyên nhân fail*: Khi `session["cart"] = {"1": -2}`, hàm `get_cart_items()` (dòng 116–122) nhân trực tiếp `subtotal = 350000 * (-2) = -700000` và trả về danh sách `items` có 1 phần tử. Tại dòng 260 của `checkout()`, điều kiện `if not items:` nhận giá trị `False`, dẫn đến việc hệ thống ghi vào bảng `orders` một đơn hàng có **tổng tiền âm (`total = -700000` đ)**.
4. **`TC14` (`test_tc14_bug_zero_cart_quantity` – `BUG-04`)**:
   - *Nguyên nhân fail*: Tương tự `TC13`, khi `session["cart"] = {"1": 0}`, danh sách `items` vẫn có 1 phần tử nên hệ thống tạo đơn hàng với `quantity = 0` và `total = 0` trong cơ sở dữ liệu.
5. **`TC15` (`test_tc15_bug_stored_xss_in_receiver` – `BUG-05`) – Phân tích mức độ ảnh hưởng qua kiểm tra template**:
   - *Nguyên nhân fail*: Hàm `checkout()` chỉ gọi `.strip()` trên trường `receiver` và lưu nguyên văn chuỗi `"<script>alert('XSS')</script>"` vào cột `receiver` của bảng `orders`, làm câu lệnh `assert "<script>" not in order["receiver"]` thất bại.
   - *Kiểm tra cơ chế hiển thị tại template*: Qua rà soát mã nguồn hai tệp giao diện hiển thị đơn hàng là `templates/orders.html` (dòng 20: `Người nhận: {{ o['receiver'] }}`) và `templates/admin/orders.html` (dòng 22: `<strong>{{ o.receiver }}</strong>`), cả hai tệp đều sử dụng cơ chế `autoescape` mặc định của Jinja2 trong Flask cho tệp `.html` và không dùng bộ lọc `|safe`. Do đó, khi trình duyệt tải trang `/orders` hoặc `/admin/orders`, chuỗi `<script>` được mã hóa thành `&lt;script&gt;` nên **mã JavaScript không bị thực thi trực tiếp trên giao diện hiện tại**. Tuy nhiên, việc **lưu nguyên văn mã kịch bản chưa làm sạch vào cơ sở dữ liệu** vẫn là khiếm khuyết về vệ sinh dữ liệu (Data Sanitization), gây rủi ro nếu dữ liệu trong CSDL sau này được kết xuất qua API hoặc thành phần giao diện dùng `innerHTML`/`|safe`.
6. **`TC16` (`test_tc16_bug_orphan_order_invalid_user` – `BUG-06`)**:
   - *Nguyên nhân fail*: Decorator `@login_required` (dòng 127) chỉ kiểm tra `"user_id" in session` mà không đối chiếu sự tồn tại của người dùng trong bảng `users`, đồng thời kết nối SQLite trong `get_db()` không bật `PRAGMA foreign_keys = ON`. Hệ quả là `checkout()` chèn thành công đơn hàng mồ côi gắn với `user_id = 999999` không tồn tại.

Bảng 12 tổng hợp danh mục 6 lỗi phần mềm được phát hiện cùng mức độ nghiêm trọng và hướng khắc phục.

**Bảng 12. Danh mục các lỗi phần mềm phát hiện qua kiểm thử đơn vị**

| Mã lỗi | Mã TC phát hiện | Mô tả khiếm khuyết phần mềm | Mức độ nghiêm trọng | Đề xuất hướng khắc phục trong mã nguồn |
| :---: | :---: | :--- | :---: | :--- |
| **BUG-01** | `TC11` | Không kiểm tra định dạng số điện thoại, cho phép nhập chữ cái (`"so_dien_thoai_sai"`) vẫn tạo đơn hàng. | Trung bình | Kiểm tra biểu thức chính quy `re.fullmatch(r"0\d{9}", phone)` tại hàm `checkout()` trước khi lưu đơn. |
| **BUG-02** | `TC12` | Không kiểm tra độ dài số điện thoại, chấp nhận chuỗi số quá ngắn (`"123"`). | Trung bình | Kết hợp kiểm tra độ dài chuẩn 10 chữ số bắt đầu bằng số `0` tại tầng xác thực của `checkout()`. |
| **BUG-03** | `TC13` | Không kiểm tra `quantity > 0` trong `get_cart_items()` và `checkout()`, dẫn tới tạo đơn hàng có **tổng tiền âm (`-700.000` đ)**. | Rất cao (Nghiêm trọng) | Trong `get_cart_items()`, bỏ qua các mục có `qty <= 0`; trong `checkout()`, bổ sung kiểm tra `if not items or total <= 0:` hoặc chặn nếu có bất kỳ `it["quantity"] <= 0`. |
| **BUG-04** | `TC14` | Cho phép tạo đơn hàng với số lượng sản phẩm bằng `0` và tổng tiền `0` đồng (`cart = {'1': 0}`). | Cao | Lọc bỏ `qty <= 0` ngay tại `get_cart_items()` và kiểm tra `total > 0` tại `checkout()`. |
| **BUG-05** | `TC15` | Lưu nguyên văn chuỗi chứa thẻ `<script>` vào cột `receiver` trong bảng `orders` (dù template hiện tại đã có `autoescape` nên chưa thực thi mã độc). | Thấp – Trung bình (Cần làm sạch dữ liệu) | Kiểm tra và từ chối hoặc loại bỏ các thẻ HTML/ký tự điều khiển (`<`, `>`) trong `receiver`, `address` trước khi thực thi `INSERT INTO orders`. |
| **BUG-06** | `TC16` | Tạo đơn hàng mồ côi cho `user_id = 999999` không tồn tại trong bảng `users` do thiếu kiểm tra sự tồn tại của tài khoản và chưa bật kiểm tra khóa ngoại SQLite. | Cao | Bật `db.execute("PRAGMA foreign_keys = ON")` trong `get_db()` và kiểm tra bản ghi người dùng tồn tại trong bảng `users` trước khi tạo đơn hàng. |

## 6.4. Minh họa kiểm thử tự động trên trình duyệt (Tài liệu bổ sung)
- **Mục đích và phạm vi**: Phần này là tài liệu minh họa bổ sung nhằm tái hiện trực quan quá trình thực thi 18 test case (`TC01–TC18`) ngay trên giao diện trình duyệt Google Chrome thật thông qua tệp kịch bản `tests_browser/test_checkout_browser.py` (sử dụng `pytest` kết hợp `selenium`). Kết quả chạy trình duyệt chỉ phục vụ mục đích quan sát trực quan ở mức giao diện, **không dùng để đo độ bao phủ mã (coverage), không tính vào số lượng tối thiểu 6 unit test của đề bài và không thay thế các sản phẩm bắt buộc SP1–SP4**.
- **Câu lệnh thực thi và tính toàn vẹn dữ liệu**:
  ```powershell
  .\venv\Scripts\python.exe -m pytest -v tests_browser/test_checkout_browser.py
  ```
  Kết quả đầu ra nguyên văn được lưu tại `docs/tx1/final/ket_qua_browser.txt` với dòng tổng kết: `6 failed, 12 passed in 22.87s` (thu thập 18 test case `TC01–TC18`). Mỗi test case sử dụng fixture `isolated_db` tạo tệp SQLite tạm riêng (`test_shop_browser.db`); kiểm tra mã băm SHA-256 của tệp `shop.db` thật trước và sau khi chạy đều giữ nguyên giá trị `fd6c42731737fecdfe59a43c0b952a469cf2944d062af0edcb096cef5e866922`, xác nhận `shop.db` hoàn toàn không bị thay đổi.
- **Cơ chế hoạt động của hộp trạng thái và ý nghĩa màu sắc**:
  Trong `tests_browser/test_checkout_browser.py`, hàm `show_test_banner(driver, tc_id, title, path_info, status_text, is_bug)` tiêm một phần tử HTML `<div id="tx1-test-banner">` cố định ở góc trên bên phải cửa sổ trình duyệt (`position: fixed; top: 12px; right: 12px; z-index: 999999`). Hộp trạng thái hiển thị 4 thông tin: mã test case (`ĐANG CHẠY: TCxx`), nhãn trạng thái (`ĐANG NHẬP FORM...`, `PASSED` hoặc `PHÁT HIỆN BUG!`), mô tả kịch bản và nhãn đường cơ bản/nhánh. Màu sắc được quy định trực tiếp trong mã nguồn theo tham số `is_bug`:
  - Khi `is_bug = False` (`TC01–TC10`, `TC17–TC18`): Hộp trạng thái có nền màu xanh cổ vịt (`#0f766e`), chữ trắng, nhãn trạng thái nền xanh lá nhạt (`#d1fae5`) với chữ xanh đậm (`#065f46`).
  - Khi `is_bug = True` (nhóm săn lỗi `TC11–TC16`): Hộp trạng thái chuyển sang nền đỏ đậm (`#b91c1c`), nhãn trạng thái nền vàng (`#fef08a`) với chữ đỏ sẫm (`#991b1b`).
  - Ngoài ra, hàm `fill_and_submit_checkout` gỡ bỏ thuộc tính `required` của HTML5 bằng JavaScript để gửi dữ liệu rỗng về Backend, đồng thời tô viền xanh dương (`2px solid #2563eb`, nền `#eff6ff`) cho các ô nhập liệu và viền vàng cam (`4px solid #f59e0b`) cho nút `"Xác nhận đặt hàng"`.

Bảng 13 đối chiếu kết quả thực thi 18 test case trên trình duyệt Chrome cùng vị trí các hình ảnh minh họa.

**Bảng 13. Bảng đối chiếu kết quả thực thi 18 test case trên trình duyệt Chrome (Tài liệu bổ sung)**

| Mã TC | Kịch bản | Đường cơ bản | Kết quả trên trình duyệt | Hình minh họa |
| :---: | :--- | :---: | :---: | :--- |
| **TC01** | Giỏ hàng rỗng khi vào `/checkout` -> Chuyển hướng về `/cart` | `P1` | `PASSED` (Chuyển hướng `/cart`, hiện `"Giỏ hàng đang trống."`) | Hình 3 |
| **TC02** | Xem trang thanh toán `GET` khi giỏ có 2 bó Hoa hồng đỏ | `P2` | `PASSED` (Hiện trang `/checkout`, tổng tiền `700.000 đ`) | Hình 4 |
| **TC03** | `POST` để trống tên người nhận (`receiver = ""`) | `P3` | `PASSED` (Giữ nguyên `/checkout`, hiện thông báo lỗi thiếu thông tin) | Hình 5 |
| **TC04** | Biên: Tên người nhận chỉ chứa khoảng trắng (`"   "`) | `P3` | `PASSED` (Giữ nguyên `/checkout`, hiện thông báo lỗi thiếu thông tin) | Không yêu cầu ảnh riêng (cùng đường `P3` với Hình 5) |
| **TC05** | `POST` có tên nhưng để trống số điện thoại (`phone = ""`) | `P4` | `PASSED` (Giữ nguyên `/checkout`, hiện thông báo lỗi thiếu thông tin) | Hình 6 |
| **TC06** | Biên: Số điện thoại chỉ chứa khoảng trắng (`"    "`) | `P4` | `PASSED` (Giữ nguyên `/checkout`, hiện thông báo lỗi thiếu thông tin) | Không yêu cầu ảnh riêng (cùng đường `P4` với Hình 6) |
| **TC07** | `POST` có tên và SĐT nhưng để trống địa chỉ (`address = ""`) | `P5` | `PASSED` (Giữ nguyên `/checkout`, hiện thông báo lỗi thiếu thông tin) | Hình 7 |
| **TC08** | `POST` đặt hàng hợp lệ thành công -> Chuyển sang `/orders` | `P6` | `PASSED` (Chuyển sang `/orders`, hiện `"Đặt hàng thành công!"`, `700.000 đ`) | Hình 8 |
| **TC09** | Biên: Chuỗi 1 ký tự hợp lệ sau khi `.strip()` (`" B "`, `" 9 "`, `" X "`) | `P6` | `PASSED` (Chuyển sang `/orders`, lưu thông tin đã cắt khoảng trắng) | Không yêu cầu ảnh riêng (cùng đường `P6` với Hình 8) |
| **TC10** | Đặt hàng giỏ nhiều loại hoa (Tổng `1.190.000 đ`) | `P6` | `PASSED` (Chuyển sang `/orders`, hiển thị tổng tiền `1.190.000 đ`) | Không yêu cầu ảnh riêng (cùng đường `P6` với Hình 8) |
| **TC11** | Săn lỗi `BUG-01`: Nhập SĐT bằng chữ `"so_dien_thoai_sai"` | `P6` | `FAILED` (Trình duyệt vẫn chuyển sang `/orders` tạo đơn thành công) | Không yêu cầu ảnh riêng |
| **TC12** | Săn lỗi `BUG-02`: Nhập SĐT chỉ 3 chữ số (`"123"`) | `P6` | `FAILED` (Trình duyệt vẫn chuyển sang `/orders` tạo đơn thành công) | Không yêu cầu ảnh riêng |
| **TC13** | Săn lỗi `BUG-03`: Giỏ hàng số lượng âm (`-2`) -> Tổng tiền `-700.000 đ` | `P6` | `FAILED` (Trang `/orders` hiển thị đơn hàng có `Tổng tiền: -700.000 đ`) | Hình 9 |
| **TC14** | Săn lỗi `BUG-04`: Giỏ hàng số lượng `0` -> Tạo đơn `0 đ` | `P6` | `FAILED` (Trang `/orders` hiển thị đơn hàng có `Tổng tiền: 0 đ`) | Không yêu cầu ảnh riêng |
| **TC15** | Săn lỗi `BUG-05`: Lưu chuỗi `<script>alert('XSS')</script>` vào DB | `P6` | `FAILED` (CSDL lưu nguyên văn chuỗi `<script>`, trang `/orders` hiển thị chuỗi đã autoescape) | Không yêu cầu ảnh riêng |
| **TC16** | Săn lỗi `BUG-06`: Tạo đơn mồ côi cho `user_id = 999999` | `P6` | `FAILED` (Bản ghi đơn hàng gắn với `user_id = 999999` được lưu vào DB) | Không yêu cầu ảnh riêng |
| **TC17** | Truy cập `/checkout` khi chưa đăng nhập -> Chuyển hướng `/login` | `@login_required` (`127 -> 128`) | `PASSED` (Chuyển hướng `/login`, hiện `"Vui lòng đăng nhập để tiếp tục."`) | Hình 10 |
| **TC18** | Giỏ hàng chứa mã sản phẩm `9999` không có trong DB -> Chuyển hướng `/cart` | `get_cart_items` (`118 -> 116`) + `P1` | `PASSED` (Chuyển hướng `/cart`, hiện `"Giỏ hàng đang trống."`) | Không yêu cầu ảnh riêng |

Vị trí chèn bộ 8 hình ảnh minh họa trình duyệt tối thiểu:

**[CHÈN ẢNH 2: Ảnh chụp trình duyệt Chrome khi chạy TC01 (Đường P1) – Hộp trạng thái màu xanh báo TC01 PASSED, giao diện chuyển về /cart với thông báo "Giỏ hàng đang trống."]**

*Hình 3. Minh họa thực thi TC01 (Đường cơ bản P1) trên trình duyệt Chrome*

**[CHÈN ẢNH 3: Ảnh chụp trình duyệt Chrome khi chạy TC02 (Đường P2) – Hộp trạng thái màu xanh báo TC02 PASSED, giao diện GET /checkout hiển thị Hoa hồng đỏ x 2 và Tổng cộng 700.000 đ]**

*Hình 4. Minh họa thực thi TC02 (Đường cơ bản P2) trên trình duyệt Chrome*

**[CHÈN ẢNH 4: Ảnh chụp trình duyệt Chrome khi chạy TC03 (Đường P3) – Hộp trạng thái màu xanh báo TC03 PASSED, ô Tên người nhận để trống và thông báo lỗi "Vui lòng điền đầy đủ thông tin nhận hàng."]**

*Hình 5. Minh họa thực thi TC03 (Đường cơ bản P3) trên trình duyệt Chrome*

**[CHÈN ẢNH 5: Ảnh chụp trình duyệt Chrome khi chạy TC05 (Đường P4) – Hộp trạng thái màu xanh báo TC05 PASSED, ô Số điện thoại để trống và thông báo lỗi "Vui lòng điền đầy đủ thông tin nhận hàng."]**

*Hình 6. Minh họa thực thi TC05 (Đường cơ bản P4) trên trình duyệt Chrome*

**[CHÈN ẢNH 6: Ảnh chụp trình duyệt Chrome khi chạy TC07 (Đường P5) – Hộp trạng thái màu xanh báo TC07 PASSED, ô Địa chỉ giao hàng để trống và thông báo lỗi "Vui lòng điền đầy đủ thông tin nhận hàng."]**

*Hình 7. Minh họa thực thi TC07 (Đường cơ bản P5) trên trình duyệt Chrome*

**[CHÈN ẢNH 7: Ảnh chụp trình duyệt Chrome khi chạy TC08 (Đường P6) – Hộp trạng thái màu xanh báo TC08 PASSED, giao diện chuyển sang /orders với thông báo "Đặt hàng thành công!" và đơn hàng 700.000 đ]**

*Hình 8. Minh họa thực thi TC08 (Đường cơ bản P6) trên trình duyệt Chrome*

**[CHÈN ẢNH 8: Ảnh chụp trình duyệt Chrome khi chạy TC13 (Săn lỗi BUG-03) – Hộp trạng thái màu đỏ báo TC13 (BUG-03) PHÁT HIỆN BUG!, trang /orders hiển thị đơn hàng có Tổng tiền: -700.000 đ]**

*Hình 9. Minh họa phát hiện lỗi tổng tiền âm tại TC13 (BUG-03) trên trình duyệt Chrome*

**[CHÈN ẢNH 9: Ảnh chụp trình duyệt Chrome khi chạy TC17 (Phụ trợ @login_required) – Hộp trạng thái màu xanh báo TC17 PASSED, trình duyệt chuyển hướng về trang /login với thông báo "Vui lòng đăng nhập để tiếp tục."]**

*Hình 10. Minh họa thực thi TC17 (Nhánh chưa đăng nhập của @login_required) trên trình duyệt Chrome*

**Nhận xét đối chiếu**: Kết quả thực thi của cả 18 test case (`TC01–TC18`) trên trình duyệt Chrome (`12 passed, 6 failed`) khớp 100% về trạng thái Đạt/Thất bại với 18 test case tương ứng trong bộ unit test `tests/test_checkout.py`.

---

# 7. BÁO CÁO BAO PHỦ MÃ VÀ NHẬN XÉT (YÊU CẦU 5, SP4)

## 7.1. Lệnh đo và kết quả bao phủ mã từ terminal
Câu lệnh đo độ bao phủ câu lệnh và độ bao phủ nhánh, kết hợp xuất báo cáo HTML và JSON:
```powershell
.\venv\Scripts\python.exe -m pytest -v --cov=app --cov-branch --cov-report=term-missing --cov-report=html:docs/tx1/htmlcov --cov-report=json:docs/tx1/final/coverage.json
```

Trích xuất kết quả từ tệp `docs/tx1/06_coverage.txt`:
```text
============================= test session starts =============================
platform win32 -- Python 3.14.6, pytest-9.2.0, pluggy-1.7.0 -- D:\KTPM\btl_web_hoa\btl_web_hoa\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\KTPM\btl_web_hoa\btl_web_hoa
configfile: pytest.ini
testpaths: tests
plugins: cov-7.1.0
collecting ... collected 21 items

tests/test_checkout.py::test_tc01_cart_empty_redirect_to_cart PASSED     [  4%]
tests/test_checkout.py::test_tc02_get_checkout_page_with_items PASSED    [  9%]
tests/test_checkout.py::test_tc03_post_empty_receiver_shows_error PASSED [ 14%]
tests/test_checkout.py::test_tc04_post_receiver_whitespace_only_shows_error PASSED [ 19%]
tests/test_checkout.py::test_tc05_post_empty_phone_shows_error PASSED    [ 23%]
tests/test_checkout.py::test_tc06_post_phone_whitespace_only_shows_error PASSED [ 28%]
tests/test_checkout.py::test_tc07_post_empty_address_shows_error PASSED  [ 33%]
tests/test_checkout.py::test_tc08_post_valid_checkout_success PASSED     [ 38%]
tests/test_checkout.py::test_tc09_post_single_char_boundary_success PASSED [ 42%]
tests/test_checkout.py::test_tc10_post_multiple_items_success PASSED     [ 47%]
tests/test_checkout.py::test_tc11_bug_phone_contains_letters FAILED      [ 52%]
tests/test_checkout.py::test_tc12_bug_phone_too_short FAILED             [ 57%]
tests/test_checkout.py::test_tc13_bug_negative_cart_quantity FAILED      [ 61%]
tests/test_checkout.py::test_tc14_bug_zero_cart_quantity FAILED          [ 66%]
tests/test_checkout.py::test_tc15_bug_stored_xss_in_receiver FAILED      [ 71%]
tests/test_checkout.py::test_tc16_bug_orphan_order_invalid_user FAILED   [ 76%]
tests/test_checkout.py::test_tc17_unauthenticated_access_redirect_to_login PASSED [ 80%]
tests/test_checkout.py::test_tc18_cart_with_nonexistent_product_id_redirect_to_cart PASSED [ 85%]
tests/test_checkout.py::test_checkout_called_outside_request_context_raises_runtime_error PASSED [ 90%]
tests/test_smoke.py::test_smoke_import_checkout PASSED                   [ 95%]
tests/test_smoke.py::test_smoke_app_instance PASSED                      [100%]


... [Lược bớt chi tiết ngăn xếp lỗi (traceback) trùng với Mục 6.1] ...

=============================== tests coverage ================================
_______________ coverage: platform win32, python 3.14.6-final-0 _______________

Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py     283    150     60      3    44%   88->92, 93->96, 136-145, 153-154, 158-180, 184-200, 204-206, 210-220, 224-225, 229-234, 238-254, 288-294, 299-310, 318-328, 337-338, 343-361, 366-394, 399-403, 408-414, 419-424, 427-428
----------------------------------------------------
TOTAL      283    150     60      3    44%
Coverage HTML written to dir docs/tx1/htmlcov
Coverage JSON written to file docs/tx1/final/coverage.json
=========================== short test summary info ===========================
FAILED tests/test_checkout.py::test_tc11_bug_phone_contains_letters - Asserti...
FAILED tests/test_checkout.py::test_tc12_bug_phone_too_short - AssertionError...
FAILED tests/test_checkout.py::test_tc13_bug_negative_cart_quantity - Asserti...
FAILED tests/test_checkout.py::test_tc14_bug_zero_cart_quantity - AssertionEr...
FAILED tests/test_checkout.py::test_tc15_bug_stored_xss_in_receiver - Asserti...
FAILED tests/test_checkout.py::test_tc16_bug_orphan_order_invalid_user - Asse...
======================== 6 failed, 15 passed in 5.88s =========================
```

**[CHÈN ẢNH 10: Ảnh chụp cửa sổ Terminal khi chạy lệnh pytest --cov=app --cov-branch hiển thị bảng Coverage 44% và danh sách dòng Missing]**

*Hình 11. Kết quả đo độ bao phủ mã trên cửa sổ Terminal*

**[CHÈN ẢNH 11: Ảnh chụp giao diện báo cáo tổng quan docs/tx1/htmlcov/index.html trên trình duyệt]**

*Hình 12. Giao diện tổng quan báo cáo độ bao phủ mã HTML (`docs/tx1/htmlcov/index.html`)*

**[CHÈN ẢNH 12: Ảnh chụp chi tiết mã nguồn hàm checkout() (dòng 256–283) được tô xanh 100% trong báo cáo HTML Coverage]**

*Hình 13. Chi tiết các dòng lệnh và nhánh của hàm checkout() (dòng 256–283) đạt bao phủ 100% trong báo cáo HTML*

## 7.2. Phân tích số liệu độ bao phủ mã ở hai mức (toàn file `app.py` và vùng đối tượng kiểm thử)
Do tùy chọn `--cov=app` đo toàn bộ tệp `app.py` (bao gồm 18 hàm định tuyến khác như đăng ký, đăng nhập, quản trị sản phẩm, quản trị đơn hàng không nằm trong phạm vi kiểm thử đơn vị của hàm `checkout()`), tỷ lệ bao phủ chung của cả tệp `app.py` là `44%` (`44.31%`). Để đánh giá chính xác mức độ bao phủ trên đúng đối tượng kiểm thử, Bảng 14 trình bày số liệu thực đo tách biệt ở hai mức được trích xuất trực tiếp từ tệp `docs/tx1/final/coverage.json`.

**Bảng 14. Số liệu độ bao phủ mã thực đo ở hai mức (trích xuất từ `docs/tx1/final/coverage.json`)**

| Phạm vi / Đơn vị mã nguồn trong `app.py` | Phạm vi dòng | Tổng câu lệnh (`Stmts`) | Câu lệnh đã chạy | Câu lệnh thiếu (`Miss`) | Bao phủ câu lệnh (C0) | Tổng nhánh (`Branch`) | Nhánh đã chạy | Nhánh thiếu / `BrPart` | Bao phủ nhánh (C1) | Bao phủ gộp (`Cover`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Mức 1: Toàn bộ tệp `app.py`** | 1 – 428 | 283 | 133 | 150 | **47.00%** (`46.9965%`) | 60 | 19 | 41 / 3 | **31.67%** (`31.6667%`) | **44.31%** (hiển thị `44%`) |
| **Mức 2a: Riêng thân hàm `checkout()`** | 258 – 283 (kèm decorator 256–257) | 18 | 18 | 0 | **100.0%** | 6 | 6 | 0 / 0 | **100.0%** | **100.0%** |
| **Mức 2b: Hàm phụ trợ `get_cart_items()`** | 111 – 122 | 11 | 11 | 0 | **100.0%** | 4 | 4 | 0 / 0 | **100.0%** | **100.0%** |
| **Mức 2c: Decorator `login_required` (gồm cả `wrapped`)** | 124 – 131 | 6 (`2 + 4`) | 6 | 0 | **100.0%** | 2 | 2 | 0 / 0 | **100.0%** | **100.0%** |
| **Tổng hợp Mức 2 (Toàn bộ vùng đối tượng kiểm thử `checkout` + `get_cart_items` + `login_required`)** | 111 – 131 & 256 – 283 | **35** (thân hàm) | **35** | **0** | **100.0%** | **12** | **12** | **0 / 0** | **100.0%** | **100.0%** |

*Ghi chú kỹ thuật về số nhánh của `checkout()`*: Công cụ `coverage.py` đo nhánh ở mức nhảy dòng lệnh bytecode nên dòng 269 (`if not receiver or not phone or not address:`) được tính là 2 nhánh (`269 -> 270` và `269 -> 272`), cộng với dòng 260 (`260 -> 261`, `260 -> 264`) và dòng 264 (`264 -> 265`, `264 -> 283`) thành **6 nhánh mức dòng lệnh** (đạt `6/6 = 100.0%`). Ở mức phân tích CFG (Mục 3.2), việc tách điều kiện ghép dòng 269 thành 3 nút vị từ đơn tạo ra **10 nhánh vị từ đơn**, và theo Bảng 9 cả `10/10` nhánh đơn này cũng đều được phủ kín 100%.

## 7.3. Đối chiếu số lượng test case với độ phức tạp V(G)
Bảng 15 đối chiếu độ phức tạp Cyclomatic `V(G) = 6` của hàm `checkout()` với số lượng test case thực tế được thiết kế và thực thi.

**Bảng 15. Đối chiếu số lượng test case với độ phức tạp Cyclomatic V(G) = 6**

| Nhóm mục tiêu kiểm thử | Số lượng hàm test | Mã test case / Tên hàm | Đối chiếu với `V(G) = 6` và lý do thiết kế |
| :--- | :---: | :--- | :--- |
| 1. Phủ 6 đường cơ bản độc lập của `checkout()` | **6** | `TC01, TC02, TC03, TC05, TC07, TC08` | Bằng đúng `V(G) = 6`. Đây là số lượng test tối thiểu đủ để thân hàm `checkout()` đạt 100% bao phủ câu lệnh (18/18) và 100% bao phủ nhánh (6/6 nhánh bytecode, 10/10 nhánh CFG). |
| 2. Kiểm thử giá trị biên và vòng lặp dữ liệu | **4** | `TC04, TC06, TC09, TC10` | Mở rộng trên các đường `P3, P4, P6` để kiểm tra biên của `.strip()` (chuỗi khoảng trắng, chuỗi 1 ký tự) và giỏ hàng nhiều sản phẩm mà `V(G)` không phản ánh hết. |
| 3. Phủ nhánh của hàm phụ trợ trực tiếp | **2** | `TC17, TC18` | Phủ nhánh Đúng của `login_required` (`127 -> 128`) và nhánh Sai của `if product:` trong `get_cart_items()` (`118 -> 116`), đưa cả 2 hàm phụ trợ lên 100% coverage. |
| 4. Kiểm thử săn lỗi nghiệp vụ và an toàn thông tin | **6** | `TC11, TC12, TC13, TC14, TC15, TC16` | Đi theo đường `P6` nhưng kiểm tra các miền dữ liệu không hợp lệ bị lập trình viên bỏ sót, phát hiện 6 lỗi thực tế (`BUG-01` đến `BUG-06`). |
| 5. Kiểm tra ngoại lệ môi trường và Smoke test | **3** | `test_checkout_called_outside_request_context_raises_runtime_error`, `test_smoke_import_checkout`, `test_smoke_app_instance` | Kiểm tra ngoại lệ `RuntimeError` khi gọi hàm ngoài ngữ cảnh Flask và xác nhận môi trường kiểm thử. |
| **Tổng cộng** | **21** | **18 TC (`TC01–TC18`) + 1 test ngoại lệ + 2 smoke test** | Vượt mức tối thiểu 6 unit test của đề bài và đảm bảo cả độ bao phủ lẫn khả năng phát hiện lỗi. |

## 7.4. Phân tích các dòng lệnh và nhánh chưa được bao phủ
- **Trên vùng mã đối tượng kiểm thử (`checkout`, `get_cart_items`, `login_required`)**: Không còn bất kỳ dòng lệnh hay nhánh nào chưa được phủ (`Miss = 0`, `BrPart = 0`, đạt `100.0%`).
- **Trên toàn bộ tệp `app.py`**: Còn **150 dòng câu lệnh chưa phủ (`Miss`)** và **3 nhánh thiếu một phía (`BrPart`)**, được giải thích chi tiết tại Bảng 16.

**Bảng 16. Giải thích các dòng lệnh thiếu (Miss) và nhánh thiếu một phía (BrPart) trong toàn tệp app.py**

| Loại mục chưa phủ | Vị trí dòng / nhánh trong `app.py` | Thuộc hàm / Khối lệnh | Lý do không được phủ trong đợt kiểm thử đơn vị này |
| :--- | :--- | :--- | :--- |
| **19 khoảng dòng `Miss`** (148 dòng trong các hàm khác) | `136–145, 153–154, 158–180, 184–200, 204–206, 210–220, 224–225, 229–234, 238–254, 288–294, 299–310, 318–328, 337–338, 343–361, 366–394, 399–403, 408–414, 419–424` | 18 hàm định tuyến khác (`admin_required`, `index`, `register`, `login`, `logout`, `add_to_cart`, `cart`, `remove_from_cart`, `update_cart`, `orders`, `cancel_order`, và 7 hàm `admin_*`) | Nằm ngoài phạm vi kiểm thử đơn vị của hàm `checkout()`. Kiểm thử đơn vị cô lập trực tiếp vào đơn vị đích thay vì gọi lan truyền sang toàn bộ các chức năng khác của hệ thống. |
| **Nhánh `BrPart` thứ 1** | `88 -> 92` | `init_db()` (`if not admin:`) | Mỗi test case khởi tạo một tệp SQLite tạm mới hoàn toàn qua `tmp_path` nên bảng `users` luôn trống khi gọi `init_db()`, làm điều kiện `if not admin:` luôn nhận giá trị Đúng. |
| **Nhánh `BrPart` thứ 2** | `93 -> 96` | `init_db()` (`if count == 0:`) | Tương tự trên, bảng `products` trong CSDL tạm mới tạo luôn có `count == 0` nên điều kiện luôn Đúng. |
| **Nhánh `BrPart` thứ 3 và 2 dòng `Miss` cuối** | Nhánh `426 -> 427` và dòng `427–428` | Khối `if __name__ == "__main__":` (`init_db()`, `app.run(debug=True)`) | Khi thực thi qua `pytest`, tệp `app.py` được nạp bằng cơ chế `import app` nên `__name__ == "app"`. Do đó nhánh Đúng (`426 -> 427`) là **mã không thể tới (unreachable)** trong môi trường kiểm thử tự động. |

## 7.5. Nhận xét về mức độ đạt được, hạn chế của độ bao phủ mã, tính nhất quán nghiệp vụ và kiểm thử đột biến
1. **Nhận xét về hạn chế của độ bao phủ mã (Coverage cao không đảm bảo chất lượng kiểm thử)**:
   Kết quả thực nghiệm cho thấy chỉ với 10 ca kiểm thử đầu tiên (`TC01–TC10`), hàm `checkout()` đã đạt **100.0% độ bao phủ câu lệnh** và **100.0% độ bao phủ nhánh**, đồng thời cả 10 test đều `PASSED`. Tuy nhiên, trên chính đoạn mã đã đạt 100% coverage đó, nhóm kiểm thử `TC11–TC16` vẫn phát hiện ra **6 lỗi phần mềm (`BUG-01` đến `BUG-06`)**. Nguyên nhân là do độ bao phủ mã chỉ đo lường tỷ lệ các câu lệnh/nhánh *đã được viết trong mã nguồn* được thực thi, hoàn toàn không thể phát hiện các **lỗi do thiếu mã kiểm tra (Errors of Omission)** và không đại diện cho mọi phân vùng giá trị đầu vào (chẳng hạn điều kiện `not phone` chỉ cần một chuỗi khác rỗng bất kỳ để phủ nhánh `False`, nhưng không phân biệt được chuỗi số điện thoại hợp lệ với chuỗi chữ cái hay chuỗi quá ngắn).
2. **Lưu ý về tính nhất quán nghiệp vụ giữa các test case (`TC09` và `TC12`)**:
   Qua rà soát đối chiếu chéo trong `tests/test_checkout.py`, có một điểm khác biệt về góc nhìn thiết kế giữa `TC09` và `TC12`:
   - Tại `TC09` (`test_tc09_post_single_char_boundary_success`), dữ liệu nhập sử dụng `phone = " 9 "` (1 ký tự sau `.strip()`) và kỳ vọng đặt hàng thành công (`HTTP 302`) nhằm mục đích kiểm thử hộp trắng tại giá trị biên độ dài `1` ký tự của biểu thức hiện có `if not receiver or not phone or not address:`.
   - Ngược lại, tại `TC12` (`test_tc12_bug_phone_too_short`), dữ liệu nhập sử dụng `phone = "123"` (3 chữ số) nhưng lại kỳ vọng hệ thống từ chối (`HTTP 200`) theo quy tắc nghiệp vụ số điện thoại phải đủ 10 chữ số.
   - *Đề xuất chuẩn hóa*: Khi cập nhật mã nguồn `checkout()` để bổ sung kiểm tra định dạng số điện thoại 10 chữ số (khắc phục `BUG-02`), cần cập nhật lại dữ liệu nhập của `TC09` để chỉ giữ giá trị biên 1 ký tự cho `receiver = " B "` và `address = " X "`, còn trường `phone` sử dụng giá trị biên hợp lệ đủ 10 chữ số có khoảng trắng hai đầu (ví dụ `phone = " 0912345678 "`). Nhờ đó cả `TC09` và `TC12` đều thống nhất hoàn toàn về quy tắc nghiệp vụ.
3. **Đánh giá chất lượng bộ test qua Kiểm thử đột biến (Mutation Testing)**:
   Theo kết quả thực nghiệm ghi nhận trong `docs/tx1/07_nhan_xet.md`, khi sửa tạm thời toán tử logic `or` đầu tiên tại dòng 269 của `app.py` thành `and` (`if not receiver and not phone or not address:`) và chạy lại nhóm 15 test đạt (`pytest -v -m "not bug_hunting"`), có **4 test case (`TC03, TC04, TC05, TC06`) lập tức chuyển sang `FAILED`** (`AssertionError: assert 302 == 200`) và tiêu diệt được đột biến (Mutant Killed). Ngay sau phép thử, tệp `app.py` đã được hoàn nguyên về trạng thái gốc với mã băm SHA-256 khớp tuyệt đối (`2485a644beeda37d53d83968bf6559d1ef9671bc950bf792b8096fc238d79880`, `0` dòng khác biệt). Điều này khẳng định việc phân rã điều kiện ghép ở dòng 269 thành 3 nút riêng biệt trên CFG và thiết kế các đường cơ bản `P3, P4, P5` độc lập giúp bộ test có khả năng phát hiện lỗi sai lệch toán tử logic rất nhạy bén.

---

# 8. KẾT LUẬN VÀ HƯỚNG CẢI THIỆN

## 8.1. Tóm tắt kết quả kiểm thử
1. **Hoàn thành đầy đủ 5 yêu cầu và 4 sản phẩm của đề bài**: Đã phân tích đặc tả đầu vào/đầu ra, xây dựng đồ thị CFG (`N = 12`, `E = 16`, `V(G) = 6`), thiết kế 18 test case (`TC01–TC18`) kèm ma trận truy vết phủ kín 100% nhánh, cài đặt 21 hàm unit test bằng `pytest` (cô lập hoàn toàn CSDL thật bằng `tmp_path` và `monkeypatch`) và xuất đầy đủ báo cáo bao phủ mã.
2. **Đạt độ bao phủ mã tối đa trên vùng đối tượng kiểm thử**: Hàm `checkout()` (dòng 256–283) cùng hai hàm phụ trợ trực tiếp `get_cart_items()` (dòng 111–122) và `login_required` (dòng 124–131) đều đạt **100.0% độ bao phủ câu lệnh (`35/35`)** và **100.0% độ bao phủ nhánh (`12/12` nhánh bytecode, `10/10` nhánh đơn CFG)**.
3. **Phát hiện 6 khiếm khuyết thực tế của phần mềm**: Thông qua 6 test case săn lỗi (`TC11–TC16`), quá trình kiểm thử đã chỉ ra 6 lỗi (`BUG-01` đến `BUG-06`), nổi bật là lỗi tạo đơn hàng có tổng tiền âm (`-700.000 đ`), đơn hàng 0 sản phẩm, chấp nhận số điện thoại sai định dạng, tạo đơn hàng mồ côi (`user_id = 999999`) và lưu chuỗi `<script>` chưa làm sạch vào cơ sở dữ liệu.

## 8.2. Đề xuất cải thiện mã nguồn
Để khắc phục triệt để 6 lỗi đã phát hiện trong các phiên bản tiếp theo của dự án, nhóm đề xuất bổ sung các kiểm tra bảo vệ vào `app.py` như sau:
1. **Trong hàm `get_cart_items()` (dòng 116–121)**: Chỉ đưa vào danh sách `items` các mặt hàng có ` isinstance(qty, int) and qty > 0`.
2. **Trong hàm `get_db()` (dòng 37–41)**: Thực thi `g.db.execute("PRAGMA foreign_keys = ON")` ngay sau khi mở kết nối SQLite.
3. **Trong hàm `checkout()` (dòng 260–275)**:
   - Kiểm tra sự tồn tại của người dùng trong bảng `users` theo `session["user_id"]`.
   - Kiểm tra `if not items or total <= 0:` để chặn triệt để đơn hàng rỗng hoặc âm tiền.
   - Bổ sung kiểm tra biểu thức chính quy `re.fullmatch(r"0\d{9}", phone)` cho số điện thoại và từ chối các chuỗi `receiver`, `address` chứa ký tự thẻ HTML (`<`, `>`).

---

# PHỤ LỤC A: CÂY THƯ MỤC NỘP BÀI VÀ HƯỚNG DẪN CHẠY LẠI UNIT TEST

## A.1. Cây thư mục các tệp tin liên quan đến bài kiểm tra TX1
```text
btl_web_hoa/
├── app.py                                  # Mã nguồn ứng dụng gốc (hàm checkout dòng 256–283)
├── pytest.ini                              # Cấu hình pytest (pythonpath = ., testpaths = tests)
├── requirements.txt                        # Danh sách thư viện phụ thuộc (Flask, pytest, pytest-cov, selenium)
├── shop.db                                 # Cơ sở dữ liệu gốc (được bảo vệ nguyên vẹn 100%)
├── tests/                                  # Thư mục chứa mã nguồn Unit Test chính thức (SP1)
│   ├── conftest.py                         # Fixture test_db (tmp_path + monkeypatch) và client
│   ├── test_checkout.py                    # 18 hàm test TC01–TC18 + 1 hàm test RuntimeError
│   └── test_smoke.py                       # 2 hàm smoke test kiểm tra môi trường
├── tests_browser/                          # Thư mục kiểm thử trình duyệt bổ sung (ngoài SP1–SP4)
│   └── test_checkout_browser.py            # 18 hàm chạy tự động TC01–TC18 trên Google Chrome
└── docs/
    └── tx1/
        ├── 02_doi_tuong.md                 # Phân tích đối tượng kiểm thử và điều kiện đầu vào
        ├── 03_cfg.md                       # Phân tích cấu trúc điều khiển và CFG
        ├── 04_testcases.md                 # Thiết kế 18 test case và ma trận truy vết (SP3)
        ├── 05_ket_qua_test.txt             # Kết quả chạy pytest -v nguyên văn (SP2)
        ├── 06_coverage.txt                 # Kết quả chạy pytest-cov nguyên văn (SP4)
        ├── 06_coverage_tomtat.md           # Tóm tắt số liệu độ bao phủ mã
        ├── 07_nhan_xet.md                  # Báo cáo phân tích độ bao phủ và kiểm thử đột biến
        ├── huongdanquay.md                 # Tài liệu kịch bản hỗ trợ trình bày video
        ├── htmlcov/                        # Báo cáo độ bao phủ mã dạng HTML (SP4)
        │   └── index.html
        └── final/                          # Thư mục chứa sản phẩm báo cáo tổng hợp hoàn chỉnh
            ├── BaoCao_TX1_HoanChinh.docx   # Báo cáo tổng hợp định dạng Word (.docx)
            ├── BaoCao_TX1_HoanChinh.md     # Báo cáo tổng hợp định dạng Markdown (.md)
            ├── coverage.json               # Dữ liệu độ bao phủ mã chi tiết dạng JSON
            ├── ket_qua_browser.txt         # Kết quả thực thi bộ test trình duyệt bổ sung
            └── img/
                └── cfg.png                 # Hình ảnh đồ thị luồng điều khiển (CFG)
```

## A.2. Hướng dẫn chạy lại bộ unit test và đo độ bao phủ mã
1. Mở cửa sổ PowerShell tại thư mục gốc `d:\KTPM\btl_web_hoa\btl_web_hoa`.
2. Chạy toàn bộ unit test và xuất kết quả ra màn hình:
   ```powershell
   .\venv\Scripts\python.exe -m pytest -v
   ```
3. Chạy đo độ bao phủ câu lệnh và nhánh, đồng thời cập nhật báo cáo HTML và JSON:
   ```powershell
   .\venv\Scripts\python.exe -m pytest -v --cov=app --cov-branch --cov-report=term-missing --cov-report=html:docs/tx1/htmlcov --cov-report=json:docs/tx1/final/coverage.json
   ```

---

# PHỤ LỤC B: HƯỚNG DẪN CHẠY LẠI PHẦN MINH HỌA TRÌNH DUYỆT

1. **Yêu cầu môi trường**: Máy tính cài đặt trình duyệt **Google Chrome** và thư viện `selenium >= 4.20.0` trong `venv` (Selenium Manager tích hợp sẵn trong Selenium 4.52.0 sẽ tự động quản lý ChromeDriver tương thích mà không cần tải thủ công).
2. **Câu lệnh chạy minh họa**:
   - Chạy tốc độ mặc định (dừng `0.8` giây tại mỗi bước thao tác):
     ```powershell
     .\venv\Scripts\python.exe -m pytest -v tests_browser/test_checkout_browser.py
     ```
   - Chạy tốc độ chậm (dừng `1.5` giây tại mỗi bước để quan sát hoặc chụp ảnh màn hình):
     ```powershell
     $env:DEMO_DELAY="1.5"; .\venv\Scripts\python.exe -m pytest -v tests_browser/test_checkout_browser.py
     ```
3. **Ghi chú về tài liệu `docs/tx1/huongdanquay.md`**: Tệp `docs/tx1/huongdanquay.md` trong dự án là bản kịch bản hướng dẫn thứ tự mở tab và thao tác chạy lệnh phục vụ việc ghi hình thuyết trình báo cáo kết quả kiểm thử.

---

# PHỤ LỤC C: KHẢO SÁT VÀ LỰA CHỌN ĐỐI TƯỢNG KIỂM THỬ (BƯỚC 1)

# BÀI KIỂM TRA THƯỜNG XUYÊN 1 (TX1): KIỂM THỬ ĐƠN VỊ
Dự án: Website bán hoa tươi "Tiệm Hoa Nhóm 18" (Flask + SQLite)

---

## 1. Đề bài và Yêu cầu
Chọn ít nhất một module hoặc chức năng quan trọng để kiểm thử đơn vị:
1. Xác định đối tượng cần kiểm thử và các điều kiện đầu vào quan trọng.
2. Phân tích cấu trúc điều khiển của ít nhất một phương thức có logic xử lý phù hợp.
3. Thiết kế test case hướng tới bao phủ câu lệnh (C0) và bao phủ nhánh (C1); áp dụng phương pháp kiểm thử đường dẫn cơ bản (Basis Path Testing).
4. Viết và chạy tối thiểu 6 unit test bằng framework pytest của ngôn ngữ Python.
5. Báo cáo kết quả thực thi và nhận xét mức độ bao phủ đạt được.
Sản phẩm nộp: mã nguồn unit test; kết quả thực thi test; bảng liên kết test case với điều kiện/nhánh cần kiểm tra; báo cáo bao phủ mã.

---

## 2. Quy tắc bắt buộc cho mọi bước
1. Không sửa logic nghiệp vụ hiện có. Nếu buộc phải refactor tối thiểu (ví dụ tách hàm khỏi route) thì phải đề xuất trước, chờ đồng ý và giữ nguyên hành vi.
2. Không bịa số liệu: mọi kết quả test và coverage phải lấy từ lệnh thực sự đã chạy, dán nguyên văn output.
3. Giá trị kỳ vọng (expected) của test phải suy ra từ nghiệp vụ/đặc tả, KHÔNG chạy hàm rồi chép output làm expected.
4. Framework: CHỈ dùng pytest (+ pytest-cov). Tuyệt đối không dùng thư viện unittest:
   - Không import unittest, không kế thừa unittest.TestCase, không dùng self.assertEqual/assertTrue/assertRaises...
   - Viết test dạng hàm thuần, kiểm tra bằng assert; kiểm tra exception bằng pytest.raises.
   - Dữ liệu dùng chung dùng pytest fixture; giả lập (mock) dùng fixture monkeypatch của pytest, không dùng unittest.mock.
   - Không test trên DB thật: dùng SQLite in-memory hoặc file tạm (fixture tmp_path).
5. Viết tài liệu và comment bằng tiếng Việt. File sản phẩm lưu trong docs/tx1/, code test lưu trong tests/.
6. Xong mỗi bước: liệt kê file đã tạo/sửa rồi DỪNG, không tự làm sang bước kế.

---

## 3. BƯỚC 1: KHẢO SÁT VÀ LỰA CHỌN ĐỐI TƯỢNG KIỂM THỬ ĐƠN VỊ
Phạm vi khảo sát bám sát 3 chức năng cốt lõi của website:
- Quản lý đơn hàng
- Quản lý sản phẩm của admin
- Quản lý giỏ hàng của khách hàng

### Danh sách 5 hàm ứng viên được khảo sát:

1. Hàm checkout() (app.py, dòng 256 - 283):
   - Chức năng: Quản lý đơn hàng (kết nối trực tiếp với Quản lý giỏ hàng).
   - Mô tả nghiệp vụ: Xử lý quy trình đặt hàng từ giỏ hàng hiện tại, kiểm tra giỏ hàng rỗng, xác thực thông tin người nhận (tên, số điện thoại, địa chỉ), lưu đơn hàng vào CSDL và xóa giỏ hàng.
   - Số điểm quyết định: 5 - 6 điểm (if not items, if POST, not receiver or not phone or not address, loop items).
   - Phụ thuộc ngoài: session, request, flash, redirect, CSDL SQLite.
   - Đánh giá test: Rất cao, luồng rẽ nhánh chuẩn khớp tiêu chí bài tập.

2. Hàm admin_edit_product() (app.py, dòng 363 - 394):
   - Chức năng: Quản lý sản phẩm của admin.
   - Mô tả nghiệp vụ: Kiểm tra sản phẩm theo ID, tiền xử lý làm sạch giá tiền và cập nhật thông tin hoa.
   - Số điểm quyết định: 4 điểm.
   - Phụ thuộc ngoài: @admin_required, CSDL SQLite, request.

3. Hàm update_cart() (app.py, dòng 236 - 254):
   - Chức năng: Quản lý giỏ hàng của khách hàng.
   - Mô tả nghiệp vụ: Cập nhật số lượng mặt hàng trong giỏ, ép kiểu và bắt lỗi số lượng không hợp lệ.
   - Số điểm quyết định: 3 - 4 điểm.
   - Phụ thuộc ngoài: session, request.

4. Hàm admin_add_product() (app.py, dòng 340 - 361):
   - Chức năng: Quản lý sản phẩm của admin.
   - Mô tả nghiệp vụ: Nhận form thêm hoa mới, chuẩn hóa giá tiền và lưu vào CSDL.
   - Số điểm quyết định: 2 điểm.

5. Hàm get_cart_items() (app.py, dòng 111 - 122):
   - Chức năng: Quản lý giỏ hàng của khách hàng.
   - Mô tả nghiệp vụ: Tính toán danh sách chi tiết mặt hàng và tổng tiền từ session và CSDL.
   - Số điểm quyết định: 2 điểm.

### Bảng xếp hạng và Đề xuất lựa chọn:
- Hạng 1 (Đề xuất lựa chọn tốt nhất): Hàm checkout()
  - Lý do: Là mắt xích trọng tâm kết nối giữa Quản lý đơn hàng và Giỏ hàng; có 5 - 6 điểm quyết định (vừa vặn tiêu chí 4 - 6 điểm); đồ thị luồng điều khiển có 6 đường cơ bản độc lập, khớp hoàn hảo để viết các test case đạt 100% độ bao phủ câu lệnh và nhánh rẽ. Đồng thời hàm tồn tại nhiều góc khuất nghiệp vụ giúp thiết kế các ca kiểm thử săn lỗi thực tế.
