# -*- coding: utf-8 -*-
"""
Bộ chạy Kiểm thử Trình duyệt Selenium Chrome cho Báo cáo TX1 - Nhóm 18:
- Hỗ trợ minh họa trực quan các ca Tích hợp (--suite integration --cases IT06,IT14,IT15)
- Hỗ trợ đầy đủ 15 ca Kiểm thử Hệ thống đầu cuối (--suite system --cases ST01..ST15, mặc định ST05,ST12,ST10 hoặc ALL)
- Mỗi ca sử dụng một máy chủ Flask cục bộ trên cổng tự do kèm CSDL SQLite thử nghiệm cô lập,
  tự động lưu steps.json, checks.json, các ảnh step_XX.png và ảnh kết thúc result.png.

Ví dụ lệnh thực thi:
  .\\venv\\Scripts\\python.exe kiem_thu\\ban_bao_cao\\run_web.py --suite integration --cases IT06,IT14,IT15 --delay 1.5 --case-delay 4
  .\\venv\\Scripts\\python.exe kiem_thu\\ban_bao_cao\\run_web.py --suite system --cases ST05,ST12,ST10 --delay 1.5 --case-delay 4
  .\\venv\\Scripts\\python.exe kiem_thu\\ban_bao_cao\\run_web.py --suite system --cases ALL --headless
"""
import argparse
import html
import json
import os
import socket
import sqlite3
import sys
import tempfile
import threading
import time
from datetime import datetime
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from werkzeug.security import generate_password_hash
from werkzeug.serving import make_server

ROOT_DIR = Path(__file__).resolve().parents[2]
KIEM_THU_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import app as flower_app  # noqa: E402


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class IsolatedWebServer:
    """Khởi chạy máy chủ Flask thật trên cổng riêng kèm CSDL SQLite thử nghiệm mới."""

    def __init__(self, case_id: str):
        self.case_id = case_id
        self._tmp = tempfile.TemporaryDirectory(prefix=f"tx1_web_{case_id.lower()}_")
        self.db_path = os.path.join(self._tmp.name, "web_shop.db")
        self._orig_db = flower_app.DB_PATH
        self.port = _free_port()
        self.base_url = f"http://127.0.0.1:{self.port}"
        self._srv = None
        self._thread = None

    def __enter__(self):
        flower_app.DB_PATH = self.db_path
        flower_app.app.config["TESTING"] = False
        flower_app.init_db()

        conn = sqlite3.connect(self.db_path)
        conn.execute(
            "INSERT INTO users (username, password, fullname, role) VALUES (?, ?, ?, ?)",
            ("khach_test", generate_password_hash("123456"), "Nguoi nhan test", "customer"),
        )
        conn.commit()
        conn.close()

        self._srv = make_server("127.0.0.1", self.port, flower_app.app, threaded=True)
        self._thread = threading.Thread(target=self._srv.serve_forever, daemon=True)
        self._thread.start()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._srv is not None:
            self._srv.shutdown()
        flower_app.DB_PATH = self._orig_db
        self._tmp.cleanup()

    def query_all(self, sql: str, params=()):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
        conn.close()
        return rows


