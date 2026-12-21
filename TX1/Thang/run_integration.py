# -*- coding: utf-8 -*-
"""
Bộ chạy Kiểm thử Tích hợp (IT01 - IT15) cho hệ thống Website Bán Hoa Trực Tuyến - Nhóm 18.
Sử dụng Flask test_client kết hợp cơ sở dữ liệu SQLite thử nghiệm cô lập cho từng ca kiểm thử
(không làm thay đổi tệp shop.db gốc của dự án).

Cách chạy:
  - Từ thư mục gốc dự án:
      .\\venv\\Scripts\\python.exe kiem_thu\\ban_bao_cao\\run_integration.py
  - Hoặc từ thư mục kiem_thu:
      ..\\.venv\\Scripts\\python.exe ban_bao_cao\\run_integration.py
"""
import json
import os
import sqlite3
import sys
import tempfile
from datetime import datetime
from pathlib import Path

from werkzeug.security import generate_password_hash

ROOT_DIR = Path(__file__).resolve().parents[2]
KIEM_THU_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import app as flower_app  # noqa: E402


class CaseContext:
    """Quản lý CSDL SQLite tạm riêng biệt và Flask test_client cho một ca tích hợp."""

    def __init__(self, case_id: str):
        self.case_id = case_id
        self._tmp_dir = tempfile.TemporaryDirectory(prefix=f"tx1_{case_id.lower()}_")
        self.db_path = os.path.join(self._tmp_dir.name, "test_shop.db")
        self._orig_db_path = flower_app.DB_PATH

    def __enter__(self):
        flower_app.DB_PATH = self.db_path
        flower_app.app.config["TESTING"] = True
        flower_app.init_db()

        conn = sqlite3.connect(self.db_path)
        conn.execute(
            "INSERT INTO users (username, password, fullname, role) VALUES (?, ?, ?, ?)",
            ("khach_test", generate_password_hash("123456"), "Khach Thu Nghiem", "customer"),
        )
        conn.commit()
        conn.close()

        self.client = flower_app.app.test_client()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        flower_app.DB_PATH = self._orig_db_path
        self._tmp_dir.cleanup()

    def query_all(self, sql: str, params=()):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
        conn.close()
        return rows

    def get_cart(self, client=None):
        c = client or self.client
        with c.session_transaction() as sess:
            return dict(sess.get("cart", {}))

    def login_customer(self, client=None):
        c = client or self.client
        return c.post("/login", data={"username": "khach_test", "password": "123456"}, follow_redirects=True)

    def login_admin(self, client=None):
        c = client or self.client
        return c.post("/login", data={"username": "admin", "password": "123456"}, follow_redirects=True)


def run_preflight():
    with CaseContext("PREFLIGHT") as ctx:
        p1 = ctx.query_all("SELECT id, name, price FROM products WHERE id = 1")
        assert p1 and p1[0]["name"] == "Hoa hồng đỏ" and p1[0]["price"] == 350000, "Sai dữ liệu mẫu ID 1"
        with flower_app.app.test_request_context("/cart"):
            flower_app.session["cart"] = {"1": 2}
            items, total = flower_app.get_cart_items()
            assert len(items) == 1 and total == 700000, "get_cart_items() tính sai tổng tiền"


# ==============================================================================
# ĐỊNH NGHĨA 15 CA KIỂM THỬ TÍCH HỢP (IT01 - IT15)
# ==============================================================================
def case_it01(ctx: CaseContext):
    before_cnt = len(ctx.query_all("SELECT id FROM products"))
    ctx.client.post("/cart/add/1", follow_redirects=True)
    cart = ctx.get_cart()
    after_cnt = len(ctx.query_all("SELECT id FROM products"))
    html = ctx.client.get("/cart").get_data(as_text=True)
    ok = (cart == {"1": 1}) and (before_cnt == after_cnt) and ("Hoa hồng đỏ" in html) and ("350.000" in html)
    return ok, f"cart={cart}; products giữ nguyên={before_cnt == after_cnt}"


def case_it02(ctx: CaseContext):
    ctx.client.post("/cart/add/1", follow_redirects=True)
    ctx.client.post("/cart/add/1", follow_redirects=True)
    cart = ctx.get_cart()
    ok = cart == {"1": 2}
    return ok, f"cart={cart}"


def case_it03(ctx: CaseContext):
    ctx.client.post("/cart/add/1", follow_redirects=True)
    res = ctx.client.post("/update_cart/1", data={"quantity": "2"}, follow_redirects=True)
    html = res.get_data(as_text=True)
    cart = ctx.get_cart()
    has_700 = "700.000" in html
    ok = (cart == {"1": 2}) and has_700
    return ok, f"cart={cart}; HTML có 700.000={has_700}"


def case_it04(ctx: CaseContext):
    ctx.client.post("/cart/add/1", follow_redirects=True)
    res = ctx.client.post("/update_cart/1", data={"quantity": "0"}, follow_redirects=True)
    html = res.get_data(as_text=True)
    cart = ctx.get_cart()
    has_msg = "Số lượng phải lớn hơn 0" in html
    ok = (cart == {"1": 1}) and has_msg
    return ok, f"cart={cart}; thông báo={has_msg}"


