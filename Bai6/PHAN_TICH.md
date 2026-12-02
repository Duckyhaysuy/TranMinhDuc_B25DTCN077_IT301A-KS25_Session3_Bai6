# Bài 6 — Circle K Cash Book CLI

## Input, xử lý và output

| Chức năng | Input | Xử lý | Output và trường hợp biên |
|---|---|---|---|
| Xem toàn bộ sổ | Chọn `1` ở menu phụ | Duyệt sổ một lượt, cộng/trừ giao dịch vào số dư đang giữ | In giao dịch và số dư sau từng dòng |
| Xem giao dịch gần nhất | Chọn `2`, nhập `k` | Lấy tối đa `k` phần tử cuối, đảo thứ tự hiển thị | Giao dịch mới nhất trước; `k` không phải số nguyên dương báo `Lỗi: Số giao dịch phải là số nguyên dương` |
| Ghi giao dịch | Loại `THU`/`CHI` và số tiền nguyên dương | Chuẩn hóa loại về chữ hoa; kiểm tra số dư trước khi ghi; sinh mã tiếp theo | In mã và số dư mới. Dữ liệu sai báo lỗi, không đổi sổ. Chi bằng số dư được phép; chi vượt số dư bị từ chối |
| Báo cáo tổng | Chọn `1` ở menu báo cáo | Cộng riêng tổng thu và tổng chi | In tổng thu, tổng chi và số dư cuối |
| Top khoản chi | Chọn `2` ở menu báo cáo | Lọc khoản `CHI`, sắp theo tiền giảm dần; sort ổn định nên các khoản bằng nhau giữ thứ tự ban đầu | In tối đa 3 khoản, không sửa sổ; nếu rỗng in `Chưa có khoản chi nào.` |
| Đo hiệu năng | Chọn `4` | Với 20.000, 40.000, 80.000 giao dịch, dùng `timeit` đo một lần tính số dư cuối và `sys.getsizeof` đo list ngoài | In thời gian ms, tỷ lệ so với kích thước trước và số byte |
| Thoát | Chọn `5` | Tính số dư cuối | In số dư chốt ca và lời chào |

Menu phụ sai in `Lựa chọn không hợp lệ.`. Menu chính sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`. Các hàm nghiệp vụ không gọi `input()` hay `print()`.

## Luồng chương trình

1. Tạo sổ độc lập từ `make_book()` với số dư đầu ca `OPENING`.
2. Lặp menu chính cho đến khi chọn thoát.
3. Với xem toàn bộ, gọi hàm tính số dư theo một lượt rồi ghép số dư với từng giao dịch. Với xem gần nhất, xác thực `k`, lấy hậu tố và hiển thị ngược.
4. Với ghi giao dịch, đọc loại và số tiền; xác thực trước, kiểm tra quỹ cho khoản chi rồi mới append để đảm bảo lỗi không làm thay đổi sổ.
5. Báo cáo bằng cách quét sổ; top chi chỉ thao tác trên danh sách mới.
6. Benchmark độc lập trên các sổ giả lập và thoát với số dư cuối ca.

## So sánh tính số dư từng dòng

**Cộng lại từ đầu cho mỗi dòng:** để tính dòng thứ `i` phải cộng/trừ `i` giao dịch. Tổng số phép cập nhật số dư là `1 + 2 + ... + n = n(n+1)/2`, thuộc `O(n²)`. Với `n = 40.000` là `800.020.000` lần cập nhật, chưa kể chi phí lặp qua dữ liệu.

**Một lượt duyệt:** giữ một biến số dư, mỗi giao dịch cập nhật biến đúng một lần và lưu kết quả. Có `n` lần cập nhật, thuộc `O(n)`. Với 40.000 giao dịch, thực hiện 40.000 lần cập nhật số dư. Thời gian thực tế phụ thuộc máy và môi trường; benchmark trong CLI đo trực tiếp trên máy đang chạy.

## Đo bộ nhớ và giới hạn `getsizeof`

`sys.getsizeof(book)` đo phần bộ nhớ của đối tượng list ngoài (bao gồm vùng chứa tham chiếu), **không cộng bộ nhớ của các list giao dịch con hay các chuỗi/số nguyên bên trong**. Vì vậy đây là số đo theo đúng yêu cầu đề bài, không phải tổng bộ nhớ đệ quy của toàn bộ sổ.

Chạy `python main.py`, chọn `4` để tạo bảng số liệu trên máy hiện tại. Tỷ lệ thời gian được tính từ số đo vừa trước; giá trị đo có thể dao động theo tải máy. `getsizeof` tăng xấp xỉ hai lần khi số phần tử tăng gấp đôi, với sai khác do cách cấp phát dung lượng list của Python.
