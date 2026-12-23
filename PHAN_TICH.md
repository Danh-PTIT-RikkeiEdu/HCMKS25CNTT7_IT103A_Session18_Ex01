# Phân tích và thiết kế: lịch giao đơn Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem đơn của hai kho | Không cần nhập | Danh sách đơn của kho A và kho B | Không có |
| 2. Thêm đơn vào một kho | Kho A/B, mã đơn, giờ giao (chuỗi) | Đã thêm mã vào kho | Mã đơn phải có dạng LC và 4 chữ số, Mã đơn đã có, Giờ giao phải có dạng HH:MM từ 06:00 đến 22:00, Giờ giao không được sớm hơn đơn cuối của kho |
| 3. Xem lịch giao chung | Không cần nhập | Danh sách đã trộn, Tổng n đơn, c phép so sánh | Một kho rỗng trả về bản sao kho kia và 0 phép so sánh |
| 4. Xem k đơn sớm nhất | Số đơn k (chuỗi số) | k đơn đầu tiên của lịch chung | Số đơn phải từ 1 đến n |
| 5. Thoát | Số 5 (chuỗi) | Thoát chương trình | Lỗi nếu nhập ngoài 1 đến 5 |

## 2. Luồng chương trình

1. Khởi tạo dữ liệu mẫu hai kho A và B từ make_sources.
2. Lặp hiển thị menu và nhận lựa chọn từ 1 đến 5 bằng match case.
3. Gọi hàm xử lý tương ứng; nếu phát sinh ValueError thì in Lỗi kèm thông báo rồi quay lại menu.
4. Chọn 5 để thoát vòng lặp.

## 3. Phép trộn: giải thuật, lưu đồ, chạy tay

Giải thuật từng bước:
- B1: Khởi tạo i = 0, j = 0, count = 0 và danh sách rỗng result.
- B2: Khi i < len(A) và j < len(B), tăng count lên 1. Nếu A[i][0] <= B[j][0] thì thêm A[i] vào result và tăng i; ngược lại thêm B[j] vào result và tăng j.
- B3: Nếu A hoặc B còn phần tử dư thì nối hết phần còn lại vào result (không tăng count).
- B4: Trả về result và count.

Lưu đồ:

    Bắt đầu -> i=0, j=0, count=0 -> i < len(A) và j < len(B)?
      -> Có: count += 1 -> A[i][0] <= B[j][0]?
           -> Đúng: lấy A[i], i += 1 -> quay lại vòng lặp
           -> Sai:  lấy B[j], j += 1 -> quay lại vòng lặp
      -> Không: nối phần còn lại của A hoặc B -> Trả (result, count)

Chạy tay trên dữ liệu mẫu (A có 3 đơn, B có 4 đơn):
- Bước 1: i=0, j=0, so 08:00 <= 07:45 (Sai), lấy LC1002, count = 1
- Bước 2: i=0, j=1, so 08:00 <= 09:30 (Đúng), lấy LC1001, count = 2
- Bước 3: i=1, j=1, so 09:30 <= 09:30 (Đúng), lấy LC1003, count = 3
- Bước 4: i=2, j=1, so 11:15 <= 09:30 (Sai), lấy LC1004, count = 4
- Bước 5: i=2, j=2, so 11:15 <= 10:00 (Sai), lấy LC1005, count = 5
- Bước 6: i=2, j=3, so 11:15 <= 13:20 (Đúng), lấy LC1006, count = 6
- Kết thúc vòng lặp (i=3), nối đuôi LC1007 (không tính so sánh). Tổng 6 phép so sánh.

## 4. Số phép so sánh và Big-O

- Với hai kho có n và m đơn:
  - Ít nhất: min(n, m) phép so sánh (khi toàn bộ đơn của kho ngắn hơn đều sớm hơn kho kia), hoặc 0 nếu một kho rỗng.
  - Nhiều nhất: n + m - 1 phép so sánh (khi hai kho xen kẽ nhau đến gần phần tử cuối).
- Độ phức tạp thời gian: O(n + m).
- Bộ nhớ phụ: O(n + m) để tạo danh sách kết quả mới, không làm thay đổi hai kho ban đầu.

## 5. Vì sao dùng <=

Khi hai đơn ở kho A và kho B có cùng giờ giao (như 09:30 của LC1003 và LC1004), phép so sánh A[i][0] <= B[j][0] trả về Đúng nên chương trình ưu tiên lấy đơn của kho A trước rồi mới xét đến đơn của kho B ở bước sau. Nếu dùng < thì điều kiện sẽ Sai và đẩy đơn của kho B lên trước.

Nguồn đã đọc:
1. Google AI
