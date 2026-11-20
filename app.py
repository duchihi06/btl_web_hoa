# -*- coding: utf-8 -*-
"""
Tiệm Hoa Nhóm 18 - Website bán hoa (Flask + SQLite)
"""
import os
import json
import sqlite3
from datetime import datetime
from functools import wraps

from flask import (Flask, render_template, request, redirect,
                   url_for, session, flash, g, jsonify)
from werkzeug.security import generate_password_hash, check_password_hash

# ==========================================
# 1. CẤU HÌNH CƠ BẢN
# ==========================================
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "shop.db")

app = Flask(__name__)
app.secret_key = "tiem-hoa-nhom-18-khoa-bi-mat"

WM = "https://commons.wikimedia.org/wiki/Special:FilePath/"
SAMPLE_PRODUCTS = [
    ("Hoa hồng đỏ", 350000, "Bó hoa hồng đỏ thắm, biểu tượng của tình yêu nồng nàn.", WM + "Rosa_centifolia_002.JPG?width=600"),
    ("Hoa hướng dương", 280000, "Bó hướng dương rực rỡ, mang đến năng lượng tích cực.", WM + "Sunflowers.jpg?width=600"),
    ("Hoa tulip", 420000, "Tulip nhập khẩu nhiều màu sắc, thanh lịch và sang trọng.", WM + "Tulip_-_floriade_canberra.jpg?width=600"),
    ("Hoa cúc họa mi", 220000, "Cúc họa mi trắng tinh khôi, nhẹ nhàng và trong trẻo.", WM + "Leucanthemum_vulgare_%27Filigran%27_Flower_2200px.jpg?width=600"),
    ("Hoa sen hồng", 300000, "Sen hồng thanh cao, thích hợp làm quà tặng.", WM + "Sacred_lotus_Nelumbo_nucifera.jpg?width=600"),
    ("Hoa oải hương", 260000, "Oải hương tím thơm dịu, giúp thư giãn.", WM + "Lavandula_angustifolia_%27Hidcote%27.jpg?width=600"),
]

