# Phân tích và thiết kế: soát vé Lotte Cinema

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| ----------- | ----------------------- | ---------------------------- | --------------------------- |
| Quét vé | Mã vé (chuỗi; bỏ khoảng trắng đầu/cuối, đổi thành chữ hoa) | Vé hợp lệ chưa quét: `Mời vào, ghế <ghế>.`; thêm mã vào `scanned`. | Bẫy 1: quét lại báo `Vé <MÃ> đã quét, ghế <ghế>`, không tăng số khách. Bẫy 2: vé lạ hoặc đã hoàn báo `Vé không thuộc suất chiếu này: <MÃ>`. |
| Hoàn vé | Mã vé | Vé chưa quét: xóa khỏi `tickets`, trả ghế để mở bán lại. | Bẫy 2: vé lạ/đã hoàn báo không thuộc suất chiếu. Bẫy 3: vé đã quét báo `Vé đã quét, không hoàn được`. |
| Thống kê | Chọn `1` hoặc `2` trong menu phụ | `1`: dòng `Đã vào k/n khách`; `2`: danh sách vé chưa vào theo thứ tự bán. | Bẫy 4: sau hoàn vé, tổng số vé giảm; nếu tất cả đã vào thì danh sách in `không có`. |
| Thoát | Chọn `4` ở menu chính | In số khách đã vào rồi kết thúc chương trình. | Nhập lựa chọn menu không hợp lệ thì báo lỗi và tiếp tục chạy. |
| Suất chiếu lớn | 100.000 vé; quét 50.000 mã khác nhau | Mỗi mã được kiểm tra và thêm vào tập đã quét. | Bẫy 5: tìm vé bằng dict và set, không quét cả danh sách trong mỗi lần `scan`. |

## 2. Luồng chương trình

1. Tạo suất chiếu mẫu bằng `make_show()` và tạo set `scanned` rỗng.
2. In menu, đọc lựa chọn. Với quét/hoàn vé, đọc mã, chuẩn hóa mã rồi gọi hàm nghiệp vụ; nếu sai thì in `Lỗi: ...` và quay lại menu.
3. Với thống kê, đọc lựa chọn phụ: in số khách đã vào hoặc danh sách vé chưa vào.
4. Chọn thoát thì in số khách đã vào và dừng chương trình. Lựa chọn sai được báo lỗi nhưng không làm chương trình dừng.

## 3. Sau từng thao tác

| Thao tác | scanned | Số vé của suất | Kết quả |
| --------- | ------- | ------------------ | --------- |
| Bắt đầu | `{}` | 8 | Suất chiếu mẫu |
| Quét `LT1001` | `{LT1001}` | 8 | Mời vào ghế F07 |
| Quét lại `lt1001` | `{LT1001}` | 8 | Báo vé đã quét |
| Quét vé lạ `LT2001` | `{LT1001}` | 8 | Báo vé không thuộc suất |
| Quét `lt1003` | `{LT1001, LT1003}` | 8 | Mời vào ghế G01 |
| Hoàn `LT1005` | `{LT1001, LT1003}` | 7 | Ghế H10 được mở bán lại |
| Hoàn vé đã quét `LT1003` | `{LT1001, LT1003}` | 7 | Báo không thể hoàn |
| Thống kê số khách; liệt kê vé chưa vào | `{LT1001, LT1003}` | 7 | `Đã vào 2/7 khách`; LT1002, LT1004, LT1006, LT1007, LT1008 chưa vào |
| Lựa chọn phụ `9`, lựa chọn chính `8`, quét vé đã hoàn `LT1005` | `{LT1001, LT1003}` | 7 | Báo lựa chọn sai; báo LT1005 không thuộc suất |
| Thoát | `{LT1001, LT1003}` | 7 | `Đã vào 2/7 khách. Đóng cửa phòng chiếu!` |

## 4. Dict, set và Big-O

`tickets` là dict ánh xạ mã vé sang ghế. Dict giữ thứ tự thêm vé nên danh sách vé chưa vào vẫn theo thứ tự bán; tra cứu hoặc xóa theo mã trung bình là O(1). `scanned` là set các mã đã quét, vì vậy kiểm tra vé đã dùng trung bình O(1), nhanh hơn tìm trong list khi có nhiều vé.

- `scan`: O(1) trung bình; chuẩn hóa mã, tra dict/set và thêm vào set, không duyệt toàn bộ vé.
- `refund`: O(1) trung bình; kiểm tra set rồi xóa mã khỏi dict.
- `not_arrived`: O(n), với n là số vé còn trong suất chiếu; cần xem từng vé để tạo danh sách chưa vào.

Với 100.000 vé, 50.000 lần quét vẫn tra cứu từng mã trực tiếp trong dict/set thay vì duyệt tới 100.000 vé mỗi lần.
