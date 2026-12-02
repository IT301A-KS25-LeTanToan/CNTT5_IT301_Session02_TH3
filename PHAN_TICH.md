# PHÂN TÍCH – Vietjet Check-in CLI (TH03)

## 1. Dữ liệu và chức năng

Danh sách `passengers` được xếp tăng dần theo mã đặt chỗ. Mỗi phần tử có dạng `[mã, họ tên, hành lý kg]`.

| Chức năng | Input | Output / xử lý |
|---|---|---|
| Xem toàn bộ | Lựa chọn 1 | In tất cả hành khách và tổng số hành khách |
| Xem k đầu | Lựa chọn 2, k nguyên dương | In tối đa k người đầu; k lớn hơn số người thì in tất cả |
| Xem k cuối | Lựa chọn 3, k nguyên dương | In tối đa k người cuối theo thứ tự trong danh sách |
| Check-in | Mã, họ tên, kg | Chuẩn hóa mã, kiểm tra trùng và dữ liệu, chèn đúng vị trí |
| Tra cứu | Cách tìm và mã | In hành khách hoặc thông báo không có mã, kèm số lần so sánh |
| Thống kê | Danh sách hiện tại | Tính tổng kg và số người có hành lý trên 20 kg |
| Thoát | Lựa chọn 5 | In lời chào và kết thúc |

## 2. Xử lý dữ liệu không hợp lệ

- Mã đặt chỗ phải có đúng 2 chữ cái và 3 chữ số. Mã được bỏ khoảng trắng hai đầu và đổi thành chữ in hoa. Sai định dạng báo `Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`.
- k phải chuyển được thành số nguyên dương; nếu không báo `Số hành khách phải là số nguyên dương`.
- Check-in không nhận mã đã tồn tại, họ tên rỗng hoặc chỉ có khoảng trắng, hành lý không phải số nguyên trong đoạn 0 đến 40. Các lỗi lần lượt có thông báo theo docstring của `check_in`.
- Khi check-in thất bại, danh sách không bị thay đổi. Vì vậy cần kiểm tra hết dữ liệu trước khi chèn.
- Lựa chọn menu phụ sai báo `Lựa chọn không hợp lệ.`; menu chính sai báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Số lần so sánh khi tìm kiếm

Danh sách mẫu có sáu mã theo thứ tự: AB123, BK207, CK310, DN452, HV518, QT609.

| Mã cần tìm | Tìm tuần tự | Tìm có dừng sớm | Giải thích |
|---|---:|---:|---|
| DN452 | 4 | 4 | Tìm thấy ở phần tử thứ tư |
| CA000 | 6 | 3 | Dừng khi gặp BK207 lớn hơn CA000 |
| AA000 | 6 | 1 | Dừng ngay tại AB123 |
| ZZ999 | 6 | 6 | Mã lớn hơn mọi mã, phải duyệt hết |

Tìm có dừng sớm có lợi khi mã không tồn tại và vị trí chèn của mã nằm trước cuối danh sách. Nếu mã ở cuối hoặc lớn hơn mọi mã, cách này vẫn phải duyệt hết. Trường hợp xấu nhất, cả hai cách đều có Big-O thời gian O(n). Tìm tuần tự có thể dừng ngay khi tìm thấy; tìm có dừng sớm còn có thể dừng khi mã hiện tại đã lớn hơn mã cần tìm.

## 4. Chi phí check-in và thống kê

Để chèn đúng thứ tự, chương trình duyệt từ đầu để tìm vị trí. Việc tìm vị trí tốn tối đa n lần kiểm tra, tức O(n). Lệnh `insert` ở giữa hoặc đầu phải dịch chuyển các phần tử phía sau, tối đa n phần tử, cũng O(n). Tổng thời gian vẫn là O(n); chèn cuối danh sách có thể nhanh hơn vì không cần dịch chuyển phần tử.

`baggage_stats` chỉ giữ hai biến đếm `total_kg` và `over_limit`, rồi duyệt từng hành khách một lần. Không tạo danh sách phụ nên bộ nhớ phụ là O(1), thời gian O(n).

## 5. Luồng chương trình

1. Tạo danh sách mẫu bằng `make_passengers()`.
2. Hiển thị menu chính trong vòng lặp.
3. Gọi chức năng tương ứng theo lựa chọn.
4. Các hàm nghiệp vụ trả kết quả hoặc phát sinh `ValueError`; phần menu bắt lỗi và in thông báo, không làm dừng chương trình.
5. Khi chọn 5, in lời chào và kết thúc vòng lặp.