class BrowserHarness:
    """Điều khiển Chrome, ghi nhận từng bước thao tác và hiển thị thẻ kết luận minh chứng."""

    def __init__(self, driver, server: IsolatedWebServer, case_dir: Path, delay: float, case_label: str):
        self.driver = driver
        self.server = server
        self.case_dir = case_dir
        self.case_label = case_label
        self.delay = delay
        self.steps = []
        self.checks = []

    def indicate(self, element, action):
        self.driver.execute_script("""
const [el, verb] = arguments;
el.scrollIntoView({block:'center', inline:'nearest', behavior:'instant'});
const rect = el.getBoundingClientRect();
document.getElementById('tx1-action-guide')?.remove();
const host = document.createElement('div');
host.id = 'tx1-action-guide';
host.style.cssText = 'position:fixed;inset:0;z-index:2147483647;pointer-events:none;';
document.body.appendChild(host);
const root = host.attachShadow({mode:'open'});
const ring = document.createElement('div');
ring.style.cssText = 'position:absolute;border:4px solid #d44800;border-radius:6px;box-shadow:0 0 0 3px white;box-sizing:border-box;';
Object.assign(ring.style,{left:(rect.left-4)+'px',top:(rect.top-4)+'px',width:(rect.width+8)+'px',height:(rect.height+8)+'px'});
const tag = document.createElement('div');
tag.style.cssText = 'position:absolute;background:#8d2900;color:white;padding:6px 10px;border-radius:5px;font:bold 16px/1.35 Segoe UI,Arial,sans-serif;max-width:90vw;';
const fields = {username:'Tên đăng nhập',password:'Mật khẩu',quantity:'Số lượng',receiver:'Người nhận',phone:'Số điện thoại',address:'Địa chỉ',name:'Tên sản phẩm',price:'Giá',image_url:'Đường dẫn ảnh',description:'Mô tả'};
tag.textContent = verb + ' · ' + (fields[el.name] || el.innerText?.trim() || el.getAttribute('aria-label') || el.name || 'Nút');
root.append(ring, tag);
tag.style.left = Math.max(4,Math.min(rect.left,innerWidth-tag.offsetWidth-4))+'px';
tag.style.top = (rect.top > tag.offsetHeight+12 ? rect.top-tag.offsetHeight-8 : Math.min(rect.bottom+8,innerHeight-tag.offsetHeight-4))+'px';
const caption = document.getElementById('tx1-step-caption');
if (caption) caption.style.visibility = 'hidden';
        """, element, action)
        if self.delay > 0:
            time.sleep(self.delay)

    def click(self, element):
        self.indicate(element, "Sắp bấm")
        element.click()

    def enter(self, element, value):
        self.indicate(element, "Sắp nhập")
        element.clear()
        element.send_keys(value)

    def step(self, action_desc: str):
        idx = len(self.steps) + 1
        label = f"{self.case_label} · Bước {idx}"
        print(f"{label} | {action_desc}", flush=True)
        # Keep the caption outside the shop text inspected by Selenium.
        self.driver.execute_script("""
            document.getElementById('tx1-action-guide')?.remove();
            let frame = document.getElementById('tx1-step-caption');
            if (!frame) {
                frame = document.createElement('iframe');
                frame.id = 'tx1-step-caption';
                frame.title = 'Tiến trình kiểm thử';
                frame.style.cssText = 'position:fixed;top:68px;right:16px;width:min(360px,85vw);'
                    + 'border:0;border-radius:10px;pointer-events:none;z-index:999998;';
                document.body.appendChild(frame);
            }
            frame.style.visibility = 'visible';
            const doc = frame.contentDocument;
            const body = doc.body;
            body.style.cssText = 'margin:0;padding:12px;background:#123c50;color:white;'
                + 'font:15px/1.45 Segoe UI,Arial,sans-serif;';
            const heading = doc.createElement('strong');
            heading.textContent = arguments[0];
            const description = doc.createElement('div');
            description.textContent = arguments[1];
            body.replaceChildren(heading, description);
            frame.style.height = body.offsetHeight + 'px';
        """, label, action_desc)
        if self.delay > 0:
            time.sleep(self.delay)
        snap_name = f"step_{idx:02d}.png"
        self.driver.save_screenshot(str(self.case_dir / snap_name))
        self.steps.append({
            "step": idx,
            "description": action_desc,
            "url": self.driver.current_url,
            "screenshot": snap_name,
        })

    def check(self, name: str, passed: bool, expected: str, actual: str):
        self.checks.append({
            "name": name,
            "passed": bool(passed),
            "expected": expected,
            "actual": actual,
        })

    def open(self, path: str, desc: str = ""):
        self.driver.get(self.server.base_url + path)
        self.step(desc or f"Mở đường dẫn {path}")

    def login(self, username: str, password: str = "123456"):
        self.open("/login", f"Mở trang đăng nhập ({username})")
        u = self.driver.find_element(By.NAME, "username")
        p = self.driver.find_element(By.NAME, "password")
        self.enter(u, username)
        self.enter(p, password)
        self.click(self.driver.find_element(By.CSS_SELECTOR, "form button[type='submit']"))
        self.step(f"Đăng nhập tài khoản {username}")

    def logout(self):
        self.open("/logout", "Đăng xuất tài khoản hiện tại")

    def add_product_from_home(self, product_id: int):
        self.open("/", "Mở trang chủ danh mục hoa")
        form = self.driver.find_element(By.CSS_SELECTOR, f"form[action='/cart/add/{product_id}']")
        self.click(form.find_element(By.CSS_SELECTOR, "button[type='submit']"))
        self.step(f"Nhấn Thêm vào giỏ sản phẩm ID {product_id}")

    def update_cart_qty(self, product_id: int, qty: int):
        self.open("/cart", "Mở trang giỏ hàng")
        form = self.driver.find_element(By.CSS_SELECTOR, f"form[action='/update_cart/{product_id}']")
        inp = form.find_element(By.NAME, "quantity")
        self.driver.execute_script("arguments[0].removeAttribute('min'); arguments[0].value = '';", inp)
        self.enter(inp, str(qty))
        self.click(form.find_element(By.CSS_SELECTOR, "button[type='submit']"))
        self.step(f"Cập nhật số lượng ID {product_id} thành {qty}")

    def remove_cart_item(self, product_id: int):
        self.open("/cart", "Mở trang giỏ hàng để xóa sản phẩm")
        form = self.driver.find_element(By.CSS_SELECTOR, f"form[action='/cart/remove/{product_id}']")
        self.click(form.find_element(By.CSS_SELECTOR, "button[type='submit']"))
        self.step(f"Xóa sản phẩm ID {product_id} khỏi giỏ")

    def fill_and_submit_checkout(self, receiver: str, phone: str, address: str, bypass_html5: bool = False):
        self.open("/checkout", "Mở trang Xác nhận đặt hàng (/checkout)")
        if bypass_html5:
            self.driver.execute_script(
                "document.querySelectorAll('form [required]').forEach(el => el.removeAttribute('required'));"
            )
        r_el = self.driver.find_element(By.NAME, "receiver")
        p_el = self.driver.find_element(By.NAME, "phone")
        a_el = self.driver.find_element(By.NAME, "address")
        self.enter(r_el, receiver)
        self.enter(p_el, phone)
        self.enter(a_el, address)
        self.click(self.driver.find_element(By.CSS_SELECTOR, ".form-box form button[type='submit']"))
        self.step(f"Gửi biểu mẫu đặt hàng (SĐT='{phone}')")

    def nav_cart_text(self) -> str:
        els = self.driver.find_elements(By.CSS_SELECTOR, "header.navbar nav a[href='/cart']")
        return els[0].text.strip() if els else ""

    def flash_texts(self):
        return [el.text.strip() for el in self.driver.find_elements(By.CSS_SELECTOR, ".flash")]

    def show_banner(self, case_id: str, title: str, idx: int, total: int, checkpoint: str, passed: bool, fail_note: str = ""):
        bg = "#0f764a" if passed else "#b91c1c"
        head_lbl = f"HOÀN TẤT: {case_id}" if passed else f"KHÔNG ĐẠT YÊU CẦU: {case_id}"
        badge = "PASS" if passed else "FAIL / NGHI LỖI"
        res_txt = "Tất cả điểm đối chiếu đạt" if passed else "Không thỏa điều kiện kiểm thử"
        extra_html = (
            f"<div style='margin-top:6px;padding-top:6px;border-top:1px solid rgba(255,255,255,0.25);font-size:11px;line-height:1.35;'>"
            f"{html.escape(fail_note)}</div>"
            if (not passed and fail_note)
            else ""
        )
        card_html = (
            f"<div id='tx1-result-banner' style='position:fixed;top:64px;right:16px;z-index:999999;"
            f"width:340px;background:{bg};color:#fff;padding:12px 14px;border-radius:10px;"
            f"box-shadow:0 8px 24px rgba(0,0,0,0.28);font-family:Segoe UI,Arial,sans-serif;'>"
            f"<div style='display:flex;justify-content:space-between;align-items:center;font-size:12px;font-weight:700;'>"
            f"<span>{html.escape(head_lbl)}</span>"
            f"<span style='background:rgba(255,255,255,0.22);padding:2px 8px;border-radius:99px;font-size:11px;'>{badge}</span></div>"
            f"<div style='margin-top:5px;font-size:13px;font-weight:700;'>{html.escape(title)}</div>"
            f"<div style='margin-top:3px;font-size:11.5px;opacity:0.92;'>Ca {idx}/{total} · Bước {len(self.steps)}</div>"
            f"<div style='margin-top:3px;font-size:11.5px;'>Kết quả: {res_txt}</div>"
            f"<div style='margin-top:3px;font-size:11px;opacity:0.92;'>Điểm kiểm tra: {html.escape(checkpoint)}</div>"
            f"{extra_html}</div>"
        )
        self.driver.execute_script(
            "document.getElementById('tx1-step-caption')?.remove();"
            "const old=document.getElementById('tx1-result-banner'); if(old) old.remove();"
            "document.body.insertAdjacentHTML('beforeend', arguments[0]);",
            card_html,
        )


