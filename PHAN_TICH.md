# Phân tích và thiết kế Tiki Sort Filter CLI

## 1. Dữ liệu và các hàm nghiệp vụ

Mỗi sản phẩm là một list có dạng `[mã, tên, giá, đánh giá, đã bán]`. Giá tính bằng nghìn đồng. `make_products()` tạo sáu sản phẩm ban đầu theo thứ tự đăng bán.

| Hàm | Input | Output và lỗi |
| --- | --- | --- |
| `make_products()` | Không có | Danh sách sản phẩm mẫu theo thứ tự đăng bán. |
| `parse_criteria(text)` | Chuỗi tiêu chí, các tiêu chí ngăn cách bằng dấu phẩy. | Danh sách tiêu chí đã chuẩn hóa, theo đúng thứ tự ưu tiên người dùng nhập. Phát sinh `ValueError` nếu có tiêu chí không hợp lệ, tiêu chí lặp, tiêu chí mâu thuẫn hoặc không có tiêu chí nào. |
| `sort_products(products, criteria)` | Danh sách sản phẩm và danh sách tiêu chí đã kiểm tra. | Danh sách mới đã sắp xếp. Danh sách đầu vào không bị thay đổi. Các sản phẩm bằng nhau trên mọi tiêu chí giữ thứ tự đăng bán. |
| `add_product(products, name, price_text, rating_text, sold_text)` | Danh sách hiện tại và bốn trường người dùng nhập. | Thêm sản phẩm hợp lệ vào cuối danh sách và trả về mã kế tiếp. Dữ liệu sai phát sinh `ValueError`; danh sách không bị thêm sản phẩm trong trường hợp lỗi. |

## 2. Input và output của menu

1. **Xem sản phẩm:** không cần input ngoài lựa chọn menu. In danh sách theo thứ tự đăng bán. Sau khi sắp xếp ở chức năng 2, chức năng này vẫn in thứ tự đăng bán vì hàm sắp xếp trả về danh sách mới.
2. **Sắp xếp theo tiêu chí:** nhận chuỗi tiêu chí. Nếu hợp lệ, in chuỗi tiêu chí đã chuẩn hóa bằng dấu `>` và danh sách kết quả. Nếu không hợp lệ, in `Lỗi: <thông báo>` rồi quay lại menu.
3. **Đăng bán:** nhận tên, giá, đánh giá và số đã bán. Nếu hợp lệ, thêm sản phẩm và in mã mới. Nếu sai, in `Lỗi: <thông báo>` rồi quay lại menu.
4. **Thoát:** in `Tạm biệt!` và kết thúc vòng lặp.

Lựa chọn menu ngoài `1` đến `4` in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi tiếp tục vòng lặp.

## 3. Chuẩn hóa và kiểm tra tiêu chí

`parse_criteria` xử lý từng phần sau khi tách chuỗi theo dấu phẩy: bỏ khoảng trắng thừa ở hai đầu và giữa các từ, chuyển thành chữ thường và bỏ phần rỗng. Hàm kiểm tra lần lượt từ trái sang phải:

1. Tiêu chí không thuộc `ALLOWED` → `Tiêu chí không hợp lệ: <tc>`.
2. Tiêu chí đã xuất hiện → `Tiêu chí bị lặp: <tc>`.
3. Trường đã có hướng sắp xếp khác → `Tiêu chí mâu thuẫn: <tc>`.
4. Sau khi bỏ các phần rỗng, danh sách không còn tiêu chí → `Cần ít nhất một tiêu chí`.

Kiểm tra từng tiêu chí trong lúc duyệt giúp báo lỗi đầu tiên theo thứ tự người dùng nhập. Ví dụ `x, giá tăng, giá giảm` báo tiêu chí `x` không hợp lệ trước khi xét đến xung đột giá.

## 4. Sắp xếp ổn định nhiều lượt

`sorted` ổn định: khi hai phần tử có cùng khóa trong một lượt, thứ tự hiện tại của chúng được giữ nguyên. Vì vậy, phải sắp xếp tiêu chí phụ trước rồi mới đến tiêu chí chính.

Với yêu cầu `giá tăng, đánh giá giảm`, tiêu chí đánh giá là phụ và giá là chính:

**Ban đầu:**

`TK01, TK02, TK03, TK04, TK05, TK06`

**Lượt 1 — đánh giá giảm:**

`TK01, TK02, TK05, TK04, TK03, TK06`

Các sản phẩm cùng điểm đánh giá vẫn theo thứ tự trước lượt này.

**Lượt 2 — giá tăng:**

`TK03, TK06, TK02, TK04, TK01, TK05`

TK03 và TK06 cùng giá, nên thứ tự từ lượt đánh giá được giữ lại. Do chúng cũng cùng điểm đánh giá, thứ tự ban đầu TK03 trước TK06 vẫn còn nguyên.

Nếu làm ngược lại, xếp giá trước rồi đánh giá sau, lượt đánh giá sẽ đẩy toàn bộ sản phẩm 4.8 sao lên trước. Kết quả khi đó ưu tiên đánh giá và không còn đáp ứng giá là tiêu chí chính.

Một lần `sorted` với khóa tuple cũng biểu diễn được quy tắc này, ví dụ khóa `(giá, -đánh_giá)` cho giá tăng rồi đánh giá giảm. Với bộ lọc này, số lượng và hướng tiêu chí thay đổi theo input, nên nhiều lượt `sorted` làm rõ cách áp dụng thứ tự ưu tiên và tận dụng tính ổn định.

Với `n` sản phẩm và `c` tiêu chí, mỗi lượt tốn `O(n log n)`, tổng thời gian `O(c n log n)`. Mỗi lượt tạo danh sách mới, nên bộ nhớ phụ là `O(n)`. Cách làm dùng `sorted`, không dùng `list.sort()`.

## 5. Kiểm tra dữ liệu đăng bán

Các trường được kiểm tra theo thứ tự tên, giá, đánh giá, số đã bán. Tên được bỏ khoảng trắng đầu cuối và không được rỗng. Giá và số đã bán phải là chuỗi chữ số; giá phải nằm từ 1 đến 100000, số đã bán không âm. Đánh giá phải có đúng dạng một chữ số, dấu chấm, một chữ số và nằm trong khoảng 1.0 đến 5.0.

Chỉ sau khi mọi trường hợp lệ, chương trình mới tìm số lớn nhất của các mã `TK` hiện có, tạo mã kế tiếp và thêm sản phẩm. Vì vậy, dữ liệu sai không làm thay đổi danh sách.

## 6. Luồng chương trình

```text
tạo danh sách sản phẩm ban đầu
lặp đến khi người dùng chọn thoát:
    in menu và đọc lựa chọn
    nếu chọn xem: in danh sách gốc
    nếu chọn sắp xếp:
        đọc chuỗi tiêu chí
        chuẩn hóa và kiểm tra tiêu chí
        nếu hợp lệ: sắp xếp danh sách mới và in kết quả
        nếu sai: in lỗi, tiếp tục menu
    nếu chọn đăng bán:
        đọc các trường sản phẩm
        kiểm tra dữ liệu
        nếu hợp lệ: thêm sản phẩm và in mã
        nếu sai: in lỗi, tiếp tục menu
    nếu chọn thoát: in lời chào và kết thúc
    nếu lựa chọn khác: in thông báo lựa chọn không hợp lệ
```
