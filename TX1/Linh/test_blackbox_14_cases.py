# -*- coding: utf-8 -*-
"""
Bộ Kiểm thử Hộp đen 14 Test Case (TC-01 đến TC-14) - Nhiệm vụ TX1 của Trần Ngọc Linh (Nhóm 18).
Áp dụng kỹ thuật Phân tích giá trị biên (BVA), Phân vùng tương đương (ECP),
Bảng quyết định (Decision Table - DT) và Kiểm thử phân quyền trên 3 chức năng cốt lõi:
  1. Quản lý giỏ hàng (TC-01 -> TC-04)
  2. Đặt hàng - Checkout (TC-05 -> TC-08)
  3. Quản lý sản phẩm Admin (TC-09 -> TC-14)
Mỗi Test Case chạy trên CSDL SQLite tạm cô lập, bảo vệ hoàn toàn shop.db gốc.
"""
import os
import sys
import sqlite3
import pytest
from werkzeug.security import generate_password_hash

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import app as flower_app  # noqa: E402


@pytest.fixture
def bb_ctx(tmp_path, monkeypatch):
    db_file = os.path.join(tmp_path, "blackbox_shop.db")
    monkeypatch.setattr(flower_app, "DB_PATH", db_file)
    flower_app.app.config["TESTING"] = True
    flower_app.init_db()

    conn = sqlite3.connect(db_file)
    conn.execute(
        "INSERT INTO users (username, password, fullname, role) VALUES (?, ?, ?, ?)",
        ("khachhang_test", generate_password_hash("123456"), "Nguyen Van A", "customer"),
    )
    conn.commit()
    conn.close()

    with flower_app.app.test_client() as client:
        yield client, db_file


def _login(client, username, password="123456"):
    return client.post("/login", data={"username": username, "password": password}, follow_redirects=True)


# --- NHÓM 1: QUẢN LÝ GIỎ HÀNG (BVA & ECP) ---
def test_tc01_bva_update_cart_min_valid_quantity_1(bb_ctx):
    """TC-01 [BVA]: Cập nhật số lượng giỏ hàng với giá trị biên hợp lệ nhỏ nhất (SL = 1)."""
    client, _ = bb_ctx
    client.post("/cart/add/1", follow_redirects=True)
    res = client.post("/update_cart/1", data={"quantity": "1"}, follow_redirects=True)
    html = res.get_data(as_text=True)
    assert "Đã cập nhật số lượng hoa!" in html
    assert "350.000" in html


def test_tc02_bva_update_cart_invalid_boundary_0(bb_ctx):
    """TC-02 [BVA]: Cập nhật số lượng giỏ hàng với giá trị biên không hợp lệ (SL = 0)."""
    client, _ = bb_ctx
    client.post("/cart/add/1", follow_redirects=True)
    res = client.post("/update_cart/1", data={"quantity": "0"}, follow_redirects=True)
    html = res.get_data(as_text=True)
    assert "Số lượng phải lớn hơn 0!" in html
    with client.session_transaction() as sess:
        assert sess["cart"] == {"1": 1}


def test_tc03_bva_update_cart_negative_quantity(bb_ctx):
    """TC-03 [BVA]: Cập nhật số lượng giỏ hàng với giá trị âm (SL = -1)."""
    client, _ = bb_ctx
    client.post("/cart/add/1", follow_redirects=True)
    res = client.post("/update_cart/1", data={"quantity": "-1"}, follow_redirects=True)
    html = res.get_data(as_text=True)
    assert "Số lượng phải lớn hơn 0!" in html
    with client.session_transaction() as sess:
        assert sess["cart"] == {"1": 1}


def test_tc04_ecp_update_cart_non_numeric_input(bb_ctx):
    """TC-04 [ECP]: Cập nhật số lượng giỏ hàng với dữ liệu chữ ('abc')."""
    client, _ = bb_ctx
    client.post("/cart/add/1", follow_redirects=True)
    res = client.post("/update_cart/1", data={"quantity": "abc"}, follow_redirects=True)
    html = res.get_data(as_text=True)
    assert "Lỗi dữ liệu số lượng!" in html
    with client.session_transaction() as sess:
        assert sess["cart"] == {"1": 1}


# --- NHÓM 2: ĐẶT HÀNG - CHECKOUT (DECISION TABLE) ---
def test_tc05_dt_checkout_valid_all_conditions_true(bb_ctx):
    """TC-05 [DT]: Đặt hàng thành công khi thỏa mãn toàn bộ điều kiện."""
    client, db_file = bb_ctx
    _login(client, "khachhang_test")
    client.post("/cart/add/1", follow_redirects=True)
    res = client.post(
        "/checkout",
        data={"receiver": "Nguyen Van A", "phone": "0987654321", "address": "Ha Noi"},
        follow_redirects=True,
    )
    html = res.get_data(as_text=True)
    assert "Đặt hàng thành công!" in html
    conn = sqlite3.connect(db_file)
    cnt = conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
    conn.close()
    assert cnt == 1


