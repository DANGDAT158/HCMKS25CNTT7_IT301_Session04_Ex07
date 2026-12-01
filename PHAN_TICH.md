# PHÂN TÍCH LỖI – TIẾT KIỆM ONLINE

## 1. Chạy tay balance_after của mã cũ
- Tầng 1: 10.000.000 + 600.000 = 10.600.000.
- Tầng 2: 10.600.000 + 600.000 = 11.200.000.
- Tầng 3: 11.200.000 + 600.000 = 11.800.000.

Lãi luôn tính trên principal (10.000.000đ), tức lãi đơn. Năm 1 đúng vì số dư đầu năm bằng principal. Năm 3 thiếu 110.160đ.

## 2. Sửa phần ghép
```python
previous = balance_after(principal, rate, years - 1)
return previous + previous * rate // 100
```

| Năm | Số dư đầu năm | Lãi | Số dư cuối năm |
|---|---:|---:|---:|
| 1 | 10000000 | 600000 | 10600000 |
| 2 | 10600000 | 636000 | 11236000 |
| 3 | 11236000 | 674160 | 11910160 |

## 3. Trường hợp cơ sở
Với years = 0, mã cũ gọi tiếp balance_after(10000000, 6, -1), rồi -2, -3,... gây RecursionError vì không gặp years == 1.
```python
if years == 0:
    return principal
```

## 4. Chạy tay history(10000000, 6, 2)
- Tầng 0 trả về [10000000].
- Tầng 1 thêm 10600000 nhưng return append(...) trả về None.
- Tầng 2 gọi append trên None nên gây AttributeError.

## 5. Sửa history và tối ưu
```python
def history(principal, rate, years):
    if years == 0:
        return [principal]
    lst = history(principal, rate, years - 1)
    previous = lst[-1]
    lst.append(previous + previous * rate // 100)
    return lst
```
Nếu gọi balance_after tại mỗi tầng, với cơ sở years == 0, tổng số lần gọi balance_after là 2 + 3 + ... + (n+1) = n(n+3)/2, độ phức tạp O(n²). Bản tối ưu dùng phần tử cuối danh sách, không gọi balance_after, chỉ có n lời gọi đệ quy history (n+1 nếu tính lời gọi ban đầu), thời gian O(n), bộ nhớ O(n).

## 6. Làm tròn từng năm
Ví dụ gửi 105đ, lãi 10%, trong 2 năm:
- Năm 1: 105 + 105 * 10 // 100 = 115đ.
- Năm 2: 115 + 115 * 10 // 100 = 126đ.
- Nếu chỉ làm tròn cuối kỳ: 105 * 110**2 // 100**2 = 127đ.

Hai cách chênh 1đ vì phần lãi lẻ bị loại bỏ mỗi năm và không được tái tục. Phải dùng phép chia nguyên từng năm theo quy định ngân hàng.
