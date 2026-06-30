from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]

class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int

@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    for item in products:
        if item["code"] == product.code:
            raise HTTPException(
                status_code=400,
                detail="Product code already exists"
            )
    new_product = {
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }
    products.append(new_product)
    return {
        "message": "Create product successfully",
        "data": new_product
    }



#test code
# {
#   "code": "SP001",
#   "name": "Laptop Dell New",
#   "price": 16000000,
#   "stock": 5
# }
# {
#   "code": "SP002",
#   "name": "Mouse Logitech New",
#   "price": 400000,
#   "stock": 20
# }


#Lỗi của code cũ là API thêm sản phẩm mới ngay mà không kiểm tra code đã tồn tại hay chưa.