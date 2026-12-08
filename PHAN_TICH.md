# PHÂN TÍCH VÀ THIẾT KẾ: PHARMAСITY ORDER CLEANUP CLI

## 1. Input / Output

| Chức năng | Input | Output | Trường hợp lỗi |
|---|---|---|---|
| Xem danh sách | Danh sách orders | In từng đơn và tổng số đơn | Danh sách rỗng: "Chưa có đơn nào." |
| Nhận đơn | Mã đơn, số tiền | Thêm đơn mới trạng thái MOI | Mã sai: "Mã đơn phải có dạng PC và 4 chữ số". Tiền sai: "Số tiền phải là số nguyên dương". |
| Hủy đơn | Mã đơn | Chuyển tất cả đơn cùng mã đang MOI thành HUY | Không có đơn chờ: "Không có đơn <MÃ> đang chờ". |
| Bỏ đơn hủy | Danh sách orders | Xóa đơn HUY, in số đơn đã bỏ và số đơn còn lại | Danh sách rỗng hoặc không có đơn HUY: trả về 0. |
| Gộp đơn trùng | Danh sách orders | Giữ đơn đầu tiên trong mỗi nhóm trùng liền nhau | Danh sách rỗng: trả về 0. Không gộp các đơn không liền nhau. |
| Đảo thứ tự | Danh sách orders | Đảo danh sách tại chỗ | Danh sách rỗng hoặc một đơn: giữ nguyên. |
| Thoát | Lựa chọn 5 | "Đã chốt danh sách đơn. Tạm biệt!" | Không có. |

Các trường hợp nhập sai:
- Mã đơn được loại bỏ khoảng trắng ở đầu và cuối, chuyển thành chữ hoa trước khi kiểm tra.
- Mã hợp lệ phải có dạng PC và theo sau là đúng 4 chữ số.
- Số tiền phải là số nguyên dương.
- Hủy đơn không tồn tại hoặc đã hủy phải báo lỗi.
- Menu chính nhập sai: "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
- Menu phụ nhập sai: "Lựa chọn không hợp lệ."
- Mọi lỗi dữ liệu được bắt và thông báo, chương trình tiếp tục chạy.

## 2. Luồng chương trình

Bước 1: Khởi tạo danh sách đơn bằng hàm make_orders().

Bước 2: Hiển thị menu chính và nhận lựa chọn.

Bước 3: Xử lý theo lựa chọn:
- Chọn 1: Hiển thị danh sách đơn và tổng số đơn.
- Chọn 2: Nhập mã đơn và số tiền, kiểm tra dữ liệu rồi thêm đơn mới.
- Chọn 3: Nhập mã đơn, chuyển các đơn đang MOI thành HUY.
- Chọn 4: Hiển thị menu phụ để chọn thao tác dọn danh sách.
  - Chọn 1: Gọi drop_cancelled().
  - Chọn 2: Gọi merge_duplicates().
  - Chọn 3: Gọi reverse_in_place().
- Chọn 5: In thông báo kết thúc và dừng chương trình.

Bước 4: Nếu dữ liệu nhập không hợp lệ, bắt lỗi và in thông báo tương ứng, sau đó quay lại menu chính.

Bước 5: Tiếp tục cho đến khi người dùng chọn thoát.

## 3. Chạy tay thuật toán compact

Danh sách ban đầu có 9 đơn:

[PC1001(MOI), PC1002(HUY), PC1003(MOI), PC1003(MOI), PC1004(HUY), PC1005(MOI), PC1005(MOI), PC1005(MOI), PC1006(MOI)]

Thuật toán sử dụng hai chỉ số:
- read_index: duyệt từng phần tử trong danh sách.
- write_index: vị trí ghi đơn MOI tiếp theo.

Khi gặp đơn MOI, gán đơn đó vào vị trí write_index rồi tăng write_index. Khi gặp đơn HUY, bỏ qua.

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| 0 | 0 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 0 |
| 1 | 1 | Không thay đổi | 0 |
| 2 | 1 | PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 1 |
| 3 | 2 | PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 2 |
| 4 | 3 | Không thay đổi | 2 |
| 5 | 3 | PC1001, PC1003, PC1003, PC1005, PC1004, PC1005, PC1005, PC1005, PC1006 | 3 |
| 6 | 4 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1005, PC1005, PC1006 | 4 |
| 7 | 5 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1005, PC1005, PC1006 | 5 |
| 8 | 6 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1005, PC1006 | 6 |

Kết quả:
- Có 7 đơn MOI được dồn lên đầu.
- Có 2 đơn HUY nằm ở cuối.
- Số lần gán phần tử vào list là 6.
- Danh sách giữ nguyên độ dài 9.
- Thuật toán chỉ duyệt danh sách một lần.

## 4. So sánh remove trong vòng lặp và dồn tại chỗ

| Cách thực hiện | Số phần tử bị dịch | Độ phức tạp |
|---|---|---|
| Dùng remove trong vòng lặp | Mỗi lần xóa phải dịch các phần tử phía sau. Trường hợp xấu nhất có thể dịch gần n²/2 phần tử. | O(n²) |
| Dồn tại chỗ bằng hai chỉ số | Mỗi phần tử chỉ được kiểm tra một lần, số lần gán tối đa n. | O(n) |

Dùng remove trong vòng lặp gây chậm vì mỗi lần xóa một phần tử ở giữa danh sách, Python phải dịch chuyển các phần tử phía sau để lấp vị trí trống.

Cách dồn tại chỗ sử dụng hai chỉ số đọc và ghi. Mỗi phần tử chỉ được xét một lần, không cần xóa từng phần tử trong quá trình duyệt nên hiệu quả hơn với danh sách lớn.

Sau khi dồn xong, sử dụng `del orders[write_index:]` để cắt phần đuôi một lần. Thao tác này được chấp nhận vì không nằm trong vòng lặp, chỉ thực hiện một lần sau khi đã duyệt xong danh sách.

## 5. Độ phức tạp các thuật toán

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| compact | O(n) | O(1) |
| drop_cancelled | O(n) | O(1) |
| merge_duplicates | O(n) | O(1) |
| reverse_in_place | O(n) | O(1) |
| add_order | O(1) trung bình | O(1) |
| cancel_order | O(n) | O(1) |

Các thuật toán dọn danh sách đều thao tác trực tiếp trên list ban đầu, không tạo danh sách mới. Điều này giúp tiết kiệm bộ nhớ và đáp ứng yêu cầu xử lý 200.000 đơn trong thời gian ngắn.