# ==============================================================================
# KỊCH BẢN TÍCH HỢP TRÊN CHROME (IT06, IT14, IT15)
# ==============================================================================
def web_it06(h: BrowserHarness):
    h.login("khach_test")
    h.add_product_from_home(1)
    h.update_cart_qty(1, 2)
    h.fill_and_submit_checkout("Nguoi nhan test", "0900000000", "Dia chi kiem thu")
    h.open("/cart", "Quay lại trang giỏ hàng kiểm tra giỏ đã làm trống")
    orders = h.server.query_all("SELECT * FROM orders")
    h.check("Lưu đúng 1 đơn 700.000đ", len(orders) == 1 and orders[0]["total"] == 700000, "1 đơn, total=700000", str(orders))
    h.check("Giỏ hàng trống sau đặt", h.nav_cart_text() == "Giỏ hàng (0)", "Giỏ hàng (0)", h.nav_cart_text())
    return "Giỏ → checkout → orders → session", ""


def web_it14(h: BrowserHarness):
    h.login("khach_test")
    h.add_product_from_home(1)
    h.fill_and_submit_checkout("Nguoi nhan test", "abcdef", "Dia chi kiem thu")
    orders = h.server.query_all("SELECT id, phone, total FROM orders")
    no_order = len(orders) == 0
    cart_kept = h.nav_cart_text() == "Giỏ hàng (1)"
    h.check("Từ chối SĐT bằng chữ (BS-01)", no_order and cart_kept, "orders=[], Giỏ hàng (1)", f"orders={orders}, nav={h.nav_cart_text()}")
    return "Xác thực checkout → orders → session", f"Theo BS-01 phải từ chối SĐT 'abcdef', thực tế orders={orders} và giỏ bị xóa."


