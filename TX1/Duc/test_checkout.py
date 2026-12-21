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


