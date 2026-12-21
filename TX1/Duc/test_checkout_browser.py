# -*- coding: utf-8 -*-
"""
Bộ kiểm thử tự động trực quan trên trình duyệt Google Chrome (Selenium + pytest)
cho toàn bộ 18 Test Case (TC01 -> TC18) của hàm checkout().

Đặc điểm:
- CHỈ dùng pytest + selenium, tuyệt đối KHÔNG dùng unittest.
- Tự động khởi chạy Flask server nội bộ trên cổng ngẫu nhiên.
- Mỗi Test Case dùng 1 file SQLite tạm riêng biệt (tmp_path + monkeypatch),
  bảo vệ 100% file shop.db thật.
- Giữ 1 cửa sổ Chrome xuyên suốt 18 Test Case để quay video mượt mà,
  hiển thị bảng thông tin (Overlay Banner) trực tiếp trên giao diện web cho từng TC.
"""
import json
import os
import sys
import sqlite3
import threading
import time
import pytest
from werkzeug.serving import make_server
from selenium import webdriver
from selenium.webdriver.common.by import By

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import app as my_app
from app import app, init_db

# Thời gian dừng (giây) ở mỗi bước để người xem video nhìn rõ trên trình duyệt
STEP_DELAY = float(os.environ.get("DEMO_DELAY", "0.8"))


@pytest.fixture(scope="module")
def live_server():
    """Khởi chạy Flask server thật trên một luồng nền phục vụ trình duyệt Chrome."""
    app.config["TESTING"] = True
    app.config["SECRET_KEY"] = "test-secret-key-nhom-18"
    app.config["WTF_CSRF_ENABLED"] = False

    server = make_server("127.0.0.1", 0, app, threaded=True)
    port = server.server_port
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{port}"
    server.shutdown()


@pytest.fixture(scope="module")
def browser(live_server):
    """Mở 1 cửa sổ trình duyệt Google Chrome duy nhất chạy xuyên suốt 18 Test Case."""
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1280,860")
    options.add_argument("--disable-notifications")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])

    driver = webdriver.Chrome(options=options)
    driver.get(live_server)
    yield driver
    time.sleep(1.0)
    driver.quit()


@pytest.fixture
def isolated_db(tmp_path, monkeypatch):
    """Tạo CSDL SQLite tạm mới tinh cho từng Test Case (không chạm vào shop.db thật)."""
    db_file = os.path.join(tmp_path, "test_shop_browser.db")
    monkeypatch.setattr(my_app, "DB_PATH", db_file)
    init_db()

    conn = sqlite3.connect(db_file)
    conn.execute(
        "INSERT OR IGNORE INTO users (id, username, password, fullname, role) VALUES (?, ?, ?, ?, ?)",
        (1, "khachhang_test", "pbkdf2:sha256:fakehash123", "Nguyễn Văn Test", "customer")
    )
    conn.commit()
    conn.close()
    return db_file


def set_flask_session(driver, base_url, session_dict):
    """Mã hóa chữ ký session của Flask và nạp trực tiếp vào cookie trình duyệt Chrome."""
    serializer = app.session_interface.get_signing_serializer(app)
    signed_val = serializer.dumps(session_dict)
    driver.delete_all_cookies()
    driver.add_cookie({
        "name": app.config.get("SESSION_COOKIE_NAME", "session"),
        "value": signed_val,
        "path": "/",
    })


def show_test_banner(driver, tc_id, title, path_info, status_text, is_bug=False):
    """Hiển thị thanh trạng thái nổi trên đầu trang web để quay video nhìn rõ từng Test Case."""
    bg_color = "#b91c1c" if is_bug else "#0f766e"
    badge_bg = "#fef08a" if is_bug else "#d1fae5"
    badge_color = "#991b1b" if is_bug else "#065f46"
    driver.execute_script(
        """
        let old = document.getElementById('tx1-test-banner');
        if (old) old.remove();
        let banner = document.createElement('div');
        banner.id = 'tx1-test-banner';
        banner.style.cssText = `
            position: fixed; top: 12px; right: 12px; z-index: 999999;
            background: ${arguments[4]}; color: #fff; padding: 14px 18px;
            border-radius: 10px; box-shadow: 0 8px 24px rgba(0,0,0,0.35);
            font-family: Segoe UI, sans-serif; max-width: 460px; line-height: 1.45;
            border: 2px solid rgba(255,255,255,0.4);
        `;
        banner.innerHTML = `
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
                <span style="font-size:17px; font-weight:800;">ĐANG CHẠY: ${arguments[0]}</span>
                <span style="background:${arguments[5]}; color:${arguments[6]}; padding:3px 10px; border-radius:20px; font-weight:700; font-size:12px;">
                    ${arguments[3]}
                </span>
            </div>
            <div style="font-size:14px; font-weight:600; margin-bottom:4px;">${arguments[1]}</div>
            <div style="font-size:12px; opacity:0.9;">Nhánh / Đường cơ bản: <b>${arguments[2]}</b></div>
        `;
        document.body.appendChild(banner);
        """,
        tc_id, title, path_info, status_text, bg_color, badge_bg, badge_color
    )


