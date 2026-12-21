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
import sys
import sqlite3
import pytest

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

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