def case_it05(ctx: CaseContext):
    res = ctx.client.post("/cart/add/99999", follow_redirects=True)
    html = res.get_data(as_text=True)
    cart = ctx.get_cart()
    ok = (cart == {}) and ("Sản phẩm không tồn tại" in html)
    return ok, f"Sản phẩm 99999 không tồn tại; cart={cart}"


def case_it06(ctx: CaseContext):
    ctx.login_customer()
    ctx.client.post("/cart/add/1", follow_redirects=True)
    ctx.client.post("/update_cart/1", data={"quantity": "2"}, follow_redirects=True)
    res = ctx.client.post(
        "/checkout",
        data={
            "receiver": "Nguoi nhan test",
            "phone": "0900000000",
            "address": "Dia chi kiem thu",
        },
        follow_redirects=False,
    )
    loc = res.headers.get("Location", "")
    path = "/" + loc.split("/", 3)[-1] if "://" in loc else loc
    orders = ctx.query_all("SELECT * FROM orders")
    cart = ctx.get_cart()
    ok = (
        len(orders) == 1
        and orders[0]["total"] == 700000
        and orders[0]["status"] == "Chờ xử lý"
        and json.loads(orders[0]["detail"])[0]["quantity"] == 2
        and cart == {}
        and path == "/orders"
    )
    return ok, f"orders={orders}; cart={cart}; path={path}"


def case_it07(ctx: CaseContext):
    ctx.login_customer()
    res = ctx.client.post(
        "/checkout",
        data={"receiver": "Nguoi nhan", "phone": "0900000000", "address": "Ha Noi"},
        follow_redirects=False,
    )
    loc = res.headers.get("Location", "")
    path = "/" + loc.split("/", 3)[-1] if "://" in loc else loc
    orders = ctx.query_all("SELECT * FROM orders")
    ok = (orders == []) and (path == "/cart")
    return ok, f"orders={orders}; path={path}"


def case_it08(ctx: CaseContext):
    ctx.login_customer()
    ctx.client.post("/cart/add/1", follow_redirects=True)
    res = ctx.client.post(
        "/checkout",
        data={"receiver": "   ", "phone": "0900000000", "address": "Ha Noi"},
        follow_redirects=True,
    )
    html = res.get_data(as_text=True)
    orders = ctx.query_all("SELECT * FROM orders")
    cart = ctx.get_cart()
    rejected = "Vui lòng điền đầy đủ thông tin nhận hàng" in html
    ok = (orders == []) and (cart == {"1": 1}) and rejected
    return ok, f"orders={orders}; cart={cart}; từ chối={rejected}"


def case_it09(ctx: CaseContext):
    ctx.client.post("/cart/add/1", follow_redirects=True)
    res = ctx.client.post(
        "/checkout",
        data={"receiver": "Khach", "phone": "0900000000", "address": "Ha Noi"},
        follow_redirects=False,
    )
    loc = res.headers.get("Location", "")
    path = "/" + loc.split("/", 3)[-1] if "://" in loc else loc
    orders = ctx.query_all("SELECT * FROM orders")
    ok = (orders == []) and (path == "/login")
    return ok, f"orders={orders}; path={path}"


def case_it10(ctx: CaseContext):
    ctx.login_admin()
    ctx.client.post(
        "/admin/products/add",
        data={
            "name": "Hoa kiem thu",
            "price": "150000",
            "description": "Hoa dung de kiem thu",
            "image_url": "/static/placeholder.svg",
        },
        follow_redirects=True,
    )
    added = ctx.query_all("SELECT * FROM products WHERE name = ?", ("Hoa kiem thu",))
    home_html = ctx.client.get("/").get_data(as_text=True)
    on_home = "Hoa kiem thu" in home_html
    ok = (len(added) == 1) and (added[0]["price"] == 150000) and on_home
    return ok, f"products={added}; trang chủ có hoa mới={on_home}"


def case_it11(ctx: CaseContext):
    ctx.login_admin()
    ctx.client.post(
        "/admin/products/edit/1",
        data={
            "name": "Hong vang test",
            "price": "500.000",
            "description": "Da cap nhat",
            "image_url": "/static/placeholder.svg",
        },
        follow_redirects=True,
    )
    p1 = ctx.query_all("SELECT name, price FROM products WHERE id = 1")
    home_html = ctx.client.get("/").get_data(as_text=True)
    updated_home = ("Hong vang test" in home_html) and ("500.000" in home_html)
    ok = (p1 == [{"name": "Hong vang test", "price": 500000}]) and updated_home
    return ok, f"products={p1}; trang chủ cập nhật={updated_home}"


def case_it12(ctx: CaseContext):
    ctx.login_admin()
    ctx.client.post("/admin/products/delete/1", follow_redirects=True)
    p1 = ctx.query_all("SELECT id FROM products WHERE id = 1")
    home_html = ctx.client.get("/").get_data(as_text=True)
    btn_exists = "/cart/add/1" in home_html
    ok = (p1 == []) and (not btn_exists)
    return ok, f"product_1={p1}; nút mua ID1 còn={btn_exists}"


