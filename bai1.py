from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {
        "message": "Không tìm thấy sản phẩm"
    }
# LỖI:
# "/products/product_id" là đường dẫn cố định (static route),
# FastAPI sẽ hiểu "product_id" là một chuỗi, không phải biến.
# Vì vậy khi gọi GET /products/1 sẽ không khớp route và trả về 404 Not Found.

# CÁCH SỬA:
# Khai báo Path Parameter bằng dấu {}:
# @app.get("/products/{product_id}")
# Tên trong {} phải trùng với tên tham số của hàm (product_id).
# Khi đó FastAPI sẽ nhận giá trị từ URL và truyền vào hàm.