def fill_and_submit_checkout(driver, tc_id, title, path_info, receiver, phone, address, is_bug=False):
    """Tự động điền form thanh toán trên Chrome, làm nổi bật ô nhập và bấm nút Xác nhận đặt hàng."""
    show_test_banner(driver, tc_id, title, path_info, "ĐANG NHẬP FORM...", is_bug=is_bug)

    # Gỡ thuộc tính required của HTML5 để kiểm thử trực tiếp nhánh rẽ validation của hàm checkout() ở Backend
    driver.execute_script("document.querySelectorAll('[required]').forEach(el => el.removeAttribute('required'));")

    inp_receiver = driver.find_element(By.NAME, "receiver")
    inp_phone = driver.find_element(By.NAME, "phone")
    inp_address = driver.find_element(By.NAME, "address")

    for el, val in [(inp_receiver, receiver), (inp_phone, phone), (inp_address, address)]:
        driver.execute_script("arguments[0].style.border = '2px solid #2563eb'; arguments[0].style.backgroundColor = '#eff6ff';", el)
        el.clear()
        if val:
            el.send_keys(val)

    time.sleep(STEP_DELAY)

    submit_btn = driver.find_element(By.CSS_SELECTOR, "form button[type='submit']")
    driver.execute_script("arguments[0].style.outline = '4px solid #f59e0b';", submit_btn)
    submit_btn.click()

    badge = "PHÁT HIỆN BUG!" if is_bug else "PASSED"
    show_test_banner(driver, tc_id, title, path_info, badge, is_bug=is_bug)
    time.sleep(STEP_DELAY)


# ==============================================================================
# NHÓM 1: CÁC TEST CASE KIỂM THỬ ĐƯỜNG CƠ BẢN (P1 ĐẾN P6) VÀ GIÁ TRỊ BIÊN
# ==============================================================================

def test_tc01_cart_empty_redirect_to_cart(browser, live_server, isolated_db):
    """TC ID: TC01 - Đường cơ bản P1 (Giỏ hàng rỗng -> Chuyển hướng về /cart)."""
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {}})
    browser.get(f"{live_server}/checkout")
    show_test_banner(browser, "TC01", "Giỏ hàng rỗng khi vào /checkout -> Redirect về /cart", "P1 (Nút 2 Đúng -> Nút 3)", "PASSED")
    time.sleep(STEP_DELAY)

    assert browser.current_url.endswith("/cart")
    assert "Giỏ hàng đang trống." in browser.page_source


def test_tc02_get_checkout_page_with_items(browser, live_server, isolated_db):
    """TC ID: TC02 - Đường cơ bản P2 (Xem trang thanh toán GET khi giỏ có hoa)."""
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {"1": 2}})
    browser.get(f"{live_server}/checkout")
    show_test_banner(browser, "TC02", "Xem trang thanh toán GET khi giỏ có 2 bó Hoa hồng đỏ", "P2 (Nút 2 Sai -> Nút 4 Sai -> Nút 10)", "PASSED")
    time.sleep(STEP_DELAY)

    assert browser.current_url.endswith("/checkout")
    assert "Hoa hồng đỏ" in browser.page_source
    assert "700.000" in browser.page_source


def test_tc03_post_empty_receiver_shows_error(browser, live_server, isolated_db):
    """TC ID: TC03 - Đường cơ bản P3 (POST để trống tên người nhận)."""
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {"1": 1}})
    browser.get(f"{live_server}/checkout")
    fill_and_submit_checkout(
        browser, "TC03", "POST để trống tên người nhận (receiver = '')",
        "P3 (Nút 6 Đúng -> Nút 9)", "", "0912345678", "Số 1 Đại Cồ Việt, Hà Nội"
    )

    assert "Vui lòng điền đầy đủ thông tin nhận hàng." in browser.page_source