def case_it13(ctx: CaseContext):
    before = ctx.query_all("SELECT id, name, price FROM products ORDER BY id")
    ctx.login_customer()
    res = ctx.client.post(
        "/admin/products/add",
        data={
            "name": "Hoa trai phep",
            "price": "100000",
            "description": "Khong duoc phep",
            "image_url": "/static/placeholder.svg",
        },
        follow_redirects=True,
    )
    html = res.get_data(as_text=True)
    after = ctx.query_all("SELECT id, name, price FROM products ORDER BY id")
    unchanged = before == after
    blocked = "Bạn không có quyền truy cập trang quản trị" in html
    ok = unchanged and blocked
    return ok, f"CSDL giữ nguyên={unchanged}; bị chặn={blocked}"


def case_it14(ctx: CaseContext):
    """Theo quy tắc BS-01: SĐT bằng chữ 'abcdef' phải bị từ chối, không tạo đơn và giữ giỏ."""
    ctx.login_customer()
    ctx.client.post("/cart/add/1", follow_redirects=True)
    ctx.client.post(
        "/checkout",
        data={"receiver": "Nguoi nhan test", "phone": "abcdef", "address": "Ha Noi"},
        follow_redirects=True,
    )
    orders = ctx.query_all("SELECT id, phone FROM orders")
    cart = ctx.get_cart()
    # Mong đợi theo BS-01: orders == [] và cart == {'1': 1}
    ok = (orders == []) and (cart == {"1": 1})
    return ok, f"orders={orders}; cart={cart}"


def case_it15(ctx: CaseContext):
    """Theo quy tắc BS-02: Khi admin xóa SP, giỏ phải loại ID cũ và bộ đếm về 0."""
    ctx.login_customer()
    ctx.client.post("/cart/add/1", follow_redirects=True)

    admin_client = flower_app.app.test_client()
    ctx.login_admin(admin_client)
    admin_client.post("/admin/products/delete/1", follow_redirects=True)

    p1 = ctx.query_all("SELECT id FROM products WHERE id = 1")
    html = ctx.client.get("/cart").get_data(as_text=True)
    cart = ctx.get_cart()
    empty_shown = "Giỏ hàng đang trống" in html
    badge_zero = "Giỏ hàng (0)" in html
    ok = (p1 == []) and empty_shown and (cart == {}) and badge_zero
    return ok, f"product_1={p1}; giỏ hiển thị trống={empty_shown}; cart={cart}; badge_zero={badge_zero}"


CASES = [
    ("IT01", "Thêm hoa mới vào giỏ", case_it01),
    ("IT02", "Thêm lặp cùng sản phẩm", case_it02),
    ("IT03", "Cập nhật số lượng và tổng tiền", case_it03),
    ("IT04", "Từ chối số lượng bằng 0", case_it04),
    ("IT05", "Thêm mã hoa không tồn tại", case_it05),
    ("IT06", "Lưu đơn hàng và làm trống giỏ", case_it06),
    ("IT07", "Chặn tạo đơn từ giỏ trống", case_it07),
    ("IT08", "Từ chối tên chỉ có khoảng trắng", case_it08),
    ("IT09", "Chặn đặt hàng khi chưa đăng nhập", case_it09),
    ("IT10", "Thêm hoa và đồng bộ danh mục", case_it10),
    ("IT11", "Sửa hoa và đồng bộ danh mục", case_it11),
    ("IT12", "Xóa hoa khỏi CSDL và danh mục", case_it12),
    ("IT13", "Chặn khách ghi dữ liệu quản trị", case_it13),
    ("IT14", "Từ chối số điện thoại bằng chữ", case_it14),
    ("IT15", "Đồng bộ giỏ sau khi admin xóa hoa", case_it15),
]


def main():
    run_preflight()

    ts = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    out_dir = KIEM_THU_DIR / "runs_v3" / f"integration_{ts}"
    out_dir.mkdir(parents=True, exist_ok=True)

    pass_cnt = 0
    fail_cnt = 0
    err_cnt = 0
    records = []

    for cid, title, fn in CASES:
        try:
            with CaseContext(cid) as ctx:
                ok, detail = fn(ctx)
            status = "PASS" if ok else "FAIL"
            if ok:
                pass_cnt += 1
            else:
                fail_cnt += 1
        except Exception as exc:
            status = "ERROR"
            detail = f"{type(exc).__name__}: {exc}"
            err_cnt += 1

        print(f"{cid}: {status} | {detail}")
        records.append({"id": cid, "title": title, "status": status, "detail": detail})

    total = len(CASES)
    print(f"TOTAL {total} PASS {pass_cnt} FAIL {fail_cnt} ERROR {err_cnt}")

    summary = {
        "suite": "integration",
        "timestamp": ts,
        "total": total,
        "passed": pass_cnt,
        "failed": fail_cnt,
        "errors": err_cnt,
        "cases": records,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Kết quả: {out_dir}")


if __name__ == "__main__":
    main()
