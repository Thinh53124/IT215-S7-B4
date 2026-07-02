"""
Phần 1: Phân tích và thiết kế giải pháp

1. Phân tích bài toán

- Input API:
    order_id: int

- Output khi thành công:
    - Trả về thông tin thanh toán của đơn hàng.
    - HTTP Status Code 200 OK.
    - Bao gồm:
        + payment_status
        + method

- Output khi thất bại:
    - HTTP 404 Not Found nếu order_id không tồn tại.
    - Không trả về stack trace khi có lỗi hệ thống.

2. Đề xuất giải pháp

Giải pháp 1 (List):
- Lưu dữ liệu trong list.
- Duyệt tuần tự từng phần tử để tìm order_id.

Giải pháp 2 (Dict):
- Chuyển dữ liệu sang dictionary với key là order_id.
- Truy xuất trực tiếp theo key, không cần loop.

Phần 2: So sánh & lựa chọn giải pháp

| Tiêu chí | Giải pháp 1: Duyệt List | Giải pháp 2: Dùng Dict |
|----------|--------------------------|--------------------------|
| Tốc độ tìm kiếm | O(n), chậm khi dữ liệu lớn | O(1), rất nhanh |
| Bộ nhớ tiêu hao | Thấp | Cao hơn một chút |
| Độ dễ hiểu | Dễ | Trung bình |
| Khả năng bảo trì | Khó mở rộng khi data lớn | Dễ mở rộng |
| Bối cảnh phù hợp | Dữ liệu nhỏ | Hệ thống lớn, traffic cao |

Kết luận lựa chọn:
- Chọn Dict vì tối ưu tốc độ truy vấn O(1), phù hợp hệ thống có hàng vạn đơn hàng/ngày.
"""
from fastapi import FastAPI, HTTPException, status

app = FastAPI()

# Dữ liệu ban đầu dạng List
orders_list = [
    {"id": 1, "code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    {"id": 2, "code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
]

# Chuyển sang Dict để tối ưu truy vấn
orders_dict = {}

for o in orders_list:
    orders_dict[o["id"]] = o


@app.get("/orders/{order_id}/payment")
def get_payment(order_id: int):
    try:
        order = orders_dict.get(order_id)

        if order is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Order not found"
            )

        return {
            "message": "Get payment success",
            "data": {
                "payment_status": order["payment_status"],
                "method": order["method"]
            }
        }

    except HTTPException:
        raise

    except Exception:
        return {
            "message": "Internal server error",
            "detail": "Something went wrong. Please try again later."
        }