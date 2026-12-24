# Bài 8 – Phân tích lỗi kiểm tra bảng xếp hạng FUTA

## 1. Chạy tay mã hiện tại

| Bảng | k | Cặp được xét | Kết quả |
|---|---:|---|---|
| A | 0 | (05:30, 250, FT101) và (09:15, 250, FT103) | 250 >= 250 là True; trả Sai ở vị trí 1: FT101 đứng trước FT103 |
| Một chuyến | 0 | ranking[0] là FT102; ranking[1] không tồn tại | IndexError trước khi so sánh |

Bảng A dừng ngay ở k=0 do return, không chạy các vòng tiếp theo.

## 2. Lỗi báo sai bảng đúng

Dòng `if a[1] >= b[1]:` coi hai giá bằng nhau là vi phạm. Đặc tả cho phép bằng giá nếu giờ tăng dần hoặc bằng nhau. FT101 khởi hành 05:30 trước FT103 lúc 09:15, nên bảng A đúng.

## 3. Lỗi vượt chỉ số

`for k in range(len(ranking)):` cho phép k=n-1. Dòng `a, b = ranking[k], ranking[k + 1]` khi đó truy cập ranking[n], không tồn tại. Sửa thành `range(len(ranking) - 1)` vì n chuyến (n>=1) có n-1 cặp.

Bảng B dừng ở k=0 do 250 >= 250; bảng C dừng ở k=1 do 290 >= 275 (k=0: 250 >= 290 là False). Cả hai return trước khi tới chỉ số vượt giới hạn.

## 4. Vì sao chỉ đổi >= thành > chưa đủ?

Bảng B: k=0, 250 > 250 là False; k=1, 250 > 275 là False; k=2 truy cập ranking[3] gây IndexError nếu chưa sửa vòng lặp. Nếu đã sửa vòng lặp, hàm trả Đúng thứ tự một cách sai lệch. Điều kiện thiếu là giá bằng nhau nhưng giờ của chuyến trước muộn hơn chuyến sau.

## 5. Hai cách viết điều kiện đúng

So sánh tuple:

```python
if (a[1], a[0]) > (b[1], b[0]):
    return "Sai ở vị trí %d: %s đứng trước %s" % (k + 1, a[2], b[2])
```

If lồng nhau (đặt trong vòng lặp đã sửa):

```python
if a[1] > b[1]:
    return "Sai ở vị trí %d: %s đứng trước %s" % (k + 1, a[2], b[2])
else:
    if a[1] == b[1]:
        if a[0] > b[0]:
            return "Sai ở vị trí %d: %s đứng trước %s" % (k + 1, a[2], b[2])
```

Chạy tay bảng B, k=0: tuple (250, '09:15') > (250, '05:30') là True vì giá bằng nhau và 09:15 muộn hơn 05:30. Với if lồng nhau: 250 > 250 sai, 250 == 250 đúng, '09:15' > '05:30' đúng. Cả hai trả `Sai ở vị trí 1: FT103 đứng trước FT101` và dừng. Không so mã chuyến.

## 6. Phạm vi ảnh hưởng

| Loại bảng | Dùng >= chỉ theo giá | Thiếu tiêu chí giờ (nếu dùng >) | Vòng lặp thừa |
|---|---|---|---|
| Đúng | Báo sai nếu có giá bằng nhau | Không tự gây báo sai | IndexError nếu chưa return và bảng không rỗng |
| Sai giờ | Có thể báo sai bảng vì giá bằng nhau, không xác định đúng lý do | Bỏ lọt cặp sai giờ | IndexError nếu không phát hiện cặp nào |
| Sai giá | Phát hiện giảm giá, nhưng có thể báo nhầm cặp bằng giá trước đó | Vẫn phát hiện giảm giá, có thể bỏ qua cặp sai giờ trước đó | Không lỗi nếu đã return |
| Rỗng | Không ảnh hưởng | Không ảnh hưởng | Không chạy vòng lặp |
| Một chuyến | Không có cặp để so | Không có cặp để so | IndexError tại k=0 |

## 7. Độ phức tạp

Tối đa max(0, n-1) lần kiểm tra cặp kề nhau; có thể dừng ngay ở cặp đầu. Mỗi cặp so giá và có thể so giờ (chuỗi HH:MM cố định), nên thời gian O(n), bộ nhớ phụ O(1). Cách sorted theo khóa (giá, giờ) rồi so hai list có thời gian xấu nhất O(n log n), bộ nhớ phụ O(n) để tạo list mới; Python Timsort có thể chạy O(n) trên dữ liệu thuận lợi. Không được dùng mã chuyến làm tiêu chí phụ vì hai chuyến trùng giá và giờ được phép đứng bất kỳ thứ tự nào. Cách kiểm tra cặp còn cho biết trực tiếp vị trí vi phạm đầu tiên.

## 8. Bốn bộ dữ liệu thử

Dữ liệu theo dạng (giờ, giá, mã).

| Dữ liệu | Mong đợi | Kết quả chạy thật |
|---|---|---|
| `[]` | Đúng thứ tự | Đúng thứ tự |
| `[('07:00',250,'Z'),('07:00',250,'A')]` | Đúng thứ tự | Đúng thứ tự |
| `[('05:00',250,'A'),('06:00',290,'B'),('07:00',275,'C')]` | Sai ở vị trí 2: B đứng trước C | Sai ở vị trí 2: B đứng trước C |
| `[('09:15',250,'A'),('05:30',250,'B'),('10:00',275,'C')]` | Sai ở vị trí 1: A đứng trước B | Sai ở vị trí 1: A đứng trước B |

Đã chạy thêm bảng một chuyến và kiểm tra dữ liệu đầu vào không đổi trong cả 5 test tự xây dựng. Kết quả pytest: 5 passed. Bộ test gốc không được cung cấp.

Kết quả chạy kịch bản gốc:

```text
Máy chủ A: Đúng thứ tự
Máy chủ B: Sai ở vị trí 1: FT103 đứng trước FT101
Máy chủ C: Sai ở vị trí 2: FT108 đứng trước FT110
Tuyến một chuyến: Đúng thứ tự
```
