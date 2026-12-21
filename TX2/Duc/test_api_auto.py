# -*- coding: utf-8 -*-
import os
import sys
import json
import time
import socket
import threading
import sqlite3
import pytest
import requests
from werkzeug.security import generate_password_hash

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
ROOT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import app as flask_app_module

BASE_URL = "http://127.0.0.1:5000"
DB_PATH = flask_app_module.DB_PATH
DATA_PATH = os.path.join(SCRIPT_DIR, "test_data.json")

# Đọc dữ liệu kiểm thử từ file JSON bên ngoài (Data-Driven Testing)
with open(DATA_PATH, "r", encoding="utf-8") as f:
    TEST_DATA = json.load(f)


def _is_port_open(host: str, port: int) -> bool:
    """Kiểm tra xem Flask server đã được bật trên cổng 5000 hay chưa."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(0.5)
        return sock.connect_ex((host, port)) == 0


@pytest.fixture(scope="session", autouse=True)
def ensure_api_server():
    """
    Fixture tự động kiểm tra và khởi chạy Flask API Server ở luồng chạy ngầm (daemon thread)
    nếu cổng 5000 chưa được bật.
    """
    flask_app_module.init_db()
    if not _is_port_open("127.0.0.1", 5000):
        server_thread = threading.Thread(
            target=lambda: flask_app_module.app.run(
                host="127.0.0.1", port=5000, debug=False, use_reloader=False
            ),
            daemon=True,
        )
        server_thread.start()
        for _ in range(25):
            if _is_port_open("127.0.0.1", 5000):
                break
            time.sleep(0.2)
    yield


@pytest.fixture(scope="module", autouse=True)
def setup_test_accounts():
    """
    Fixture khởi tạo sẵn tài khoản Customer (`auto_user`) và Admin (`auto_admin`)
    trong SQLite (`shop.db`) phục vụ kiểm thử tự động.
    """
    flask_app_module.init_db()
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("DELETE FROM users WHERE username IN ('auto_user', 'auto_admin')")
    cur.execute(
        "INSERT INTO users (username, password, fullname, role) VALUES (?, ?, ?, ?)",
        ("auto_user", generate_password_hash("123456"), "Vũ Minh Đức (Auto Customer)", "customer"),
    )
    cur.execute(
        "INSERT INTO users (username, password, fullname, role) VALUES (?, ?, ?, ?)",
        ("auto_admin", generate_password_hash("admin123"), "Vũ Minh Đức (Auto Admin)", "admin"),
    )
    conn.commit()
    conn.close()
    yield


@pytest.fixture
def customer_session():
    """Fixture tái sử dụng phiên đăng nhập (Session Cookie) của Khách hàng."""
    s = requests.Session()
    res = s.post(
        f"{BASE_URL}/api/login",
        json={"username": "auto_user", "password": "123456"},
    )
    assert res.status_code == 200
    assert res.json()["status"] == "success"
    return s


@pytest.fixture
def admin_session():
    """Fixture tái sử dụng phiên đăng nhập (Session Cookie) của Quản trị viên (Admin)."""
    s = requests.Session()
    res = s.post(
        f"{BASE_URL}/api/login",
        json={"username": "auto_admin", "password": "admin123"},
    )
    assert res.status_code == 200
    assert res.json()["status"] == "success"
    assert res.json()["user"]["role"] == "admin"
    return s




# 1, 2, 3. Kịch bản Data-Driven kiểm thử API danh sách & tìm kiếm sản phẩm (3 test cases)
@pytest.mark.parametrize(
    "item",
    TEST_DATA["valid_products_search"],
    ids=lambda x: f"search_q_{x['keyword'] or 'ALL'}",
)
def test_01_get_products_data_driven(item):
    """Kiểm thử API GET /api/products với 3 bộ từ khóa tìm kiếm từ test_data.json."""
    res = requests.get(f"{BASE_URL}/api/products", params={"q": item["keyword"]})

    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "success"
    assert isinstance(body["data"], list)
    assert body["count"] == len(body["data"])
    assert body["count"] >= item["expected_min_count"]

    if item["keyword"]:
        for prod in body["data"]:
            assert item["keyword"].lower() in prod["name"].lower()


# 4. Kịch bản xem chi tiết sản phẩm hoa tồn tại (Positive Test)
def test_02_get_existing_product_detail():
    """Kiểm thử API GET /api/products/1 trả về đúng thông tin chi tiết sản phẩm."""
    res = requests.get(f"{BASE_URL}/api/products/1")

    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "success"
    product = body["data"]
    assert product["id"] == 1
    assert isinstance(product["name"], str) and len(product["name"]) > 0
    assert isinstance(product["price"], int) and product["price"] > 0


# 5. Kịch bản tra cứu sản phẩm hoa không tồn tại (Negative Test)
def test_03_get_nonexistent_product():
    """Kiểm thử API GET /api/products/888888 khi mã sản phẩm không tồn tại."""
    res = requests.get(f"{BASE_URL}/api/products/888888")

    assert res.status_code == 404
    body = res.json()
    assert body["status"] == "error"
    assert "Không tìm thấy sản phẩm hoa" in body["message"]


# 6. Kịch bản đăng nhập hợp lệ & kiểm tra cấp Session Cookie (Positive Test)
def test_04_login_success_and_session_cookie():
    """Kiểm thử API POST /api/login đăng nhập thành công và trả về thông tin user + Cookie."""
    s = requests.Session()
    res = s.post(
        f"{BASE_URL}/api/login",
        json={"username": "auto_user", "password": "123456"},
    )

    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "success"
    assert body["user"]["username"] == "auto_user"
    assert body["user"]["role"] == "customer"
    assert "session" in s.cookies.get_dict()


# 7, 8, 9, 10. Kịch bản Data-Driven kiểm thử đăng nhập thất bại (4 test cases)
@pytest.mark.parametrize(
    "case",
    TEST_DATA["invalid_logins"],
    ids=lambda c: c["case_name"],
)
def test_05_login_negative_data_driven(case):
    """Kiểm thử API POST /api/login với 4 bộ dữ liệu đăng nhập sai hoặc thiếu trường."""
    res = requests.post(f"{BASE_URL}/api/login", json=case["payload"])

    assert res.status_code == case["expected_status"]
    body = res.json()
    assert body["status"] == "error"
    assert case["expected_msg"] in body["message"]


# 11. Kịch bản chặn tạo đơn hàng khi chưa đăng nhập (Negative - Authentication)
def test_06_create_order_unauthorized_without_login():
    """Kiểm thử API POST /api/orders từ chối yêu cầu khi không có Session Cookie đăng nhập."""
    payload = {
        "receiver": "Vũ Minh Đức",
        "phone": "0987654321",
        "address": "Hà Nội",
        "items": [{"product_id": 1, "quantity": 1}],
    }
    res = requests.post(f"{BASE_URL}/api/orders", json=payload)

    assert res.status_code == 401
    body = res.json()
    assert body["status"] == "error"    
    assert "Chưa đăng nhập" in body["message"]


# 12 -> 17. Kịch bản Data-Driven kiểm thử các trường hợp đặt hàng không hợp lệ (6 test cases)
@pytest.mark.parametrize(
    "case",
    TEST_DATA["invalid_orders"],
    ids=lambda c: c["case_name"],
)
def test_07_create_order_negative_data_driven(customer_session, case):
    """Kiểm thử API POST /api/orders với 6 bộ dữ liệu vi phạm ràng buộc từ test_data.json."""
    res = customer_session.post(f"{BASE_URL}/api/orders", json=case["payload"])

    assert res.status_code == case["expected_status"]
    body = res.json()
    assert body["status"] == "error"
    assert case["expected_msg"] in body["message"]


# 18. Kịch bản kiểm thử phân quyền: Khách hàng thường gọi API thêm hoa của Admin (Negative RBAC)
def test_08_customer_access_admin_api_forbidden(customer_session):
    """Kiểm thử API POST /api/admin/products chặn tài khoản khách hàng thường (403 Forbidden)."""
    res = customer_session.post(
        f"{BASE_URL}/api/admin/products",
        json={"name": "Hoa Hack Phân Quyền", "price": 100000},
    )

    assert res.status_code == 403
    body = res.json()
    assert body["status"] == "error"
    assert "Không có quyền Admin" in body["message"]


# 19. Kịch bản Admin cập nhật trạng thái đơn hàng sang giá trị sai quy định (Negative)
def test_09_admin_update_order_invalid_status(admin_session, customer_session):
    """Kiểm thử API PUT /api/admin/orders/<id> trả về 400 khi Admin truyền trạng thái không hợp lệ."""
    res_order = customer_session.post(
        f"{BASE_URL}/api/orders",
        json={
            "receiver": "Vũ Minh Đức",
            "phone": "0912345678",
            "address": "Bắc Từ Liêm, Hà Nội",
            "items": [{"product_id": 1, "quantity": 1}],
        },
    )
    assert res_order.status_code == 201
    order_id = res_order.json()["order_id"]

    res_update = admin_session.put(
        f"{BASE_URL}/api/admin/orders/{order_id}",
        json={"status": "Trạng thái không tồn tại"},
    )
    assert res_update.status_code == 400
    assert res_update.json()["status"] == "error"
    assert "Trạng thái đơn hàng không hợp lệ" in res_update.json()["message"]

    admin_session.delete(f"{BASE_URL}/api/admin/orders/{order_id}")


# 20. Kịch bản chuỗi nghiệp vụ liên tiếp End-to-End (API Chaining - 5 API liên tiếp)
def test_10_chained_end_to_end_order_workflow(admin_session, customer_session):
    """
    Kịch bản kiểm thử chuỗi 5 API liên tiếp:
    Admin thêm hoa mới -> Khách xem chi tiết hoa -> Khách đặt mua 2 bó hoa -> Admin duyệt đơn 'Đã giao' -> Admin xóa đơn test.
    """
    # Bước 1: Admin thêm sản phẩm hoa mới
    res_add = admin_session.post(
        f"{BASE_URL}/api/admin/products",
        json={
            "name": "Bó Hoa Hồng Tự Động E2E",
            "price": 350000,
            "description": "Sản phẩm phục vụ kiểm thử tự động chuỗi API Chaining",
        },
    )
    assert res_add.status_code == 201
    new_pid = res_add.json()["product_id"]

    # Bước 2: Khách hàng gọi API xem chi tiết sản phẩm vừa tạo
    res_detail = customer_session.get(f"{BASE_URL}/api/products/{new_pid}")
    assert res_detail.status_code == 200
    assert res_detail.json()["data"]["price"] == 350000

    # Bước 3: Khách hàng đặt mua 2 bó hoa đó
    res_order = customer_session.post(
        f"{BASE_URL}/api/orders",
        json={
            "receiver": "Vũ Minh Đức",
            "phone": "0912345678",
            "address": "ĐH Công Nghiệp Hà Nội",
            "items": [{"product_id": new_pid, "quantity": 2}],
        },
    )
    assert res_order.status_code == 201
    order_data = res_order.json()
    assert order_data["total"] == 700000
    order_id = order_data["order_id"]

    # Bước 4: Admin duyệt trạng thái đơn hàng sang "Đã giao"
    res_update = admin_session.put(
        f"{BASE_URL}/api/admin/orders/{order_id}",
        json={"status": "Đã giao"},
    )
    assert res_update.status_code == 200
    assert res_update.json()["new_status"] == "Đã giao"

    # Bước 5: Admin xóa đơn hàng test và xác nhận 404
    res_delete = admin_session.delete(f"{BASE_URL}/api/admin/orders/{order_id}")
    assert res_delete.status_code == 200

    res_check = admin_session.put(
        f"{BASE_URL}/api/admin/orders/{order_id}",
        json={"status": "Đã giao"},
    )
    assert res_check.status_code == 404


# ==============================================================================
# NHÓM 2: 5 KỊCH BẢN SĂN LỖI THỰC TẾ TRÊN RESTFUL API (FAILED - BUG HUNTING)
# ==============================================================================

# 21. Săn lỗi BUG_API_01: Lỗ hổng Stored XSS qua trường receiver của POST /api/orders
@pytest.mark.bug_hunting
def test_11_bug_stored_xss_in_api_create_order(customer_session):
    """
    [BUG_API_01 - LỖ HỔNG BẢO MẬT STORED XSS]
    - Đặc tả an toàn: API POST /api/orders phải từ chối (HTTP 400) hoặc lọc bỏ thẻ HTML/JavaScript
      (<script>...</script>) trong trường 'receiver' và 'address' trước khi lưu vào bảng orders.
    - Thực tế trong app.py (dòng 492, 526): Hệ thống chỉ gọi .strip() mà không kiểm tra/sanitize thẻ <script>,
      vẫn trả về 201 Created và lưu nguyên văn mã độc XSS vào SQLite.
    """
    xss_payload = TEST_DATA["bug_hunting_cases"][0]["xss_receiver_payload"]
    res = customer_session.post(
        f"{BASE_URL}/api/orders",
        json={
            "receiver": xss_payload,
            "phone": "0912345678",
            "address": "Hà Nội",
            "items": [{"product_id": 1, "quantity": 1}],
        },
    )

    assert res.status_code == 400, (
        f"LỖI BẢO MẬT (BUG_API_01): API POST /api/orders không chặn mã độc Stored XSS '{xss_payload}', "
        f"vẫn trả về mã {res.status_code} và lưu thẳng thẻ <script> vào CSDL!"
    )


# 22. Săn lỗi BUG_API_02: Chấp nhận số điện thoại ảo 0000000000 (sai đầu số nhà mạng Việt Nam)
@pytest.mark.bug_hunting
def test_12_bug_invalid_vietnam_phone_prefix_accepted(customer_session):
    """
    [BUG_API_02 - LỖI VALIDATION NGHIỆP VỤ SỐ ĐIỆN THOẠI]
    - Đặc tả nghiệp vụ: Số điện thoại đặt hoa tại Việt Nam phải bắt đầu bằng đầu số hợp lệ (03, 05, 07, 08, 09)
      và không được chấp nhận chuỗi toàn số 0 ('0000000000').
    - Thực tế trong app.py (dòng 500): Chỉ kiểm tra `phone.isdigit() and (9 <= len(phone) <= 11)`
      nên vẫn cho phép đặt hàng thành công (201 Created) với số điện thoại rác '0000000000'.
    """
    invalid_phone = TEST_DATA["bug_hunting_cases"][1]["invalid_prefix_phone"]
    res = customer_session.post(
        f"{BASE_URL}/api/orders",
        json={
            "receiver": "Vũ Minh Đức",
            "phone": invalid_phone,
            "address": "Hà Nội",
            "items": [{"product_id": 1, "quantity": 1}],
        },
    )

    assert res.status_code == 400, (
        f"LỖI NGHIỆP VỤ (BUG_API_02): API POST /api/orders chấp nhận số điện thoại không có thật '{invalid_phone}' "
        f"(trả về {res.status_code} thay vì 400 Bad Request)!"
    )


# 23. Săn lỗi BUG_API_03: Không giới hạn số lượng đặt mua tối đa (cho phép đặt 10.000 bó hoa trong 1 đơn)
@pytest.mark.bug_hunting
def test_13_bug_order_excessive_quantity_without_stock_limit(customer_session):
    """
    [BUG_API_03 - LỖI RÀNG BUỘC TỒN KHO & GIỚI HẠN SỐ LƯỢNG ĐẶT HÀNG]
    - Đặc tả nghiệp vụ: Tiệm hoa bán lẻ chỉ cho phép đặt tối đa 100 bó hoa/mặt hàng trong một đơn trực tuyến
      để tránh đơn hàng ảo làm tràn số lượng tồn kho.
    - Thực tế trong app.py (dòng 511): Chỉ kiểm tra `qty <= 0` mà không kiểm tra cận trên (upper bound),
      cho phép khách đặt 10.000 bó hoa (tổng tiền 3,5 tỷ VNĐ) mà không báo lỗi 400!
    """
    huge_qty = TEST_DATA["bug_hunting_cases"][2]["excessive_quantity"]
    res = customer_session.post(
        f"{BASE_URL}/api/orders",
        json={
            "receiver": "Vũ Minh Đức",
            "phone": "0912345678",
            "address": "Hà Nội",
            "items": [{"product_id": 1, "quantity": huge_qty}],
        },
    )

    assert res.status_code == 400, (
        f"LỖI NGHIỆP VỤ (BUG_API_03): API POST /api/orders không kiểm tra giới hạn tồn kho/số lượng tối đa, "
        f"cho phép đặt {huge_qty} bó hoa trong 1 đơn (trả về {res.status_code}, total={res.json().get('total')} VNĐ)!"
    )


# 24. Săn lỗi BUG_API_04: Admin thêm sản phẩm trùng tên hoàn toàn và giá bán 1 VNĐ phi thực tế
@pytest.mark.bug_hunting
def test_14_bug_admin_add_duplicate_product_with_1_vnd_price(admin_session):
    """
    [BUG_API_04 - LỖI RÀNG BUỘC DỮ LIỆU DANH MỤC SẢN PHẨM]
    - Đặc tả nghiệp vụ: Khi Admin thêm hoa mới qua POST /api/admin/products, tên hoa không được trùng lặp
      với sản phẩm đã có ('Hoa hồng đỏ') và giá bán tối thiểu phải từ 10.000 VNĐ trở lên.
    - Thực tế trong app.py (dòng 553): Chỉ kiểm tra `price <= 0` và không kiểm tra trùng tên trong bảng products,
      nên vẫn cho phép tạo sản phẩm trùng tên 'Hoa hồng đỏ' với giá 1 VNĐ (trả về 201 Created).
    """
    dup_payload = TEST_DATA["bug_hunting_cases"][3]["duplicate_product"]
    res = admin_session.post(f"{BASE_URL}/api/admin/products", json=dup_payload)

    assert res.status_code == 400, (
        f"LỖI DỮ LIỆU (BUG_API_04): API POST /api/admin/products cho phép thêm sản phẩm trùng tên "
        f"'{dup_payload['name']}' với giá bán 1 VNĐ (trả về {res.status_code} thay vì 400 Bad Request)!"
    )


# 25. Săn lỗi BUG_API_05: Lỗi quy trình trạng thái đơn hàng (Cho phép hủy đơn hàng 'Đã giao')
@pytest.mark.bug_hunting
def test_15_bug_order_status_revert_from_delivered_to_cancelled(admin_session, customer_session):
    """
    [BUG_API_05 - LỖI LOGIC MÁY TRẠNG THÁI ĐƠN HÀNG (ORDER STATE MACHINE)]
    - Đặc tả nghiệp vụ: Một đơn hàng khi đã được cập nhật sang trạng thái kết thúc 'Đã giao' (khách đã nhận hoa
      và thanh toán) thì không được phép chuyển ngược về trạng thái 'Đã hủy' hoặc 'Chờ xử lý'.
    - Thực tế trong app.py (dòng 589-593): API PUT /api/admin/orders/<id> chỉ kiểm tra `new_status in valid_statuses`
      mà không kiểm tra trạng thái hiện tại của đơn hàng (`order['status']`), dẫn đến đơn 'Đã giao' vẫn bị sửa thành 'Đã hủy'!
    """
    # Bước 1: Tạo đơn hàng mới
    res_order = customer_session.post(
        f"{BASE_URL}/api/orders",
        json={
            "receiver": "Vũ Minh Đức",
            "phone": "0912345678",
            "address": "Hà Nội",
            "items": [{"product_id": 1, "quantity": 1}],
        },
    )
    assert res_order.status_code == 201
    order_id = res_order.json()["order_id"]

    # Bước 2: Admin duyệt đơn sang trạng thái hoàn tất "Đã giao"
    res_delivered = admin_session.put(
        f"{BASE_URL}/api/admin/orders/{order_id}",
        json={"status": "Đã giao"},
    )
    assert res_delivered.status_code == 200

    # Bước 3: Thử chuyển ngược đơn "Đã giao" về "Đã hủy" -> Theo nghiệp vụ phải bị chặn với mã 400
    res_revert = admin_session.put(
        f"{BASE_URL}/api/admin/orders/{order_id}",
        json={"status": "Đã hủy"},
    )

    assert res_revert.status_code == 400, (
        f"LỖI LOGIC TRẠNG THÁI (BUG_API_05): Đơn hàng #{order_id} đã ở trạng thái 'Đã giao' nhưng API PUT "
        f"vẫn cho phép chuyển ngược về 'Đã hủy' (trả về {res_revert.status_code} thay vì 400 Bad Request)!"
    )
