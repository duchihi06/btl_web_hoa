# -*- coding: utf-8 -*-
"""
Bộ Kiểm thử Bảo mật cơ bản đối với dịch vụ RESTful API (SEC01 - SEC04)
Nhiệm vụ TX2 - Nội dung 5 của Ngụy Phan Thắng (Nhóm 18).

4 kịch bản bảo mật kiểm tra:
  - SEC01: Kiểm tra bắt buộc xác thực khi đặt hoa POST /api/orders (401 Unauthorized)
  - SEC02: Kiểm tra không rò rỉ password/hash trong phản hồi đăng nhập POST /api/login
  - SEC03: Kiểm tra phân quyền RBAC chặn tài khoản Khách gọi POST /api/admin/products (403 Forbidden)
  - SEC04: Kiểm tra xác thực đầu vào chặn đặt hoa với số lượng âm -1 (400 Bad Request)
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


@pytest.fixture(scope="session", autouse=True)
def ensure_server_and_user():
    flask_app_module.init_db()
    conn = sqlite3.connect(flask_app_module.DB_PATH)
    conn.execute("DELETE FROM users WHERE username = 'sec_customer'")
    conn.execute(
        "INSERT INTO users (username, password, fullname, role) VALUES (?, ?, ?, ?)",
        ("sec_customer", generate_password_hash("123456"), "Khach Kiem Thu Bao Mat", "customer"),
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


def test_sec01_unauthenticated_create_order_rejected():
    """SEC01: Gửi đơn đặt hoa khi chưa đăng nhập -> Phải trả về HTTP 401 Unauthorized."""
    res = requests.post(
        f"{BASE_URL}/api/orders",
        json={
            "receiver": "Khach Chua Login",
            "phone": "0912345678",
            "address": "Ha Noi",
            "items": [{"product_id": 1, "quantity": 1}],
        },
    )
    assert res.status_code == 401
    assert "Chưa đăng nhập" in res.json().get("message", "")


def test_sec02_login_response_does_not_expose_password():
    """SEC02: Phản hồi POST /api/login không được trả về trường password hoặc chuỗi băm mật khẩu."""
    res = requests.post(
        f"{BASE_URL}/api/login",
        json={"username": "sec_customer", "password": "123456"},
    )
    assert res.status_code == 200
    body = res.json()
    user_info = body.get("user", {})
    assert "password" not in user_info
    assert "pbkdf2:" not in res.text and "scrypt:" not in res.text


def test_sec03_customer_forbidden_from_admin_add_product():
    """SEC03: Tài khoản khách hàng gọi API thêm sản phẩm Admin -> Phải bị chặn với HTTP 403 Forbidden."""
    sess = requests.Session()
    login_res = sess.post(f"{BASE_URL}/api/login", json={"username": "sec_customer", "password": "123456"})
    assert login_res.status_code == 200

    res = sess.post(
        f"{BASE_URL}/api/admin/products",
        json={"name": "Hoa Trai Phep", "price": 100000, "description": "Test RBAC"},
    )
    assert res.status_code == 403
    assert "quyền" in res.json().get("message", "").lower()


def test_sec04_negative_order_quantity_rejected():
    """SEC04: Khách hàng đặt hoa với số lượng âm (-1) -> Phải bị chặn với HTTP 400 Bad Request."""
    sess = requests.Session()
    sess.post(f"{BASE_URL}/api/login", json={"username": "sec_customer", "password": "123456"})

    res = sess.post(
        f"{BASE_URL}/api/orders",
        json={
            "receiver": "Khach Test SEC04",
            "phone": "0912345678",
            "address": "Ha Noi",
            "items": [{"product_id": 1, "quantity": -1}],
        },
    )
    assert res.status_code == 400
