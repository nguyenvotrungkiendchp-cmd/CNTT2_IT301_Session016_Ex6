# phân tích và thiết kế giỏ hàng hasaki
## 1. input / output
| chức năng | dữ liệu nhập (kiểu) | kết quả in ra khi hợp lệ | thông báo trong các bẫy |
| 1 xem giỏ | không cần nhập thêm ngoài lựa chọn `1` (str) | in danh sách dạng `SRM0101 x2, TONER22 x1` hoặc báo giỏ trống nếu không có hàng | không có bẫy riêng |
| 2 thêm sản phẩm | chuỗi dạng `sku xsố` (str) | gộp trùng giữ vị trí cũ in `Giỏ có <SKU> x<số lượng>.` | sai dạng (thiếu x sai độ dài sku ký tự lạ số lượng ngoài 1-50 số thập phân rỗng) báo `Lỗi: Dòng sản phẩm sai dạng: <dòng>` vượt 50 cái báo `Lỗi: Mỗi sản phẩm tối đa 50 cái: <SKU>` và giữ nguyên số lượng cũ |
| 3 bỏ sản phẩm | mã sku cần bỏ (str) | xóa khỏi giỏ và in `Đã bỏ 1 sản phẩm.` | nhập sai hoa thường vẫn khớp nhờ đổi in hoa nếu không có trong giỏ báo `Lỗi: Giỏ không có <SKU>` |
| 4 dán nhiều dòng | chuỗi các dòng cách nhau dấu `;` (str) | hợp lệ hết mới gộp tất cả và in `Đã gộp <số dòng> dòng. Giỏ có <số sản phẩm> sản phẩm.` | có bất kỳ dòng nào sai dạng hoặc cộng dồn vượt 50 thì báo lỗi tương ứng và giữ nguyên giỏ cũ không thêm dòng nào |
| 5 đo bộ nhớ | không cần nhập thêm ngoài lựa chọn `5` (str) | in bảng 4 cột `n` `list` `set` `dict` tính bằng byte cho `1000` `10000` `100000` | không có bẫy riêng |
| 6 thoát | lựa chọn `6` (str) | in `Đã lưu giỏ hàng. Tạm biệt!` rồi dừng chương trình | nhập ngoài `1` đến `6` báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` và lặp lại menu |
## 2. luồng chương trình
- khởi tạo giỏ ban đầu là dict `{"SRM0101": 2, "TONER22": 1}`
- bắt đầu vòng lặp vô hạn in menu chính và nhận lựa chọn từ người dùng
- nếu chọn `1` thì duyệt dict để nối các cặp thành chuỗi rồi in ra
- nếu chọn `2` thì gọi `add_item` để tách kiểm tra định dạng chuẩn hóa sku in hoa và kiểm tra tổng không quá 50 rồi cập nhật dict
- nếu chọn `3` thì gọi `remove_item` chuẩn hóa sku in hoa kiểm tra tồn tại rồi xóa bằng `pop`
- nếu chọn `4` thì gọi `merge_lines` tách theo dấu `;` kiểm tra hợp lệ toàn bộ các dòng và tổng số lượng trước rồi mới ghi vào giỏ thật
- nếu chọn `5` thì gọi `memory_report` đo `sys.getsizeof` của list set dict với `1000` `10000` `100000` phần tử rồi in thành bảng
- nếu chọn `6` thì in lời chào tạm biệt và thoát vòng lặp
- nếu nhập khác `1` đến `6` thì báo lựa chọn không hợp lệ và quay lại menu
- mọi lỗi dữ liệu đều bắt `ValueError` để in thông báo lỗi mà không làm dừng chương trình
## 3. số đo bộ nhớ trên máy của bạn
| n | list (byte) | set (byte) | dict (byte) |
| 1000 | 8856 | 32984 | 26032 |
| 10000 | 85176 | 524504 | 207616 |
| 100000 | 800984 | 4194520 | 3844864 |
## 4. dict so với list các cặp
- dict dùng bảng băm nên khi tra cứu hoặc gộp sản phẩm trùng theo khóa sku chỉ mất thời gian trung bình `O(1)`
- từ python 3.7 trở lên dict lưu khóa theo đúng thứ tự thêm vào lần đầu và khi cập nhật lại giá trị của khóa cũ thì vị trí ban đầu vẫn giữ nguyên
- list các cặp phải duyệt tuần tự từ đầu đến cuối để tìm xem sku đã có chưa nên mỗi lần thêm mất `O(n)` khiến giỏ vài nghìn dòng chạy rất chậm
## 5. đánh đổi bộ nhớ và tốc độ
- theo bảng đo ở trên `set` tốn bộ nhớ gấp khoảng `3.7` đến `6.2` lần `list` còn `dict` tốn gấp khoảng `2.4` đến `4.8` lần `list`
- với `100000` sản phẩm thì `dict` chỉ tốn thêm khoảng `3` MB so với `list` nhưng giúp `100000` lần thêm vào giỏ `20000` sản phẩm chạy xong dưới 2 giây thay vì mất hàng chục giây
- do đó việc đổi vài MB bộ nhớ lấy tốc độ `O(1)` ở đây là hoàn toàn xứng đáng