def test_tc04_post_receiver_whitespace_only_shows_error(browser, live_server, isolated_db):
    """TC ID: TC04 - Đường cơ bản P3 biên (POST tên người nhận chỉ chứa khoảng trắng)."""
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {"1": 1}})
    browser.get(f"{live_server}/checkout")
    fill_and_submit_checkout(
        browser, "TC04", "Biên: Tên người nhận chỉ chứa khoảng trắng ('   ')",
        "P3 (Nút 6 Đúng -> Nút 9)", "   ", "0912345678", "Số 1 Đại Cồ Việt, Hà Nội"
    )

    assert "Vui lòng điền đầy đủ thông tin nhận hàng." in browser.page_source


def test_tc05_post_empty_phone_shows_error(browser, live_server, isolated_db):
    """TC ID: TC05 - Đường cơ bản P4 (POST để trống số điện thoại)."""
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {"1": 1}})
    browser.get(f"{live_server}/checkout")
    fill_and_submit_checkout(
        browser, "TC05", "POST có tên nhưng để trống số điện thoại (phone = '')",
        "P4 (Nút 6 Sai -> Nút 7 Đúng -> Nút 9)", "Nguyễn Văn A", "", "Số 1 Đại Cồ Việt, Hà Nội"
    )

    assert "Vui lòng điền đầy đủ thông tin nhận hàng." in browser.page_source


def test_tc06_post_phone_whitespace_only_shows_error(browser, live_server, isolated_db):
    """TC ID: TC06 - Đường cơ bản P4 biên (POST số điện thoại chỉ chứa khoảng trắng)."""
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {"1": 1}})
    browser.get(f"{live_server}/checkout")
    fill_and_submit_checkout(
        browser, "TC06", "Biên: Số điện thoại chỉ chứa khoảng trắng ('    ')",
        "P4 (Nút 7 Đúng -> Nút 9)", "Nguyễn Văn A", "    ", "Số 1 Đại Cồ Việt, Hà Nội"
    )

    assert "Vui lòng điền đầy đủ thông tin nhận hàng." in browser.page_source


def test_tc07_post_empty_address_shows_error(browser, live_server, isolated_db):
    """TC ID: TC07 - Đường cơ bản P5 (POST để trống địa chỉ nhận hoa)."""
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {"1": 1}})
    browser.get(f"{live_server}/checkout")
    fill_and_submit_checkout(
        browser, "TC07", "POST có tên & SĐT nhưng để trống địa chỉ (address = '')",
        "P5 (Nút 6, 7 Sai -> Nút 8 Đúng -> Nút 9)", "Nguyễn Văn A", "0912345678", ""
    )

    assert "Vui lòng điền đầy đủ thông tin nhận hàng." in browser.page_source


def test_tc08_post_valid_checkout_success(browser, live_server, isolated_db):
    """TC ID: TC08 - Đường cơ bản P6 (POST đặt hàng hợp lệ thành công)."""
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {"1": 2}})
    browser.get(f"{live_server}/checkout")
    fill_and_submit_checkout(
        browser, "TC08", "POST đặt hàng hợp lệ thành công -> Chuyển sang /orders",
        "P6 (Nút 6, 7, 8 Sai -> Nút 11)", "Nguyễn Văn A", "0987654321", "123 Đường Láng, Hà Nội"
    )

    assert browser.current_url.endswith("/orders")
    assert "Đặt hàng thành công!" in browser.page_source
    assert "700.000" in browser.page_source


def test_tc09_post_single_char_boundary_success(browser, live_server, isolated_db):
    """TC ID: TC09 - Đường cơ bản P6 biên (Chuỗi độ dài biên 1 ký tự sau strip)."""
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {"1": 1}})
    browser.get(f"{live_server}/checkout")
    fill_and_submit_checkout(
        browser, "TC09", "Biên: Chuỗi 1 ký tự hợp lệ sau khi strip (' B ', ' 9 ', ' X ')",
        "P6 (Nút 6, 7, 8 Sai -> Nút 11)", " B ", " 9 ", " X "
    )

    assert browser.current_url.endswith("/orders")
    assert "Đặt hàng thành công!" in browser.page_source