def web_it15(h: BrowserHarness):
    h.login("admin")
    h.open("/admin/products", "Admin mở trang Quản lý sản phẩm")
    h.logout()
    h.login("khach_test")
    h.add_product_from_home(1)
    # Xóa sản phẩm ID 1 từ phía quản trị trong CSDL khi khách đang giữ giỏ
    conn = sqlite3.connect(h.server.db_path)
    conn.execute("DELETE FROM products WHERE id = 1")
    conn.commit()
    conn.close()
    h.open("/cart", "Khách mở lại trang giỏ sau khi sản phẩm ID 1 bị xóa")
    body_txt = h.driver.find_element(By.TAG_NAME, "body").text
    nav_txt = h.nav_cart_text()
    h.check("Trang giỏ báo trống & bộ đếm về 0 (BS-02)", ("Giỏ hàng đang trống" in body_txt) and (nav_txt == "Giỏ hàng (0)"), "Giỏ hàng (0)", nav_txt)
    return "products → get_cart_items → bộ đếm giỏ", f"Trang giỏ trống nhưng thanh menu vẫn hiển thị '{nav_txt}' (session còn giữ ID cũ)."


# ==============================================================================
# 15 KỊCH BẢN HỆ THỐNG SELENIUM TRÊN CHROME (ST01 - ST15)
# ==============================================================================
def web_st01(h: BrowserHarness):
    h.login("khach_test")
    h.add_product_from_home(1)
    h.update_cart_qty(1, 2)
    h.fill_and_submit_checkout("Nguoi nhan test", "0912345678", "123 Cau Giay, Ha Noi")
    body = h.driver.find_element(By.TAG_NAME, "body").text
    ok = ("/orders" in h.driver.current_url) and ("700.000" in body) and (h.nav_cart_text() == "Giỏ hàng (0)")
    h.check("Mua 2 bó Hoa hồng đỏ thành công", ok, "Đơn 700.000đ & Giỏ hàng (0)", h.nav_cart_text())
    return "Danh mục → giỏ (2 bó) → đặt hàng → lịch sử đơn", ""


def web_st02(h: BrowserHarness):
    h.login("khach_test")
    h.add_product_from_home(1)
    h.add_product_from_home(2)
    h.update_cart_qty(2, 3)
    h.fill_and_submit_checkout("Tran Thi B", "0901234567", "456 Cau Giay, Ha Noi")
    body = h.driver.find_element(By.TAG_NAME, "body").text
    ok = ("1.190.000" in body) and ("Hoa hồng đỏ" in body) and ("Hoa hướng dương" in body) and (h.nav_cart_text() == "Giỏ hàng (0)")
    h.check("Đặt nhiều loại hoa tổng 1.190.000đ", ok, "1.190.000đ, 2 loại hoa", h.driver.current_url)
    return "Chọn 2 loại hoa (4 bó) → đặt hàng → lịch sử đơn", ""


