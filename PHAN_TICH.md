# Phân tích và thiết kế: thẻ thành viên Highlands

Dữ liệu chung: `bills` là list số nguyên (đồng), cũ trước mới sau, khởi tạo bằng `make_bills()` = `[45000, 120000, 59000, 35000, 210000, 65000]`. Điểm của một hóa đơn = `số tiền // 10000`.

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | Lựa chọn (chuỗi, sau khi `strip()` phải là `"1"`–`"5"`) | Thực hiện chức năng tương ứng | Bẫy 4: `x`, `0`, `6`, rỗng... → `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi in lại menu, hỏi lại |
| 1. Xem lịch sử và điểm | Không nhập | Mỗi hóa đơn một dòng `<stt>. <tiền>` (vd `1. 45.000đ`), rồi `Điểm: 51 - Hạng: Bạc` | Bẫy 1: lịch sử rỗng → `Chưa có hóa đơn nào.`; Bẫy 2: hóa đơn 9.999đ góp 0 điểm, 10.000đ góp 1 điểm |
| 2. Thêm hóa đơn | Số tiền (chuỗi → `int`) | `Đã thêm hóa đơn 95.000đ. Điểm mới: 60.` | Bẫy 3: `500`, `5000001`, `12.5`, `-1000`, `abc`, rỗng → `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`, lịch sử giữ nguyên |
| 3. Đếm hóa đơn lớn | Ngưỡng (chuỗi → `int` > 0) | `Có 4 hóa đơn từ 60.000đ trở lên.` (bằng ngưỡng cũng tính) | Bẫy 3: `abc`, `0`, `-5`, `12.5`, rỗng → `Lỗi: Ngưỡng phải là số nguyên dương`; Bẫy 1: lịch sử rỗng → `Có 0 hóa đơn từ ... trở lên.` |
| 4. Hóa đơn lớn nhất | Không nhập | `Hóa đơn lớn nhất: 210.000đ` | Bẫy 1: lịch sử rỗng (`largest` trả `None`) → `Chưa có hóa đơn nào.`; một hóa đơn → chính hóa đơn đó |
| 5. Thoát | Không nhập | `Cảm ơn quý khách. Hẹn gặp lại!` rồi kết thúc | Hết dữ liệu nhập (EOF) cũng in lời chào và thoát, không Traceback |

Phân tầng:
- `tich_diem.py` (nghiệp vụ, không `input()`/`print()`): `total_points`, `count_big`, `largest` (đệ quy); `add_bill`, `parse_threshold` (kiểm tra dữ liệu, sai thì `raise ValueError(<thông báo>)`).
- `main.py` (giao diện): đọc phím, gọi hàm nghiệp vụ, bắt `ValueError` và in `Lỗi: <thông báo>`.

## 2. Luồng chương trình

```
bills ← make_bills()
lặp mãi:
    in menu
    choice ← input("Chọn chức năng (1-5): ").strip()   (EOF → in lời chào, thoát)
    nếu choice == "5": in "Cảm ơn quý khách. Hẹn gặp lại!", thoát vòng lặp
    nếu choice không thuộc {1,2,3,4}: in "Lựa chọn không hợp lệ...", quay lại đầu vòng
    choice == "1":
        rỗng → "Chưa có hóa đơn nào."
        ngược lại in từng dòng "<i>. money(bill)"; p ← total_points(bills); in "Điểm: p - Hạng: tier(p)"
    choice == "2":
        text ← input("Số tiền hóa đơn (đồng): ")
        thử amount ← add_bill(bills, text)       (int(text.strip()), kiểm 1.000..5.000.000, append)
            in "Đã thêm hóa đơn money(amount). Điểm mới: total_points(bills)."
        lỗi ValueError e → in "Lỗi: e"
    choice == "3":
        text ← input("Ngưỡng (đồng): ")
        thử t ← parse_threshold(text)            (int, > 0)
            in "Có count_big(bills, t) hóa đơn từ money(t) trở lên."
        lỗi ValueError e → in "Lỗi: e"
    choice == "4":
        b ← largest(bills)
        b là None → "Chưa có hóa đơn nào."; ngược lại "Hóa đơn lớn nhất: money(b)"
    (RecursionError khi lịch sử quá dài → in thông báo lỗi, chương trình vẫn chạy tiếp)
