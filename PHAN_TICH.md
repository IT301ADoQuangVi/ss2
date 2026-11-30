# Phân tích và thiết kế: đối soát đơn hàng

## 1. Input / Output

| Hàm | Đầu vào | Giá trị trả về |
|---|---|---|
| `same_orders_v1(ours, carrier)` | Hai `list[str]`, mỗi phần tử là mã đơn; thứ tự và cách viết có thể khác nhau. | `True` khi hai danh sách có cùng mã sau chuẩn hóa và cùng số lần xuất hiện; ngược lại `False`. Hai list rỗng trả về `True`; khác số phần tử trả về `False`. |
| `same_orders_v2(ours, carrier)` | Giống `same_orders_v1`. | Giống `same_orders_v1`, nhưng dùng cách ghép từng lần xuất hiện với một vị trí chưa dùng. |
| `reconcile_message(ours, carrier)` | Hai `list[str]` như trên. | Chuỗi thông báo: hai list rỗng trả về `Chưa có đơn để đối soát.`; khác độ dài trả về thông báo số đơn; cùng độ dài và khớp trả về `Khớp n đơn.`; còn lại trả về `Lệch: có mã đơn không khớp.` |

**Xử lý các bẫy:** chuẩn hóa bằng `strip().upper()` để bỏ khoảng trắng đầu/cuối và không phân biệt chữ hoa/thường; so sánh cả số lần xuất hiện để xử lý mã trùng; kiểm tra độ dài trước khi so mã; hai list rỗng được xem là khớp ở hai hàm đối soát nhưng thông báo riêng; mọi thao tác chỉ tạo danh sách phụ, không sửa list đầu vào.

## 2. Giải pháp 1: Chuẩn hóa, sắp xếp rồi so sánh

**Ý tưởng:** Kiểm tra độ dài trước. Tạo hai danh sách mới chứa mã đã chuẩn hóa, sắp xếp chúng rồi so sánh từng phần tử. Vì mỗi lần xuất hiện đều được giữ lại, cách này phân biệt chính xác số lần giao trùng.

**Minh họa:**

- `ours`: `DH9001, DH9002, DH9003, DH9004, DH9005`
- `carrier` sau chuẩn hóa: `DH9003, DH9001, DH9005, DH9002, DH9004`
- Sau sắp xếp, cả hai thành `DH9001, DH9002, DH9003, DH9004, DH9005`, nên kết quả là `True`.

**Mã giả:**

```text
NẾU độ dài hai list khác nhau: trả về False
A = danh sách mới gồm các mã ours đã chuẩn hóa và sắp xếp
B = danh sách mới gồm các mã carrier đã chuẩn hóa và sắp xếp
TRẢ VỀ (A bằng B)
```

Độ phức tạp: `O(n log n)` thời gian, `O(n)` bộ nhớ phụ.

## 3. Giải pháp 2: Ghép từng mã với một vị trí chưa sử dụng

**Ý tưởng:** Tạo một list đánh dấu các vị trí của `carrier` đã được ghép. Với mỗi mã trong `ours`, tìm một mã tương ứng chưa được dùng ở `carrier`, sau đó đánh dấu vị trí đó. Nếu không tìm thấy thì hai danh sách lệch; việc đánh dấu đảm bảo một mã ở phía vận chuyển không bị dùng để ghép nhiều lần.

**Minh họa trên bẫy 2:**

- `ours = [DH9001, DH9001, DH9002]`
- `carrier = [DH9001, DH9002, DH9002]`
- Mã `DH9001` đầu tiên ghép với vị trí 0. Mã `DH9001` thứ hai không tìm được vị trí `DH9001` chưa dùng, nên trả về `False`.

**Mã giả:**

```text
NẾU độ dài hai list khác nhau: trả về False
Tạo list used gồm n giá trị False
VỚI mỗi mã trong ours:
    Tìm trong carrier một mã đã chuẩn hóa bằng mã hiện tại và used tại vị trí đó là False
    NẾU tìm thấy: đánh dấu used tại vị trí đó là True
    NGƯỢC LẠI: trả về False
Trả về True
```