def web_st03(h: BrowserHarness):
    h.login("khach_test")
    h.add_product_from_home(1)
    h.update_cart_qty(1, 3)
    c1 = "1.050.000" in h.driver.find_element(By.TAG_NAME, "body").text
    h.update_cart_qty(1, 1)
    c2 = "350.000" in h.driver.find_element(By.TAG_NAME, "body").text
    h.fill_and_submit_checkout("Nguoi nhan test", "0912345678", "Ha Noi")
    body = h.driver.find_element(By.TAG_NAME, "body").text
    h.check("Tăng lên 3 rồi giảm về 1 trước khi đặt", c1 and c2 and ("350.000" in body), "1.050.000đ -> 350.000đ", h.driver.current_url)
    return "Đổi số lượng giỏ (3 → 1) → đặt hàng", ""


def web_st04(h: BrowserHarness):
    h.login("khach_test")
    h.add_product_from_home(1)
    h.add_product_from_home(2)
    h.remove_cart_item(1)
    h.fill_and_submit_checkout("Nguoi nhan test", "0912345678", "Ha Noi")
    body = h.driver.find_element(By.TAG_NAME, "body").text
    ok = ("Hoa hồng đỏ" not in body) and ("Hoa hướng dương" in body) and ("280.000" in body)
    h.check("Xóa Hoa hồng đỏ, đặt Hoa hướng dương 280.000đ", ok, "Đơn 280.000đ không có Hoa hồng đỏ", h.driver.current_url)
    return "Thêm 2 loại → xóa 1 loại → đặt phần còn lại", ""


def web_st05(h: BrowserHarness):
    h.login("khach_test")
    h.open("/cart", "Mở giỏ hàng xác nhận đang trống")
    h.open("/checkout", "Truy cập trực tiếp /checkout khi giỏ trống")
    flashes = h.flash_texts()
    orders = h.server.query_all("SELECT id FROM orders")
    ok = h.driver.current_url.endswith("/cart") and any("Giỏ hàng đang trống" in f for f in flashes) and len(orders) == 0
    h.check("Chặn /checkout khi giỏ trống, chuyển về /cart", ok, "/cart + thông báo giỏ trống + 0 đơn", f"url={h.driver.current_url}, flashes={flashes}")
    return "Hành trình người dùng: Giỏ trống → checkout → quay về giỏ", ""


def web_st06(h: BrowserHarness):
    h.add_product_from_home(1)
    h.open("/checkout", "Khách vãng lai bấm thanh toán → yêu cầu đăng nhập")
    redirected_login = "/login" in h.driver.current_url
    u = h.driver.find_element(By.NAME, "username")
    p = h.driver.find_element(By.NAME, "password")
    h.enter(u, "khach_test")
    h.enter(p, "123456")
    h.click(h.driver.find_element(By.CSS_SELECTOR, "form button[type='submit']"))
    h.step("Đăng nhập và giữ nguyên giỏ hàng cũ")
    h.fill_and_submit_checkout("Nguoi nhan test", "0912345678", "Ha Noi")
    body = h.driver.find_element(By.TAG_NAME, "body").text
    h.check("Giữ giỏ hàng sau đăng nhập và đặt thành công", redirected_login and ("350.000" in body), "Đơn 350.000đ", h.driver.current_url)
    return "Giỏ khách vãng lai → đăng nhập → tiếp tục đặt hàng", ""


def web_st07(h: BrowserHarness):
    h.login("khach_test")
    h.add_product_from_home(1)
    h.fill_and_submit_checkout("   ", "0912345678", "Ha Noi")
    err_shown = any("Vui lòng điền đầy đủ" in f for f in h.flash_texts())
    no_order_yet = len(h.server.query_all("SELECT id FROM orders")) == 0
    h.fill_and_submit_checkout("Nguoi nhan hop le", "0912345678", "Ha Noi")
    final_orders = h.server.query_all("SELECT id FROM orders")
    h.check("Từ chối tên khoảng trắng rồi cho đặt lại khi sửa đúng", err_shown and no_order_yet and len(final_orders) == 1, "Báo lỗi -> đặt lại thành công", f"err={err_shown}, orders={len(final_orders)}")
    return "Tên khoảng trắng (báo lỗi) → sửa tên hợp lệ → đặt thành công", ""