```

## 3. Ba hàm đệ quy

Ý tưởng chung: tách list thành **phần tử đầu** `bills[0]` và **phần còn lại** `bills[1:]`. `bills[1:]` tạo list mới nên list gốc không bị thay đổi.

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | `bills` rỗng → `0` | `bills[0] // 10000 + total_points(bills[1:])` | Mỗi lần gọi, độ dài list giảm đúng 1; độ dài là số tự nhiên nên sau `n` lần gọi chắc chắn về list rỗng (cơ sở) |
| count_big | `bills` rỗng → `0` | `(1 nếu bills[0] >= threshold, ngược lại 0) + count_big(bills[1:], threshold)` | Như trên: list ngắn đi 1 sau mỗi lần gọi, `threshold` không đổi; sau `n` lần gọi gặp list rỗng |
| largest | `bills` rỗng → `None` | `r = largest(bills[1:])`; nếu `r is None` hoặc `bills[0] > r` trả `bills[0]`, ngược lại trả `r` | List ngắn đi 1 mỗi lần; gặp list rỗng thì trả `None`, tầng có 1 phần tử nhận `None` và trả chính phần tử đó (nên `largest([7000]) == 7000`) |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):

```
total_points([45000, 120000, 59000])
= 45000//10000 + total_points([120000, 59000])
=      4       + ( 120000//10000 + total_points([59000]) )
=      4       + (      12       + ( 59000//10000 + total_points([]) ) )
=      4       + (      12       + (      5       +        0         ) )   ← cơ sở: list rỗng trả 0

Quay lui (trả kết quả ngược lên):
total_points([])                      → 0
total_points([59000])                 → 5 + 0  = 5
total_points([120000, 59000])         → 12 + 5 = 17
total_points([45000, 120000, 59000])  → 4 + 17 = 21
```

Ngăn xếp lời gọi sâu nhất có 4 tầng (3 phần tử + 1 tầng list rỗng); với `n` hóa đơn là `n + 1` tầng.

## 4. Hội viên có 5.000 hóa đơn

**Các hàm đệ quy sẽ báo lỗi `RecursionError: maximum recursion depth exceeded`** (đã chạy thử: `total_points([10000] * 5000)` báo đúng lỗi này).

Vì sao:
- Mỗi lời gọi đệ quy chiếm một khung (frame) trên ngăn xếp lời gọi và chỉ được giải phóng khi lời gọi con trả về. Với `n` hóa đơn cần `n + 1` khung đồng thời → 5.001 khung.
- Python giới hạn độ sâu đệ quy mặc định là **1.000** (`sys.getrecursionlimit()`) để tránh tràn bộ nhớ ngăn xếp, và Python **không tối ưu đệ quy đuôi**. 5.001 > 1.000 nên chương trình bị chặn. (Với 500 hóa đơn thì 501 tầng < 1.000 nên vẫn chạy được, đúng như mục kiểm tra số 6.)
- Ngoài ra `bills[1:]` sao chép phần còn lại ở mỗi tầng: tổng số phần tử sao chép là `n + (n-1) + ... + 1 ≈ n²/2` (khoảng 12,5 triệu phần tử với n = 5.000), tức thời gian và bộ nhớ O(n²) — chậm hơn hẳn so với vòng lặp O(n).

Cách xử lý trong bài: `main.py` bắt `RecursionError` và in thông báo lỗi thay vì dừng chương trình. Cách khắc phục thật sự:
- Dùng vòng lặp hoặc hàm có sẵn (`sum`, `max`) cho dữ liệu lớn — đây là lựa chọn đúng trong thực tế;
- Hoặc đệ quy **chia đôi** (tách list làm hai nửa, độ sâu chỉ còn khoảng log₂(5000) ≈ 13 tầng);
- Hoặc truyền chỉ số thay vì cắt list để bỏ chi phí sao chép (vẫn bị giới hạn độ sâu);
- Tăng `sys.setrecursionlimit(...)` chỉ là chữa cháy, có thể làm sập tiến trình nếu vượt quá ngăn xếp thật của hệ điều hành.
