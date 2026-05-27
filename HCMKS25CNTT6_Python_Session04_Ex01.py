# cho phép người dùng tổng tiền ban đầu của hóa đơn (số  nguyên)
first_invoice = int(input("Nhập vào tổng tiền hóa đơn ban đầu: "))

# Nếu hóa đơn từ 500,000 VND trở lên: Giảm 10% trên tổng số tiền.
if(first_invoice >= 500000):
    total_invoice = first_invoice * 0.9

print(" --- HÓA ĐƠN THANH TOÁN RIKKEI STORE")
print("Số tiền được giảm giá: ", first_invoice - total_invoice)
print("Tổng tiền khách phải trả:", total_invoice)