def web_st08(h: BrowserHarness):
    h.login("khach_test")
    h.add_product_from_home(1)
    h.open("/checkout", "Mở trang checkout thử bỏ trống SĐT")
    p_el = h.driver.find_element(By.NAME, "phone")
    is_req = p_el.get_attribute("required") is not None
    h.click(h.driver.find_element(By.CSS_SELECTOR, ".form-box form button[type='submit']"))
    h.step("Trình duyệt chặn gửi biểu mẫu khi bỏ trống SĐT (HTML5 required)")
    still_checkout = "/checkout" in h.driver.current_url
    h.fill_and_submit_checkout("Nguoi nhan test", "0912345678", "Ha Noi")
    h.check("Chặn SĐT rỗng và đặt được sau khi điền đủ", is_req and still_checkout and ("/orders" in h.driver.current_url), "Chặn rỗng -> đặt thành công", h.driver.current_url)
    return "Bỏ trống SĐT (chặn) → bổ sung SĐT → đặt thành công", ""


def web_st09(h: BrowserHarness):
    h.login("khach_test")
    h.add_product_from_home(1)
    h.fill_and_submit_checkout("Nguoi nhan test", "abcdef", "Dia chi kiem thu")
    stayed = "/checkout" in h.driver.current_url
    no_orders = len(h.server.query_all("SELECT id FROM orders")) == 0
    h.check("Từ chối SĐT bằng chữ trên giao diện (BS-01)", stayed and no_orders, "Ở lại /checkout, 0 đơn", f"url={h.driver.current_url}, flashes={h.flash_texts()}")
    return "Hành trình người dùng: Nhập SĐT chữ → xác nhận → kiểm tra đơn", f"Website vẫn chuyển tới {h.driver.current_url} và báo Đặt hàng thành công với SĐT='abcdef'."


def web_st10(h: BrowserHarness):
    h.login("khach_test")
    h.add_product_from_home(1)
    h.fill_and_submit_checkout("Nguoi nhan test", "123", "Dia chi kiem thu")
    stayed = "/checkout" in h.driver.current_url
    no_orders = len(h.server.query_all("SELECT id FROM orders")) == 0
    actual_info = {"url": h.driver.current_url, "error": [], "success": h.flash_texts()}
    h.check("Từ chối SĐT quá ngắn '123' theo BS-01", stayed and no_orders, "Ở lại /checkout, báo lỗi SĐT, giữ giỏ", str(actual_info))
    return (
        "Hành trình người dùng: Nhập sai → xác nhận → kiểm tra đơn và giỏ",
        f"Website phải từ chối SĐT không hợp lệ với người dùng: mong đợi Không chuyển tới trang đơn, có thông báo lỗi; thực tế {actual_info}",
    )


def web_st11(h: BrowserHarness):
    h.login("admin")
    h.open("/admin/products", "Admin mở trang Quản lý hoa")
    form = h.driver.find_element(By.CSS_SELECTOR, "form[action='/admin/products/add']")
    h.enter(form.find_element(By.NAME, "name"), "Hoa kiem thu ST11")
    h.enter(form.find_element(By.NAME, "price"), "150000")
    h.enter(form.find_element(By.NAME, "image_url"), "/static/placeholder.svg")
    h.enter(form.find_element(By.NAME, "description"), "Hoa moi them")
    h.click(form.find_element(By.CSS_SELECTOR, "button[type='submit']"))
    h.step("Admin thêm hoa mới giá 150.000đ")
    new_rows = h.server.query_all("SELECT id FROM products WHERE name = 'Hoa kiem thu ST11'")
    new_id = new_rows[0]["id"]
    h.logout()
    h.login("khach_test")
    h.add_product_from_home(new_id)
    h.fill_and_submit_checkout("Nguoi nhan test", "0912345678", "Ha Noi")
    body = h.driver.find_element(By.TAG_NAME, "body").text
    h.check("Khách thấy và mua được hoa mới 150.000đ", ("Hoa kiem thu ST11" in body) and ("150.000" in body), "Đơn 150.000đ", h.driver.current_url)
    return "Admin thêm hoa mới → khách thấy trên trang chủ và đặt mua", ""


