# PHÂN TÍCH VÀ THIẾT KẾ: SSI PRICE LAB CLI

## 1. Input / Output

| Chức năng | Input | Output | Trường hợp lỗi |
|---|---|---|---|
| Thêm giá | Giá đóng cửa dạng chuỗi | Thêm giá vào cuối list, trả về số phiên | Giá không phải số nguyên hoặc ngoài khoảng: "Giá phải là số nguyên từ 1.000 đến 10.000.000" |
| Xem giá gần nhất | Số phiên k | In k giá gần nhất và giá trung bình làm tròn xuống | k sai: "Số phiên phải là số nguyên dương". Danh sách rỗng: không có giá, trung bình không xác định |
| Mua bán tốt nhất | List giá đóng cửa | Trả về phiên mua, phiên bán và mức lãi cao nhất | Không có lãi hoặc ít hơn 2 phiên: "Không có cách mua bán nào có lãi." |
| Đo hiệu năng | Các kích thước n | Thời gian chạy và bộ nhớ list giá | Không có dữ liệu hợp lệ cần xử lý |
| Thoát | Lựa chọn 5 | In thông báo kết thúc | Menu sai: "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." |

## 2. Luồng chương trình

Bước 1: Khởi tạo danh sách giá bằng make_prices().

Bước 2: Hiển thị menu chính và nhận lựa chọn.

Bước 3: Xử lý chức năng:
- Chọn 1: Nhập giá, kiểm tra số nguyên và khoảng giá hợp lệ, sau đó thêm vào cuối danh sách.
- Chọn 2: Nhập k, lấy k phiên gần nhất, tính trung bình bằng phép chia nguyên.
- Chọn 3: Duyệt danh sách một lần để tìm thời điểm mua và bán có lợi nhuận cao nhất.
- Chọn 4: Gọi benchmark() để đo thời gian và bộ nhớ với 50.000, 100.000 và 200.000 phiên.
- Chọn 5: In thông báo kết thúc và thoát.

Bước 4: Nếu dữ liệu nhập sai, bắt ValueError và in thông báo lỗi, không làm dừng chương trình.

Bước 5: Tiếp tục hiển thị menu cho đến khi người dùng chọn thoát.

## 3. So sánh thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính với 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | n(n-1)/2, khoảng 125 tỷ cặp | O(n²) | Có thể mất hàng chục phút hoặc lâu hơn |
| Một lượt duyệt | Khoảng 2n phép so sánh | O(n) | Có thể xử lý trong dưới 1 giây tùy máy |

Thuật toán một lượt:
- Lưu giá thấp nhất đã gặp và phiên xuất hiện sớm nhất.
- Với mỗi phiên mới, tính lợi nhuận nếu mua ở giá thấp nhất trước đó và bán ở phiên hiện tại.
- Nếu lợi nhuận lớn hơn kết quả tốt nhất thì cập nhật.
- Nếu lợi nhuận bằng nhau thì giữ kết quả cũ để ưu tiên phiên bán sớm nhất.
- Sau khi xét lợi nhuận, cập nhật giá thấp nhất nếu giá hiện tại thấp hơn.

Bộ nhớ phụ O(1) vì chỉ sử dụng một số biến, không tạo danh sách phụ.

### Chạy tay best_trade trên 10 phiên mẫu

| Phiên | Giá | Phiên thấp nhất đến hiện tại | Lãi tốt nhất |
|---|---:|---:|---:|
| 1 | 97.500 | 1 | 0 |
| 2 | 98.200 | 1 | 700 |
| 3 | 96.800 | 3 | 700 |
| 4 | 95.400 | 4 | 700 |
| 5 | 99.100 | 4 | 3.700 |
| 6 | 101.300 | 4 | 5.900 |
| 7 | 100.200 | 4 | 5.900 |
| 8 | 102.800 | 4 | 7.400 |
| 9 | 101.900 | 4 | 7.400 |
| 10 | 103.500 | 4 | 8.100 |

Kết quả: Mua phiên 4, bán phiên 10, lãi 8.100đ mỗi cổ phiếu.

## 4. Số đo hiệu năng

Thực hiện benchmark với n = 50.000, 100.000 và 200.000.

| n | best_trade (ms) | getsizeof (byte) |
|---|---:|---:|
| 50.000 | Đo thực tế | Đo thực tế |
| 100.000 | Đo thực tế | Đo thực tế |
| 200.000 | Đo thực tế | Đo thực tế |

Nhận xét:
- Khi số phiên tăng gấp đôi, thời gian chạy thuật toán O(n) dự kiến tăng khoảng 2 lần.
- Bộ nhớ của list giá cũng tăng gần 2 lần do số lượng phần tử tăng gấp đôi.
- sys.getsizeof(list) chỉ tính kích thước đối tượng list và vùng chứa tham chiếu đến phần tử, không tính bộ nhớ của các số nguyên bên trong.
- Muốn tính tổng bộ nhớ của cả list và các phần tử cần cộng thêm sys.getsizeof() của từng phần tử.

## 5. Kết luận

Sử dụng thuật toán một lượt giúp giảm độ phức tạp từ O(n²) xuống O(n), phù hợp với dữ liệu có hàng trăm nghìn phiên. Thuật toán chỉ sử dụng O(1) bộ nhớ phụ, đảm bảo xử lý nhanh và tiết kiệm bộ nhớ.