# ==========================================
# 2. CƠ SỞ DỮ LIỆU
# ==========================================
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(error):
    db = g.pop("db", None)
    if db is not None:
        db.close()

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            fullname TEXT,
            role TEXT DEFAULT 'customer'
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price INTEGER NOT NULL,
            description TEXT,
            image_url TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            detail TEXT NOT NULL,
            total INTEGER NOT NULL,
            receiver TEXT,
            phone TEXT,
            address TEXT,
            created_at TEXT,
            status TEXT DEFAULT 'Chờ xử lý'
        )
    """)

    admin = cur.execute("SELECT * FROM users WHERE username='admin'").fetchone()
    if not admin:
        cur.execute("INSERT INTO users (username, password, fullname, role) VALUES (?, ?, ?, ?)",
                    ('admin', generate_password_hash('123456'), 'Quản trị viên', 'admin'))

    count = cur.execute("SELECT COUNT(*) FROM products").fetchone()[0]
    if count == 0:
        cur.executemany("INSERT INTO products (name, price, description, image_url) VALUES (?, ?, ?, ?)", SAMPLE_PRODUCTS)

    conn.commit()
    conn.close()

# ==========================================
# 3. HÀM HỖ TRỢ & PHÂN QUYỀN
# ==========================================
@app.template_filter("vnd")
def format_vnd(value):
    return "{:,.0f}".format(value).replace(",", ".") + " ₫"

@app.context_processor
def inject_globals():
    cart = session.get("cart", {})
    return {"cart_count": sum(cart.values())}

def get_cart_items():
    cart = session.get("cart", {})
    items = []
    total = 0
    db = get_db()
    for pid, qty in cart.items():
        product = db.execute("SELECT * FROM products WHERE id = ?", (pid,)).fetchone()
        if product:
            subtotal = product["price"] * qty
            items.append({"product": product, "quantity": qty, "subtotal": subtotal})
            total += subtotal
    return items, total

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("Vui lòng đăng nhập để tiếp tục.", "error")
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped

def admin_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("Vui lòng đăng nhập bằng tài khoản Quản trị.", "error")
            return redirect(url_for("login"))
        
        user = get_db().execute("SELECT role FROM users WHERE id = ?", (session["user_id"],)).fetchone()
        if not user or user["role"] != "admin":
            flash("Bạn không có quyền truy cập trang quản trị!", "error")
            return redirect(url_for("index"))
            
        return view(*args, **kwargs)
    return wrapped

# ==========================================
# 4. ROUTE KHÁCH HÀNG (CLIENT)
# ==========================================
@app.route("/")
def index():
    products = get_db().execute("SELECT * FROM products ORDER BY id DESC").fetchall()
    return render_template("index.html", products=products)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        fullname = request.form.get("fullname", "").strip()
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm", "")

        if not username or not password:
            flash("Vui lòng nhập tên đăng nhập và mật khẩu.", "error")
        elif len(password) < 6:
            flash("Mật khẩu phải có ít nhất 6 ký tự.", "error")
        elif password != confirm:
            flash("Mật khẩu nhập lại không khớp.", "error")
        else:
            db = get_db()
            if db.execute("SELECT id FROM users WHERE username = ?", (username,)).fetchone():
                flash("Tên đăng nhập đã tồn tại, hãy chọn tên khác.", "error")
            else:
                db.execute("INSERT INTO users (username, password, fullname) VALUES (?, ?, ?)",
                           (username, generate_password_hash(password), fullname))
                db.commit()
                flash("Đăng ký thành công! Hãy đăng nhập.", "success")
                return redirect(url_for("login"))
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = get_db().execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["id"]
            session["username"] = user["fullname"] or user["username"]
            session["role"] = user["role"]
            flash("Đăng nhập thành công!", "success")
            
            if user["role"] == "admin":
                return redirect(url_for("admin_dashboard"))
            return redirect(url_for("index"))
            
        flash("Sai tên đăng nhập hoặc mật khẩu.", "error")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("Bạn đã đăng xuất.", "success")
    return redirect(url_for("index"))

@app.route("/cart/add/<int:product_id>", methods=["POST"])
def add_to_cart(product_id):
    product = get_db().execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    if product is None:
        flash("Sản phẩm không tồn tại.", "error")
        return redirect(url_for("index"))

    cart = session.get("cart", {})
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1
    session["cart"] = cart
    flash(f"Đã thêm '{product['name']}' vào giỏ hàng.", "success")
    return redirect(request.referrer or url_for("index"))

@app.route("/cart")
def cart():
    items, total = get_cart_items()
    return render_template("cart.html", items=items, total=total)

@app.route("/cart/remove/<int:product_id>", methods=["POST"])
def remove_from_cart(product_id):
    cart = session.get("cart", {})
    cart.pop(str(product_id), None)
    session["cart"] = cart
    session.modified = True
    flash("Đã xóa sản phẩm khỏi giỏ hàng.", "success")
    return redirect(url_for("cart"))

@app.route('/update_cart/<int:product_id>', methods=['POST'])
def update_cart(product_id):
    cart = session.get("cart", {})
    try:
        new_quantity = int(request.form.get('quantity', 1))
        if new_quantity > 0:
            product_id_str = str(product_id)
            if product_id_str in cart:
                cart[product_id_str] = new_quantity
                session["cart"] = cart
                session.modified = True
                flash("Đã cập nhật số lượng hoa!", "success")
            else:
                flash("Không tìm thấy sản phẩm trong giỏ!", "error")
        else:
            flash("Số lượng phải lớn hơn 0!", "error")
    except ValueError:
        flash("Lỗi dữ liệu số lượng!", "error")
    return redirect(url_for('cart'))

@app.route("/checkout", methods=["GET", "POST"])
@login_required
def checkout():
    items, total = get_cart_items()
    if not items:
        flash("Giỏ hàng đang trống.", "error")
        return redirect(url_for("cart"))

    if request.method == "POST":
        receiver = request.form.get("receiver", "").strip()
        phone = request.form.get("phone", "").strip()
        address = request.form.get("address", "").strip()

        if not receiver or not phone or not address:
            flash("Vui lòng điền đầy đủ thông tin nhận hàng.", "error")
        else:
            detail = [{"name": it["product"]["name"], "quantity": it["quantity"], "price": it["product"]["price"]} for it in items]
            db = get_db()
            db.execute(
                "INSERT INTO orders (user_id, detail, total, receiver, phone, address, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (session["user_id"], json.dumps(detail, ensure_ascii=False), total, receiver, phone, address, datetime.now().strftime("%d/%m/%Y %H:%M"))
            )
            db.commit()
            session.pop("cart", None)
            flash("Đặt hàng thành công!", "success")
            return redirect(url_for("orders"))

    return render_template("checkout.html", items=items, total=total)

@app.route("/orders")
@login_required
def orders():
    rows = get_db().execute("SELECT * FROM orders WHERE user_id = ? ORDER BY id DESC", (session["user_id"],)).fetchall()
    order_list = []
    for row in rows:
        order = dict(row)
        order["detail"] = json.loads(row["detail"])
        order_list.append(order)
    return render_template("orders.html", orders=order_list)

@app.route('/cancel_order/<int:order_id>', methods=['POST'])
@login_required
def cancel_order(order_id):
    user_id = session["user_id"]
    db = get_db()
    order = db.execute("SELECT id FROM orders WHERE id = ? AND user_id = ?", (order_id, user_id)).fetchone()
    
    if order:
        db.execute("DELETE FROM orders WHERE id = ?", (order_id,))
        db.commit()
        flash("Đã hủy đơn hàng thành công!", "success")
    else:
        flash("Không tìm thấy đơn hoặc bạn không có quyền hủy!", "error")
        
    return redirect(url_for('orders'))

# ==========================================
# 5. ROUTE QUẢN TRỊ (ADMIN)
# ==========================================
@app.route("/admin")
@admin_required
def admin_dashboard():
    db = get_db()
    orders_count = db.execute("SELECT COUNT(id) FROM orders").fetchone()[0]
    products_count = db.execute("SELECT COUNT(id) FROM products").fetchone()[0]
    revenue = db.execute("SELECT SUM(total) FROM orders WHERE status = 'Đã giao'").fetchone()[0] or 0

    # THÊM MỚI: Truy vấn thống kê nhóm theo trạng thái đơn hàng để vẽ biểu đồ tròn
    status_data = db.execute("SELECT status, COUNT(id) as count FROM orders GROUP BY status").fetchall()
    status_labels = [row['status'] for row in status_data]
    status_counts = [row['count'] for row in status_data]

    return render_template("admin/dashboard.html", 
                           orders_count=orders_count, 
                           products_count=products_count, 
                           revenue=revenue,
                           status_labels=status_labels,
                           status_counts=status_counts)
@app.route("/admin/products")
@admin_required
def admin_products():
    products = get_db().execute("SELECT * FROM products ORDER BY id DESC").fetchall()
    return render_template("admin/products.html", products=products)

@app.route("/admin/products/add", methods=["POST"])
@admin_required
def admin_add_product():
    name = request.form.get("name", "").strip()
    
    # Ép kiểu giá tiền an toàn: Tự xóa dấu chấm hoặc dấu phẩy
    raw_price = request.form.get("price", "0")
    clean_price = raw_price.replace(".", "").replace(",", "")
    
    description = request.form.get("description", "").strip()
    image_url = request.form.get("image_url", "").strip()

    if name and clean_price.isdigit():
        db = get_db()
        db.execute("INSERT INTO products (name, price, description, image_url) VALUES (?, ?, ?, ?)",
                   (name, int(clean_price), description, image_url))
        db.commit()
        flash("Thêm sản phẩm mới thành công!", "success")
    else:
        flash("Tên hoặc giá sản phẩm không hợp lệ.", "error")
        
    return redirect(url_for("admin_products"))

@app.route("/admin/products/edit/<int:product_id>", methods=["GET", "POST"])
@admin_required
def admin_edit_product(product_id):
    db = get_db()
    # Lấy thông tin sản phẩm cũ từ database
    product = db.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    
    if not product:
        flash("Không tìm thấy sản phẩm!", "error")
        return redirect(url_for("admin_products"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        raw_price = request.form.get("price", "0")
        clean_price = raw_price.replace(".", "").replace(",", "")
        description = request.form.get("description", "").strip()
        image_url = request.form.get("image_url", "").strip()

        if name and clean_price.isdigit():
            # Cập nhật dữ liệu mới đè lên dữ liệu cũ
            db.execute(
                "UPDATE products SET name = ?, price = ?, description = ?, image_url = ? WHERE id = ?",
                (name, int(clean_price), description, image_url, product_id)
            )
            db.commit()
            flash("Cập nhật sản phẩm thành công!", "success")
            return redirect(url_for("admin_products"))
        else:
            flash("Tên hoặc giá sản phẩm không hợp lệ.", "error")

    # Mở form sửa và truyền dữ liệu cũ vào form
    return render_template("admin/product_edit.html", product=product)

@app.route("/admin/products/delete/<int:product_id>", methods=["POST"])
@admin_required
def admin_delete_product(product_id):
    db = get_db()
    db.execute("DELETE FROM products WHERE id = ?", (product_id,))
    db.commit()
    flash("Xóa sản phẩm thành công!", "success")
    return redirect(url_for("admin_products"))

@app.route("/admin/orders")
@admin_required
def admin_orders():
    orders = get_db().execute("""
        SELECT orders.*, users.username 
        FROM orders 
        JOIN users ON orders.user_id = users.id 
        ORDER BY orders.id DESC
    """).fetchall()
    return render_template("admin/orders.html", orders=orders)

@app.route("/admin/orders/update/<int:id>", methods=["POST"])
@admin_required
def update_order_status(id):
    new_status = request.form.get("status")
    db = get_db()
    db.execute("UPDATE orders SET status = ? WHERE id = ?", (new_status, id))
    db.commit()
    flash(f"Đã cập nhật đơn hàng thành {new_status}", "success")
    return redirect(url_for("admin_orders"))

# ==========================================================
# BỔ SUNG RESTFUL API PHỤC VỤ KIỂM THỬ TX2 (NHÓM 18)
# ==========================================================

# 1. API Lấy danh sách hoa & Tìm kiếm (GET /api/products)
@app.route("/api/products", methods=["GET"])
def api_get_products():
    keyword = request.args.get("q", "").strip()
    db = get_db()
    if keyword:
        products = db.execute(
            "SELECT * FROM products WHERE name LIKE ?", (f"%{keyword}%",)
        ).fetchall()
    else:
        products = db.execute("SELECT * FROM products").fetchall()
    return jsonify({
        "status": "success",
        "count": len(products),
        "data": [dict(row) for row in products]
    }), 200


# 2. API Xem chi tiết 1 sản phẩm hoa (GET /api/products/<id>)
@app.route("/api/products/<int:product_id>", methods=["GET"])
def api_get_product_detail(product_id):
    db = get_db()
    product = db.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    if not product:
        return jsonify({"status": "error", "message": "Không tìm thấy sản phẩm hoa"}), 404
    return jsonify({"status": "success", "data": dict(product)}), 200


# 3. API Đăng nhập xác thực (POST /api/login)
@app.route("/api/login", methods=["POST"])
def api_login():
    data = request.get_json(silent=True) or {}
    username = str(data.get("username") or "").strip()
    password = str(data.get("password") or "").strip()
    if not username or not password:
        return jsonify({"status": "error", "message": "Vui lòng nhập đầy đủ username và password"}), 400

    db = get_db()
    user = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
    if user and check_password_hash(user["password"], password):
        session["user_id"] = user["id"]
        session["username"] = user["username"]
        session["role"] = user["role"] if "role" in user.keys() else "customer"
        return jsonify({
            "status": "success",
            "message": "Đăng nhập thành công",
            "user": {
                "id": user["id"],
                "username": user["username"],
                "role": session["role"]
            }
        }), 200
    return jsonify({"status": "error", "message": "Sai tên đăng nhập hoặc mật khẩu"}), 401


# 4. API Tạo đơn đặt hoa mới (POST /api/orders)
@app.route("/api/orders", methods=["POST"])
def api_create_order():
    if "user_id" not in session:
        return jsonify({"status": "error", "message": "Chưa đăng nhập (Unauthorized)"}), 401

    data = request.get_json(silent=True) or {}
    receiver = str(data.get("receiver") or "").strip()
    phone = str(data.get("phone") or "").strip()
    address = str(data.get("address") or "").strip()
    items = data.get("items", [])  # Danh sách [{"product_id": 1, "quantity": 2}]

    if not receiver or not phone or not address or not isinstance(items, list) or not items:
        return jsonify({"status": "error", "message": "Thiếu thông tin người nhận hoặc danh sách sản phẩm"}), 400

    if not phone.isdigit() or not (9 <= len(phone) <= 11):
        return jsonify({"status": "error", "message": "Số điện thoại không hợp lệ (phải từ 9-11 chữ số)"}), 400

    db = get_db()
    total = 0
    order_details = []
    for item in items:
        if not isinstance(item, dict):
            return jsonify({"status": "error", "message": "Dữ liệu sản phẩm không hợp lệ"}), 400
        pid = item.get("product_id")
        qty = item.get("quantity", 0)
        if not isinstance(qty, int) or isinstance(qty, bool) or qty <= 0:
            return jsonify({"status": "error", "message": "Số lượng sản phẩm phải là số nguyên dương"}), 400
        prod = db.execute("SELECT * FROM products WHERE id = ?", (pid,)).fetchone()
        if not prod:
            return jsonify({"status": "error", "message": f"Sản phẩm ID {pid} không tồn tại"}), 404
        subtotal = prod["price"] * qty
        total += subtotal
        order_details.append({
            "id": pid,
            "name": prod["name"],
            "price": prod["price"],
            "qty": qty,
            "quantity": qty
        })

    cur = db.execute(
        "INSERT INTO orders (user_id, detail, total, receiver, phone, address, created_at, status) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (session["user_id"], json.dumps(order_details, ensure_ascii=False), total, receiver, phone, address, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "Chờ xử lý")
    )
    db.commit()
    return jsonify({
        "status": "success",
        "message": "Đặt hàng thành công",
        "order_id": cur.lastrowid,
        "total": total
    }), 201


# 5. API Admin thêm sản phẩm hoa mới (POST /api/admin/products)
@app.route("/api/admin/products", methods=["POST"])
def api_admin_add_product():
    if "user_id" not in session:
        return jsonify({"status": "error", "message": "Chưa đăng nhập"}), 401
    if session.get("role") != "admin":
        return jsonify({"status": "error", "message": "Không có quyền Admin (Forbidden)"}), 403

    data = request.get_json(silent=True) or {}
    name = str(data.get("name") or "").strip()
    price = data.get("price")
    description = str(data.get("description") or "").strip()
    image_url = str(data.get("image_url") or "/static/placeholder.svg").strip()

    if not name or price is None or not isinstance(price, (int, float)) or isinstance(price, bool) or price <= 0:
        return jsonify({"status": "error", "message": "Tên hoa không được trống và giá bán phải lớn hơn 0"}), 400

    db = get_db()
    cur = db.execute(
        "INSERT INTO products (name, price, description, image_url) VALUES (?, ?, ?, ?)",
        (name, int(price), description, image_url)
    )
    db.commit()
    return jsonify({
        "status": "success",
        "message": "Thêm sản phẩm thành công",
        "product_id": cur.lastrowid
    }), 201


# 6. API Admin cập nhật trạng thái đơn hàng / Xóa đơn (PUT, DELETE /api/admin/orders/<id>)
@app.route("/api/admin/orders/<int:order_id>", methods=["PUT", "DELETE"])
def api_admin_manage_order(order_id):
    if "user_id" not in session:
        return jsonify({"status": "error", "message": "Chưa đăng nhập"}), 401
    if session.get("role") != "admin":
        return jsonify({"status": "error", "message": "Không có quyền Admin (Forbidden)"}), 403

    db = get_db()
    order = db.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    if not order:
        return jsonify({"status": "error", "message": "Đơn hàng không tồn tại"}), 404

    if request.method == "DELETE":
        db.execute("DELETE FROM orders WHERE id = ?", (order_id,))
        db.commit()
        return jsonify({"status": "success", "message": f"Đã xóa đơn hàng #{order_id}"}), 200

    data = request.get_json(silent=True) or {}
    new_status = str(data.get("status") or "").strip()
    valid_statuses = ["Chờ xử lý", "Đang giao", "Đã giao", "Đã hủy"]
    if new_status not in valid_statuses:
        return jsonify({"status": "error", "message": "Trạng thái đơn hàng không hợp lệ"}), 400

    db.execute("UPDATE orders SET status = ? WHERE id = ?", (new_status, order_id))
    db.commit()
    return jsonify({
        "status": "success",
        "message": "Cập nhật trạng thái thành công",
        "new_status": new_status
    }), 200


if __name__ == "__main__":
    init_db()
    app.run(debug=True)