def web_st12(h: BrowserHarness):
    h.login("admin")
    h.open("/admin/products/edit/1", "Admin mở trang sửa sản phẩm ID 1")
    n_el = h.driver.find_element(By.NAME, "name")
    p_el = h.driver.find_element(By.NAME, "price")
    h.enter(n_el, "Hong vang test")
    h.enter(p_el, "500000")
    h.click(h.driver.find_element(By.CSS_SELECTOR, "form button[type='submit']"))
    h.step("Admin lưu tên mới 'Hong vang test', giá 500.000đ")
    h.logout()
    h.login("khach_test")
    h.add_product_from_home(1)
    h.fill_and_submit_checkout("Nguoi nhan test", "0912345678", "Dia chi kiem thu")
    body = h.driver.find_element(By.TAG_NAME, "body").text
    ok = ("Hong vang test" in body) and ("500.000" in body) and (h.nav_cart_text() == "Giỏ hàng (0)")
    h.check("Đồng bộ tên & giá mới 500.000đ xuyên vai trò Admin → Khách", ok, "Hong vang test - 500.000đ, Giỏ hàng (0)", h.nav_cart_text())
    return "Admin sửa hoa → khách xem danh mục → đặt mua → lịch sử 500.000đ", ""


def web_st13(h: BrowserHarness):
    h.login("admin")
    h.open("/admin/products", "Admin mở trang Quản lý hoa")
    del_form = h.driver.find_element(By.CSS_SELECTOR, "form[action='/admin/products/delete/1']")
    h.driver.execute_script("arguments[0].removeAttribute('onsubmit');", del_form)
    h.click(del_form.find_element(By.CSS_SELECTOR, "button[type='submit']"))
    h.step("Admin xóa Hoa hồng đỏ (ID 1)")
    h.logout()
    h.open("/", "Khách mở trang chủ kiểm tra danh mục sau khi xóa")
    cards = h.driver.find_elements(By.CSS_SELECTOR, ".product-grid .card")
    body = h.driver.find_element(By.TAG_NAME, "body").text
    h.check("Hoa hồng đỏ biến mất, danh mục còn 5 sản phẩm", ("Hoa hồng đỏ" not in body) and (len(cards) == 5), "5 sản phẩm, không còn Hoa hồng đỏ", f"cards={len(cards)}")
    return "Admin xóa sản phẩm → danh mục khách hàng còn 5 hoa", ""


def web_st14(h: BrowserHarness):
    h.login("khach_test")
    h.open("/admin/products", "Khách thử truy cập trái phép /admin/products")
    blocked = any("không có quyền" in f for f in h.flash_texts())
    h.add_product_from_home(1)
    h.fill_and_submit_checkout("Nguoi nhan test", "0912345678", "Ha Noi")
    ok = blocked and ("/orders" in h.driver.current_url)
    h.check("Chặn khách vào trang quản trị nhưng phiên mua hàng vẫn hoạt động", ok, "Bị chặn quản trị + mua hoa thành công", f"blocked={blocked}, url={h.driver.current_url}")
    return "Khách bị chặn /admin → quay về mua hàng bình thường", ""


def web_st15(h: BrowserHarness):
    h.login("khach_test")
    h.add_product_from_home(1)
    conn = sqlite3.connect(h.server.db_path)
    conn.execute("DELETE FROM products WHERE id = 1")
    conn.commit()
    conn.close()
    h.open("/cart", "Khách mở lại giỏ hàng sau khi sản phẩm đã bị Admin xóa")
    nav_txt = h.nav_cart_text()
    h.check("Giỏ hàng trống và bộ đếm hiển thị 0 (BS-02)", nav_txt == "Giỏ hàng (0)", "Giỏ hàng (0)", nav_txt)
    return "Hoa trong giỏ bị xóa → kiểm tra trang giỏ & bộ đếm menu", f"Trang giỏ trống nhưng thanh điều hướng vẫn hiển thị '{nav_txt}'."


