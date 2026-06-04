# Dữ liệu ban đầu
product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20, "sold": 5},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 8, "sold": 3},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 3, "sold": 7}
]

def get_status(qty):
    if qty == 0: return "Hết hàng"
    if qty <= 5: return "Sắp hết hàng"
    return "Còn hàng"

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    
    choice = input("Lựa chọn của bạn: ")

    if choice == '1':
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for i, p in enumerate(product_list, 1):
                print(f"{i}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Tồn kho: {p['quantity']} | Đã bán: {p['sold']} | Trạng thái: {get_status(p['quantity'])}")

    elif choice == '2':
        pid = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        product = next((p for p in product_list if p['product_id'] == pid), None)
        if not product:
            print("Không tìm thấy sản phẩm cần bán!")
        else:
            try:
                qty = int(input("Nhập số lượng khách mua: "))
                if qty <= 0: raise ValueError
                if qty > product['quantity']:
                    print("Số lượng trong kho không đủ để bán!")
                else:
                    product['quantity'] -= qty
                    product['sold'] += qty
                    print(f"Thanh toán thành công! Tổng tiền: {qty * product['price']}")
            except ValueError:
                print("Số lượng mua không hợp lệ!")

    elif choice == '3':
        pid = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        product = next((p for p in product_list if p['product_id'] == pid), None)
        if not product:
            print("Không tìm thấy sản phẩm cần nhập kho!")
        else:
            try:
                qty = int(input("Nhập số lượng nhập thêm: "))
                if qty <= 0: raise ValueError
                product['quantity'] += qty
                print("Nhập hàng thành công!")
            except ValueError:
                print("Số lượng nhập kho không hợp lệ!")

    elif choice == '4':
        if all(p['sold'] == 0 for p in product_list):
            print("Chưa có doanh thu phát sinh.")
        else:
            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            total_rev = 0
            best_seller = product_list[0]
            for i, p in enumerate(product_list, 1):
                rev = p['price'] * p['sold']
                total_rev += rev
                print(f"{i}. {p['product_name']} | Đã bán: {p['sold']} | Doanh thu: {rev}")
                if p['sold'] > best_seller['sold']: best_seller = p
            print(f"\nTổng doanh thu: {total_rev}")
            print(f"Sản phẩm bán chạy nhất: {best_seller['product_name']}")

    elif choice == '5':
        print("Thoát chương trình.")
        break
    else:
        print("\"Lựa chọn không hợp lệ\", vui lòng nhập lại!")