def test_tc10_post_multiple_items_success(browser, live_server, isolated_db):
    """TC ID: TC10 - Đường cơ bản P6 mở rộng (Giỏ hàng nhiều loại hoa)."""
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {"1": 1, "2": 3}})
    browser.get(f"{live_server}/checkout")
    fill_and_submit_checkout(
        browser, "TC10", "Đặt hàng giỏ nhiều loại hoa (Tổng 1.190.000 đ)",
        "P6 (Nút 6, 7, 8 Sai -> Nút 11)", "Trần Thị B", "0901234567", "456 Cầu Giấy, Hà Nội"
    )

    assert browser.current_url.endswith("/orders")
    assert "1.190.000" in browser.page_source


# ==============================================================================
# NHÓM 2: CÁC TEST CASE SĂN LỖI TRỰC QUAN TRÊN TRÌNH DUYỆT (TC11 -> TC16)
# ==============================================================================

@pytest.mark.bug_hunting
def test_tc11_bug_phone_contains_letters(browser, live_server, isolated_db):
    """TC ID: TC11 (BUG-01) - Săn lỗi: Nhập SĐT chứa chữ cái vẫn đặt hàng thành công."""
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {"1": 1}})
    browser.get(f"{live_server}/checkout")
    fill_and_submit_checkout(
        browser, "TC11 (BUG-01)", "SĂN LỖI: Nhập SĐT bằng chữ 'so_dien_thoai_sai' vẫn tạo đơn!",
        "P6 (Thiếu validation SĐT)", "Lê Văn C", "so_dien_thoai_sai", "Hà Nội", is_bug=True
    )

    assert browser.current_url.endswith("/checkout"), (
        "LỖI PHÁT HIỆN (BUG-01): Hệ thống không chặn SĐT chứa chữ cái ('so_dien_thoai_sai'), vẫn chuyển hướng tạo đơn thành công!"
    )


@pytest.mark.bug_hunting
def test_tc12_bug_phone_too_short(browser, live_server, isolated_db):
    """TC ID: TC12 (BUG-02) - Săn lỗi: Nhập SĐT quá ngắn ('123') vẫn đặt hàng thành công."""
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {"1": 1}})
    browser.get(f"{live_server}/checkout")
    fill_and_submit_checkout(
        browser, "TC12 (BUG-02)", "SĂN LỖI: Nhập SĐT chỉ 3 chữ số ('123') vẫn tạo đơn!",
        "P6 (Thiếu kiểm tra độ dài SĐT)", "Lê Văn C", "123", "Hà Nội", is_bug=True
    )

    assert browser.current_url.endswith("/checkout"), (
        "LỖI PHÁT HIỆN (BUG-02): Hệ thống cho phép đặt hàng với số điện thoại chỉ có 3 chữ số ('123')!"
    )


@pytest.mark.bug_hunting
def test_tc13_bug_negative_cart_quantity(browser, live_server, isolated_db):
    """TC ID: TC13 (BUG-03) - Săn lỗi nghiêm trọng: Giỏ hàng số lượng âm tạo đơn hàng âm tiền (-700.000 đ)."""
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {"1": -2}})
    browser.get(f"{live_server}/checkout")
    fill_and_submit_checkout(
        browser, "TC13 (BUG-03)", "SĂN LỖI NGHIÊM TRỌNG: Giỏ hàng số lượng âm (-2) -> Tổng tiền -700.000 đ!",
        "P6 (Thiếu kiểm tra quantity > 0)", "Kẻ Gian", "0912345678", "Hà Nội", is_bug=True
    )

    conn = sqlite3.connect(isolated_db)
    conn.row_factory = sqlite3.Row
    order = conn.execute("SELECT * FROM orders WHERE receiver = 'Kẻ Gian'").fetchone()
    conn.close()
    assert order is None, (
        f"LỖI NGHIÊM TRỌNG (BUG-03): Đơn hàng được tạo với tổng tiền âm: {order['total'] if order else 0} đ"
    )


@pytest.mark.bug_hunting
def test_tc14_bug_zero_cart_quantity(browser, live_server, isolated_db):
    """TC ID: TC14 (BUG-04) - Săn lỗi: Giỏ hàng số lượng 0 tạo đơn 0 đồng."""
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {"1": 0}})
    browser.get(f"{live_server}/checkout")
    fill_and_submit_checkout(
        browser, "TC14 (BUG-04)", "SĂN LỖI: Giỏ hàng số lượng 0 -> Tạo đơn hàng Tổng tiền 0 đ!",
        "P6 (Thiếu kiểm tra quantity > 0)", "Khách Test", "0912345678", "Hà Nội", is_bug=True
    )

    conn = sqlite3.connect(isolated_db)
    order = conn.execute("SELECT * FROM orders WHERE total = 0").fetchone()
    conn.close()
    assert order is None, "LỖI PHÁT HIỆN (BUG-04): Hệ thống cho phép tạo đơn hàng 0 sản phẩm, tổng tiền 0 đồng!"