def test_tc06_dt_checkout_missing_receiver(bb_ctx):
    """TC-06 [DT]: Đặt hàng thất bại do bỏ trống thông tin người nhận."""
    client, db_file = bb_ctx
    _login(client, "khachhang_test")
    client.post("/cart/add/1", follow_redirects=True)
    res = client.post(
        "/checkout",
        data={"receiver": "", "phone": "0987654321", "address": "Ha Noi"},
        follow_redirects=True,
    )
    assert "Vui lòng điền đầy đủ thông tin nhận hàng." in res.get_data(as_text=True)
    conn = sqlite3.connect(db_file)
    cnt = conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
    conn.close()
    assert cnt == 0


def test_tc07_dt_checkout_unauthenticated_redirect_login(bb_ctx):
    """TC-07 [DT]: Đặt hàng khi chưa đăng nhập -> chuyển hướng về /login."""
    client, _ = bb_ctx
    client.post("/cart/add/1", follow_redirects=True)
    res = client.get("/checkout", follow_redirects=False)
    assert res.status_code == 302
    assert "/login" in res.headers["Location"]


def test_tc08_dt_checkout_empty_cart_redirect_cart(bb_ctx):
    """TC-08 [DT]: Đặt hàng khi giỏ trống -> chuyển hướng về /cart báo giỏ trống."""
    client, _ = bb_ctx
    _login(client, "khachhang_test")
    res = client.get("/checkout", follow_redirects=True)
    assert "Giỏ hàng đang trống." in res.get_data(as_text=True)


# --- NHÓM 3: QUẢN LÝ SẢN PHẨM ADMIN (DECISION TABLE, ECP, PHÂN QUYỀN) ---
def test_tc09_dt_admin_add_product_success(bb_ctx):
    """TC-09 [DT]: Admin thêm sản phẩm mới hợp lệ thành công."""
    client, db_file = bb_ctx
    _login(client, "admin")
    res = client.post(
        "/admin/products/add",
        data={"name": "Hoa Lan", "price": "150000", "image_url": "/static/placeholder.svg", "description": "Dep"},
        follow_redirects=True,
    )
    html = res.get_data(as_text=True)
    assert "Thêm sản phẩm mới thành công!" in html
    assert "Hoa Lan" in html


def test_tc10_dt_admin_add_product_empty_name(bb_ctx):
    """TC-10 [DT]: Admin thêm sản phẩm bỏ trống Tên -> từ chối lưu."""
    client, db_file = bb_ctx
    _login(client, "admin")
    res = client.post(
        "/admin/products/add",
        data={"name": "", "price": "150000", "image_url": "/static/placeholder.svg", "description": ""},
        follow_redirects=True,
    )
    assert "Tên hoặc giá sản phẩm không hợp lệ." in res.get_data(as_text=True)
    conn = sqlite3.connect(db_file)
    cnt = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
    conn.close()
    assert cnt == 6


def test_tc11_ecp_admin_add_product_non_numeric_price(bb_ctx):
    """TC-11 [ECP]: Admin thêm sản phẩm nhập chữ ('abc') vào ô Giá -> từ chối lưu."""
    client, db_file = bb_ctx
    _login(client, "admin")
    res = client.post(
        "/admin/products/add",
        data={"name": "Hoa Lan", "price": "abc", "image_url": "/static/placeholder.svg", "description": ""},
        follow_redirects=True,
    )
    assert "Tên hoặc giá sản phẩm không hợp lệ." in res.get_data(as_text=True)
    conn = sqlite3.connect(db_file)
    cnt = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
    conn.close()
    assert cnt == 6


def test_tc12_dt_admin_edit_product_success(bb_ctx):
    """TC-12 [DT]: Admin cập nhật sản phẩm ID=1 thành Hồng Vàng giá 500.000đ."""
    client, _ = bb_ctx
    _login(client, "admin")
    res = client.post(
        "/admin/products/edit/1",
        data={"name": "Hồng Vàng", "price": "500000", "image_url": "/static/placeholder.svg", "description": "Moi"},
        follow_redirects=True,
    )
    html = res.get_data(as_text=True)
    assert "Cập nhật sản phẩm thành công!" in html
    assert "Hồng Vàng" in html


def test_tc13_dt_admin_delete_product_success(bb_ctx):
    """TC-13 [DT]: Admin xóa sản phẩm ID=1 thành công."""
    client, db_file = bb_ctx
    _login(client, "admin")
    res = client.post("/admin/products/delete/1", follow_redirects=True)
    assert "Xóa sản phẩm thành công!" in res.get_data(as_text=True)
    conn = sqlite3.connect(db_file)
    row = conn.execute("SELECT id FROM products WHERE id = 1").fetchone()
    conn.close()
    assert row is None


def test_tc14_rbac_customer_blocked_from_admin_products(bb_ctx):
    """TC-14 [Phân quyền]: Khách hàng truy cập trái phép /admin/products bị chặn về Trang chủ."""
    client, _ = bb_ctx
    _login(client, "khachhang_test")
    res = client.get("/admin/products", follow_redirects=False)
    assert res.status_code == 302
    assert res.headers["Location"] in ("/", "http://localhost/")
