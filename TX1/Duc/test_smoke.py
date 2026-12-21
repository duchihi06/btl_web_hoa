# -*- coding: utf-8 -*-
"""
Smoke test: Kiểm tra môi trường kiểm thử pytest và khả năng import hàm checkout từ app.py
"""
from app import checkout, app


def test_smoke_import_checkout():
    """Kiểm tra có thể import hàm checkout và hàm là một callable object."""
    assert checkout is not None
    assert callable(checkout)


def test_smoke_app_instance():
    """Kiểm tra đối tượng Flask app tồn tại và có endpoint checkout."""
    assert app is not None
    endpoint_func = app.view_functions.get("checkout")
    assert endpoint_func is not None