@pytest.mark.bug_hunting
def test_tc15_bug_stored_xss_in_receiver(browser, live_server, isolated_db):
    """TC ID: TC15 (BUG-05) - Săn lỗ hổng bảo mật: Stored XSS lưu thẳng thẻ <script> vào CSDL."""
    xss_payload = "<script>alert('XSS')</script>"
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {"1": 1}})
    browser.get(f"{live_server}/checkout")
    fill_and_submit_checkout(
        browser, "TC15 (BUG-05)", "SĂN LỖ HỔNG XSS: Lưu mã độc <script>alert('XSS')</script> vào DB!",
        "P6 (Thiếu sanitize HTML)", xss_payload, "0912345678", "Hà Nội", is_bug=True
    )

    conn = sqlite3.connect(isolated_db)
    conn.row_factory = sqlite3.Row
    order = conn.execute("SELECT * FROM orders WHERE phone = '0912345678'").fetchone()
    conn.close()
    assert order is not None
    assert "<script>" not in order["receiver"], (
        "LỖ HỔNG BẢO MẬT (BUG-05): Hệ thống lưu nguyên văn mã XSS vào CSDL!"
    )


@pytest.mark.bug_hunting
def test_tc16_bug_orphan_order_invalid_user(browser, live_server, isolated_db):
    """TC ID: TC16 (BUG-06) - Săn lỗi toàn vẹn CSDL: Tạo đơn hàng mồ côi cho user_id = 999999."""
    set_flask_session(browser, live_server, {"user_id": 999999, "username": "User Không Tồn Tại", "cart": {"1": 1}})
    browser.get(f"{live_server}/checkout")
    fill_and_submit_checkout(
        browser, "TC16 (BUG-06)", "SĂN LỖI KHÓA NGOẠI: Tạo đơn mồ côi cho user_id = 999999!",
        "P6 (Thiếu kiểm tra khóa ngoại user_id)", "Khách Mồ Côi", "0912345678", "Hà Nội", is_bug=True
    )

    conn = sqlite3.connect(isolated_db)
    order = conn.execute("SELECT * FROM orders WHERE user_id = 999999").fetchone()
    conn.close()
    assert order is None, "LỖI TOÀN VẸN CSDL (BUG-06): Tạo đơn hàng cho user_id không tồn tại trong bảng users!"


# ==============================================================================
# NHÓM 3: TEST CASE BỔ SUNG PHỦ NHÁNH PHỤ THUỘC TRỰC TIẾP (TC17 -> TC18)
# ==============================================================================

def test_tc17_unauthenticated_access_redirect_to_login(browser, live_server, isolated_db):
    """TC ID: TC17 - Truy cập /checkout khi chưa đăng nhập -> Redirect về /login."""
    browser.delete_all_cookies()
    browser.get(f"{live_server}/checkout")
    show_test_banner(
        browser, "TC17", "Truy cập /checkout khi chưa đăng nhập -> Redirect về /login",
        "@login_required (dòng 127 -> 128 Đúng)", "PASSED"
    )
    time.sleep(STEP_DELAY)

    assert browser.current_url.endswith("/login")
    assert "Vui lòng đăng nhập để tiếp tục." in browser.page_source


def test_tc18_cart_with_nonexistent_product_id_redirect_to_cart(browser, live_server, isolated_db):
    """TC ID: TC18 - Giỏ hàng chứa ID sản phẩm không tồn tại ('9999') -> Redirect về /cart."""
    set_flask_session(browser, live_server, {"user_id": 1, "username": "Nguyễn Văn Test", "cart": {"9999": 2}})
    browser.get(f"{live_server}/checkout")
    show_test_banner(
        browser, "TC18", "Giỏ hàng chứa ID sản phẩm 9999 không có trong DB -> Redirect về /cart",
        "get_cart_items (118 -> 116 Sai) + P1", "PASSED"
    )
    time.sleep(STEP_DELAY)

    assert browser.current_url.endswith("/cart")
    assert "Giỏ hàng đang trống." in browser.page_source

