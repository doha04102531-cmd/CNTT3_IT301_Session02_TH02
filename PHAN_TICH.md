# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng                   | Dữ liệu nhập (kiểu)                                                             | Kết quả in ra khi hợp lệ      | Thông báo trong các bẫy |
|---                          |---                                                                              |---                            |---|
| 1.Xem Kho Sách              |Không có dữ liệu nhập vào                                                        |In từng đầu sách kèm số thứ tự |in Kho sách đang trống |
| 2.Nhập sách                 |Mã sách, nếu mã đã có nhập số lượng, nếu mã mới: tên sách, giá bán, số lượng nhập|Mã đã có in <TÊN> (tồn <SL>), cộng dồn và in Đã cộng thêm sách. Tồn mới Mã mới: thêm vào cuối kho và in |số lượng, giá bán là số nguyên dương. Mã sách, tên sách không được để trống. Mã sách đã có |
| 3.Bán sách                  | Mã sách, số lượng bán      |Trừ tồn kho và in số cuốn còn lại |số lượng là số nguyên dương, mã không có, không đủ sách |
| 4.Top 3 sách tồn nhiều nhất |Không có dữ liệu nhập vào            |In 3 sách tồn nhiều nhất xếp giảm dần | Kho sách trống|
| Menu                        | Lựa chọn chức năng 1 - 5    | thực hiện chức năng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.|

## 2. Luồng chương trình
# 1
- Khởi tạo danh sách kho từ hàm make_books() (tạo bản sao độc lập để không làm hỏng SAMPLE_BOOKS).
# 2 
- Lặp vô hạn: gọi show_menu() để in menu 1–5 và đọc chuỗi lựa chọn từ người dùng (input("Chọn chức năng (1-5): ").strip()).
# 3 
- Nếu lựa chọn không nằm trong {"1", "2", "3", "4", "5"}: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." và quay lại bước 2.
# 4 Nếu chọn "1" (show_books(books)):
- Nếu books rỗng: in "Kho sách đang trống.".
- Ngược lại: duyệt từng đầu sách để in kèm số thứ tự 1..n qua format_book, gọi stock_summary(books) để tính (số đầu sách, tổng số cuốn tồn, tổng giá trị tồn) và in dòng tổng kết.
# 5 Nếu chọn "2" (receive_menu(books)):
- Đọc code và tìm sách bằng find_book(books, code) (bỏ khoảng trắng hai đầu, không phân biệt hoa/thường).
- Nếu đã có sách: in Mã đã có: <tên> (tồn <số tồn>)., hỏi Số lượng nhập thêm:  và gọi add_stock(existing, qty_text); nếu hợp lệ thì cộng dồn và in tồn mới, nếu lỗi ValueError thì in Lỗi: <thông báo> và giữ nguyên tồn.

- Nếu chưa có sách: hỏi Tên sách: , Giá bán (đồng): , Số lượng nhập:  rồi gọi add_book(books, code, title, price_text, qty_text); nếu hợp lệ thì thêm vào cuối kho và in số đầu sách mới, nếu lỗi ValueError thì in Lỗi: <thông báo> và giữ nguyên kho.
# 6 Nếu chọn "3" (sell_menu(books)):
- Đọc code và qty_text (Số lượng bán: ), gọi sell_book(books, code, qty_text).
- Nếu hợp lệ: trừ tồn và in số cuốn còn lại.
- Nếu lỗi ValueError: in đúng thông báo lỗi và giữ nguyên tồn.
# 7 Nếu chọn "4" (top_menu(books)):
- Nếu books rỗng: in "Kho sách đang trống.".
- Ngược lại: gọi top_stock(books, 3), in "Top 3 sách tồn nhiều nhất:" và từng đầu sách kèm số thứ tự.
# 8 Nếu chọn "5": in "Đã đóng sổ kho. Hẹn gặp lại!" và break khỏi vòng lặp.

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ
- Vì sao không sắp xếp thẳng trên danh sách kho: Danh sách books lưu trạng thái thực tế của cửa hàng theo thứ tự đầu sách (và là căn cứ giữ nguyên thứ tự xuất hiện khi hai đầu sách có cùng số lượng tồn). Nếu sắp xếp trực tiếp (sort() hoặc gán lại) trên books, thứ tự kho bị thay đổi vĩnh viễn cho các lần xem kho, nhập/bán và lần xem top tiếp theo.

- Bộ nhớ phụ (Auxiliary Space): Khi tạo danh sách phụ gồm các bộ (số_lượng_tồn, chỉ_mục_gốc, book) có độ dài $n$ (với $n$ là số đầu sách) để sắp xếp mà không chạm vào books, bộ nhớ phụ tốn thêm $O(n)$ cho danh sách tạm này, còn danh sách kết quả trả về chỉ giữ tối đa $k = 3$ phần tử ($O(1)$ theo kích thước $k$ cố định).

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho sách| O(n)|Phải duyệt qua toàn bộ $n$ đầu sách để in từng dòng và cộng dồn tổng số cuốn, tổng giá trị tồn. |
| 2. Nhập sách |O(n) |Tìm mã sách qua find_book duyệt tối đa n đầu sách mất O(n); thêm đầu sách mới vào cuối list mất O(1) amortized. |
| 3. Bán sách|O(n) |Cần tìm đầu sách trong danh sách $n$ phần tử trước khi kiểm tra số lượng và trừ tồn. |
| 4. Top 3 sách tồn nhiều nhất|O(nlogn) | Tạo danh sách phụ $n$ phần tử tốn O(n) và gọi sort() trên $n$ phần tử tốn O(nlog n) (nếu chọn 3 phần tử lớn nhất bằng quét tuyến tính thì là 
O(n)).
|