SUITE_REGISTRY = {
    "integration": {
        "default": ["IT06", "IT14", "IT15"],
        "cases": {
            "IT06": ("Lưu đơn hàng và làm trống giỏ", web_it06),
            "IT14": ("Từ chối số điện thoại bằng chữ", web_it14),
            "IT15": ("Đồng bộ giỏ sau khi admin xóa hoa", web_it15),
        },
    },
    "system": {
        "default": ["ST05", "ST12", "ST10"],
        "cases": {
            "ST01": ("Mua hai bó hoa thành công", web_st01),
            "ST02": ("Đặt nhiều loại hoa", web_st02),
            "ST03": ("Đổi số lượng trước khi đặt", web_st03),
            "ST04": ("Xóa một loại rồi đặt phần còn lại", web_st04),
            "ST05": ("Không đặt được khi giỏ trống", web_st05),
            "ST06": ("Đăng nhập rồi tiếp tục giỏ cũ", web_st06),
            "ST07": ("Sửa tên khoảng trắng rồi đặt lại", web_st07),
            "ST08": ("Bỏ trống SĐT rồi điền lại", web_st08),
            "ST09": ("Đặt với SĐT bằng chữ", web_st09),
            "ST10": ("Đặt với SĐT quá ngắn", web_st10),
            "ST11": ("Admin thêm hoa rồi khách mua", web_st11),
            "ST12": ("Admin sửa hoa rồi khách mua", web_st12),
            "ST13": ("Xóa hoa và kiểm tra phía khách", web_st13),
            "ST14": ("Khách bị chặn quản trị vẫn mua được", web_st14),
            "ST15": ("Hoa trong giỏ bị admin xóa", web_st15),
        },
    },
}


def build_driver(headless: bool):
    opts = Options()
    opts.add_argument("--window-size=1366,820")
    opts.add_argument("--disable-notifications")
    opts.add_argument("--log-level=3")
    if headless:
        opts.add_argument("--headless=new")
    return webdriver.Chrome(options=opts)


def main():
    parser = argparse.ArgumentParser(description="Bộ chạy Selenium Chrome minh chứng TX1 - Nhóm 18")
    parser.add_argument("--suite", choices=["integration", "system"], default="system")
    parser.add_argument("--cases", default="", help="Danh sách mã ca phân tách dấu phẩy (VD: ST05,ST12,ST10 hoặc ALL)")
    parser.add_argument("--delay", type=float, default=1.0, help="Thời gian chờ giữa các bước (giây)")
    parser.add_argument("--case-delay", type=float, default=3.0, help="Thời gian dừng cuối mỗi ca để quan sát (giây)")
    parser.add_argument("--headless", action="store_true", help="Chạy Chrome ẩn (không mở cửa sổ)")
    args = parser.parse_args()

    suite_info = SUITE_REGISTRY[args.suite]
    all_cases_map = suite_info["cases"]
    if not args.cases:
        selected_ids = suite_info["default"]
    elif args.cases.strip().upper() == "ALL":
        selected_ids = list(all_cases_map.keys())
    else:
        selected_ids = [c.strip().upper() for c in args.cases.split(",") if c.strip()]

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_dir = KIEM_THU_DIR / "runs_v3" / f"{args.suite}_web_{ts}"
    run_dir.mkdir(parents=True, exist_ok=True)

    total = len(selected_ids)
    pass_cnt = 0
    fail_cnt = 0
    err_cnt = 0

    for idx, cid in enumerate(selected_ids, start=1):
        title, fn = all_cases_map[cid]
        case_dir = run_dir / cid
        case_dir.mkdir(parents=True, exist_ok=True)
        driver = None
        try:
            with IsolatedWebServer(cid) as srv:
                driver = build_driver(args.headless)
                harness = BrowserHarness(driver, srv, case_dir, args.delay, f"Ca {idx}/{total} · {cid} · {title}")
                checkpoint, fail_note = fn(harness)
                passed = all(c["passed"] for c in harness.checks) and len(harness.checks) > 0
                harness.show_banner(cid, title, idx, total, checkpoint, passed, fail_note)
                driver.save_screenshot(str(case_dir / "result.png"))
                if args.case_delay > 0 and not args.headless:
                    time.sleep(args.case_delay)

                (case_dir / "steps.json").write_text(json.dumps(harness.steps, ensure_ascii=False, indent=2), encoding="utf-8")
                (case_dir / "checks.json").write_text(json.dumps(harness.checks, ensure_ascii=False, indent=2), encoding="utf-8")

                status = "PASS" if passed else "FAIL"
                if passed:
                    pass_cnt += 1
                else:
                    fail_cnt += 1
                print(f"[{args.suite.upper()}] {cid} ({title}): {status} -> {case_dir / 'result.png'}")
        except Exception as exc:
            err_cnt += 1
            print(f"[{args.suite.upper()}] {cid} ({title}): ERROR -> {type(exc).__name__}: {exc}")
        finally:
            if driver is not None:
                driver.quit()

    print(f"TOTAL {total} PASS {pass_cnt} FAIL {fail_cnt} ERROR {err_cnt}")
    print(f"Thư mục minh chứng: {run_dir}")


if __name__ == "__main__":
    main()
