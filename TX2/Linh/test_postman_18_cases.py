# -*- coding: utf-8 -*-
"""
Bộ thực thi 18 Test Case API (TC01 - TC18) đối ứng 1-1 với Postman Collection TX2_TiemHoa_Nhom18_API
Nhiệm vụ TX2 - Nội dung 1 & 2 của Trần Ngọc Linh (Nhóm 18).
Kết quả chuẩn khớp báo cáo: 12 Pass (TC01-TC09, TC11-TC13), 06 Fail phát hiện lỗi (TC10, TC14-TC18).
"""
import os
import sys
import time
import socket
import sqlite3
import threading
import pytest
import requests
from werkzeug.security import generate_password_hash

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import app as flask_app_module  # noqa: E402

BASE_URL = "http://127.0.0.1:5000"


def _is_port_open(host: str, port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        return s.connect_ex((host, port)) == 0


@pytest.fixture(scope="module", autouse=True)
def setup_api_env():
    flask_app_module.init_db()
    conn = sqlite3.connect(flask_app_module.DB_PATH)
    conn.execute("DELETE FROM users WHERE username = 'nglinhhh'")
    conn.execute(
        "INSERT INTO users (username, password, fullname, role) VALUES (?, ?, ?, ?)",
        ("nglinhhh", generate_password_hash("230719"), "Trần Ngọc Linh", "customer"),
    )
    conn.commit()
    conn.close()

    if not _is_port_open("127.0.0.1", 5000):
        t = threading.Thread(
            target=lambda: flask_app_module.app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False),
            daemon=True,
        )
        t.start()
        for _ in range(25):
            if _is_port_open("127.0.0.1", 5000):
                break
            time.sleep(0.2)
    yield


@pytest.fixture
def customer_sess():
    s = requests.Session()
    res = s.post(f"{BASE_URL}/api/login", json={"username": "nglinhhh", "password": "230719"})
    assert res.status_code == 200
    return s


@pytest.fixture
def admin_sess():
    s = requests.Session()
    res = s.post(f"{BASE_URL}/api/login", json={"username": "admin", "password": "123456"})
    assert res.status_code == 200
    return s


def test_tc01_get_all_products():
    res = requests.get(f"{BASE_URL}/api/products")
    assert res.status_code == 200 and res.json()["count"] > 0


def test_tc02_search_products_keyword():
    res = requests.get(f"{BASE_URL}/api/products", params={"q": "hồng"})
    assert res.status_code == 200 and res.json()["count"] >= 1


def test_tc03_get_product_detail_id_1():
    res = requests.get(f"{BASE_URL}/api/products/1")
    assert res.status_code == 200 and res.json()["data"]["id"] == 1


def test_tc04_get_nonexistent_product_9999():
    res = requests.get(f"{BASE_URL}/api/products/9999")
    assert res.status_code == 404


def test_tc05_login_admin_success():
    res = requests.post(f"{BASE_URL}/api/login", json={"username": "admin", "password": "123456"})
    assert res.status_code == 200 and res.json()["user"]["role"] == "admin"


def test_tc06_login_wrong_password():
    res = requests.post(f"{BASE_URL}/api/login", json={"username": "admin", "password": "sai_pass"})
    assert res.status_code == 401


def test_tc07_login_empty_username():
    res = requests.post(f"{BASE_URL}/api/login", json={"username": "", "password": "123456"})
    assert res.status_code == 400


def test_tc08_create_valid_order(customer_sess):
    res = customer_sess.post(
        f"{BASE_URL}/api/orders",
        json={"receiver": "Nguyễn Lan", "phone": "0987654321", "address": "Hà Nội", "items": [{"product_id": 1, "quantity": 2}]},
    )
    assert res.status_code == 201 and res.json()["total"] == 700000


def test_tc09_create_order_unauthenticated():
    res = requests.post(
        f"{BASE_URL}/api/orders",
        json={"receiver": "Nguyễn Lan", "phone": "0987654321", "address": "Hà Nội", "items": [{"product_id": 1, "quantity": 1}]},
    )
    assert res.status_code == 401


@pytest.mark.bug_hunting
def test_tc10_phone_with_plus_prefix_error_message(customer_sess):
    res = customer_sess.post(
        f"{BASE_URL}/api/orders",
        json={"receiver": "Nguyễn Lan", "phone": "+84987654321", "address": "Hà Nội", "items": [{"product_id": 1, "quantity": 1}]},
    )
    assert res.status_code == 400
    assert "ký tự" in res.json().get("message", "").lower(), "TC10 Fail: Báo sai nguyên nhân độ dài thay vì ký tự '+'"


def test_tc11_create_order_negative_quantity(customer_sess):
    res = customer_sess.post(
        f"{BASE_URL}/api/orders",
        json={"receiver": "Nguyễn Lan", "phone": "0987654321", "address": "Hà Nội", "items": [{"product_id": 1, "quantity": -9}]},
    )
    assert res.status_code == 400


def test_tc12_admin_add_product_success(admin_sess):
    res = admin_sess.post(f"{BASE_URL}/api/admin/products", json={"name": "Hoa Cát Tường", "price": 250000})
    assert res.status_code == 201 and "product_id" in res.json()


def test_tc13_customer_blocked_from_admin_api(customer_sess):
    res = customer_sess.post(f"{BASE_URL}/api/admin/products", json={"name": "Hoa Test", "price": 200000})
    assert res.status_code == 403


@pytest.mark.bug_hunting
def test_tc14_admin_update_invalid_status_before_order_lookup(admin_sess):
    res = admin_sess.put(f"{BASE_URL}/api/admin/orders/999999", json={"status": "Trạng thái linh tinh"})
    assert res.status_code == 400, "TC14 Fail: Trả 404 trước khi validate danh mục trạng thái hợp lệ"


@pytest.mark.bug_hunting
def test_tc15_create_order_exceeding_stock(customer_sess):
    res = customer_sess.post(
        f"{BASE_URL}/api/orders",
        json={"receiver": "Nguyễn Lan", "phone": "0987654321", "address": "Hà Nội", "items": [{"product_id": 1, "quantity": 99999}]},
    )
    assert res.status_code == 400, "TC15 Fail: Không giới hạn số lượng tồn kho"


@pytest.mark.bug_hunting
def test_tc16_stored_xss_in_receiver(customer_sess):
    res = customer_sess.post(
        f"{BASE_URL}/api/orders",
        json={"receiver": "<script>alert('Hacked')</script>", "phone": "0987654321", "address": "Hà Nội", "items": [{"product_id": 1, "quantity": 1}]},
    )
    assert res.status_code == 400, "TC16 Fail: Không chặn hoặc lọc mã độc Stored XSS"


@pytest.mark.bug_hunting
def test_tc17_invalid_list_type_for_product_id(customer_sess):
    res = customer_sess.post(
        f"{BASE_URL}/api/orders",
        json={"receiver": "Nguyễn Lan", "phone": "0987654321", "address": "Hà Nội", "items": [{"product_id": [1, 2], "quantity": 1}]},
    )
    assert res.status_code == 400, f"TC17 Fail: Gây lỗi {res.status_code} thay vì 400 Bad Request"


@pytest.mark.bug_hunting
def test_tc18_non_integer_order_id_returns_json(admin_sess):
    res = admin_sess.put(f"{BASE_URL}/api/admin/orders/abc", json={"status": "Đang giao"})
    assert "application/json" in res.headers.get("Content-Type", ""), "TC18 Fail: Trả về HTML thay vì JSON"