Độ phức tạp: `O(n^2)` thời gian do mỗi mã có thể phải quét toàn bộ `carrier`; `O(n)` bộ nhớ phụ cho list đánh dấu.

## 4. Đo thời gian bằng timeit

Đo một lần thực thi cho mỗi lượt, lặp 3 lượt và lấy thời gian nhỏ nhất. Dữ liệu hai bên khớp, có `n` mã khác nhau và `carrier` đảo thứ tự so với `ours`. Thời gian dưới đây là số đo tham khảo trong môi trường chạy của bài làm, không phải cam kết giống hệt trên mọi máy.

| n | Giải pháp 1 (giây) | Giải pháp 2 (giây) |
|---:|---:|---:|
| 1.000 | 0.000184 | 0.049681 |
| 2.000 | 0.000384 | 0.186907 |
| 4.000 | 0.000724 | 0.819964 |

**Cách đo:** `timeit.repeat(func, number=1, repeat=3)`, lấy `min(...)`.

**Phiên bản Python và máy đo:** Python 3.13.5; Linux 6.18.57 x86_64, môi trường thực thi notebook (GCC 14.2.0). Đây là môi trường đo của người thực hiện, không phải thông tin máy cá nhân của người nộp.

## 5. So sánh

| Tiêu chí | Giải pháp 1: sắp xếp | Giải pháp 2: ghép từng vị trí |
|---|---|---|
| Thời gian (Big-O) | `O(n log n)` | `O(n^2)` |
| Bộ nhớ phụ (Big-O) | `O(n)` cho hai list chuẩn hóa | `O(n)` cho list đánh dấu |
| Kết quả đo | 0.000184 s, 0.000384 s, 0.000724 s tương ứng n = 1.000, 2.000, 4.000 | 0.049681 s, 0.186907 s, 0.819964 s tương ứng n = 1.000, 2.000, 4.000 |
| Dễ đọc, dễ bảo trì | Ngắn gọn, dễ hiểu; tận dụng thao tác sắp xếp và so sánh có sẵn | Nhiều vòng lặp và trạng thái đánh dấu hơn, cần chú ý không ghép một vị trí hai lần |
| Phù hợp với bối cảnh | Phù hợp 50.000 đơn và yêu cầu 3 giây; thời gian tăng chậm hơn | Không phù hợp dữ liệu lớn vì số phép so sánh tăng bình phương |

**Giải pháp được chọn:** Dùng giải pháp 1 trong `reconcile_message`. Kết quả đo cho thấy ở n = 4.000, giải pháp 1 mất khoảng 0.000724 giây, trong khi giải pháp 2 mất khoảng 0.819964 giây. Quan trọng hơn, `O(n log n)` phù hợp hơn nhiều với quy mô 50.000 đơn và giới hạn 3 giây. Cả hai cách đều không sửa dữ liệu gốc và đều xử lý đúng mã trùng.

## 6. Chạy tay trên bẫy 2

Dữ liệu: `ours = [DH9001, DH9001, DH9002]`; `carrier = [DH9001, DH9002, DH9002]`.

| Bước | Giải pháp 1: sắp xếp | Giải pháp 2: ghép từng vị trí |
|---|---|---|
| 1 | Hai list đều có 3 phần tử nên tiếp tục. | Hai list đều có 3 phần tử; tạo `used = [False, False, False]`. |
| 2 | Chuẩn hóa không làm đổi mã; sắp xếp `ours` được `[DH9001, DH9001, DH9002]`. | Mã `DH9001` thứ nhất ghép với `carrier[0]`; `used = [True, False, False]`. |
| 3 | Sắp xếp `carrier` được `[DH9001, DH9002, DH9002]`. | Mã `DH9001` thứ hai: vị trí 0 đã dùng, vị trí 1 và 2 đều là `DH9002`; không tìm thấy. |
| 4 | So sánh hai list: phần tử thứ hai khác (`DH9001` và `DH9002`), trả về `False`. | Trả về `False` ngay khi không tìm được vị trí chưa dùng. |
