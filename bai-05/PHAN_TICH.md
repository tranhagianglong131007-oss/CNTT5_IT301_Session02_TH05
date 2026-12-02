# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | danh sách lượt quẹt  |in ra ds lượt quẹt gần nhất | không tìm thấy lượt quẹt hoặc None |
| 2 |  mã thẻ (str), giờ quẹt  | thêm thành công | sai dữ liệu nhập vào |
| 3 (2 tra cứu) | danh sách lượt quẹt, chọn menu (str) | in ra thành công  | không thành công hoặc sai dữ liệu nhập |
| 4 | không nhập | in ra bảng đo | |
| Menu chính, menu phụ | chọn số nhập các chức năng | in ra menu chức năng | |

## 2. Luồng chương trình
Khởi tạo: Gọi make_logs() tạo bản sao 8 lượt quẹt mẫu (logs).
Vòng lặp menu chính (while True):
Hiển thị menu 5 chức năng và đọc choice.

"1" (Xem lượt gần nhất): Đọc k, kiểm tra số nguyên dương; nếu sai thì in Lỗi: thông báo., ngược lại in tối đa k lượt mới nhất trước theo thứ tự từ cuối lên.

"2" (Ghi lượt mới): Đọc mã thẻ và giờ HH:MM, kiểm tra định dạng mã thẻ, giờ hợp lệ và không sớm hơn lượt cuối cùng rồi thêm vào cuối logs; nếu có ValueError thì in Lỗi: thông báo. và giữ nguyên nhật ký.

"3" (Tra cứu): Đọc sub_choice; chọn 1 thì nhập mã thẻ và đếm số lượt của thẻ đó; chọn 2 thì tìm khung giờ 00-23 có nhiều lượt nhất (bằng nhau lấy giờ sớm hơn); sai sub_choice thì in Lựa chọn không hợp lệ..

"4" (Đo hiệu năng): Gọi hàm benchmark() dùng timeit đo thời gian của hai thao tác tra cứu trên make_big_logs với n = 20000, 40000, 80000 và in bảng kết quả kèm tỉ lệ tăng.

"5" (Thoát): In Đã lưu nhật ký. Tạm biệt! và dừng vòng lặp.

## 3. Big-O

| Thao tác | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| | | | |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo:

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---|---|---|
| 20.000 | | |
| 40.000 | | |
| 80.000 | | |

Nhận xét:
