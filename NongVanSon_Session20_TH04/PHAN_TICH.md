# Bảng kê bưu phẩm Viettel Post

## 1. Dữ liệu vào và kết quả

Mỗi bưu cục là một cặp gồm tên và danh sách các bộ (giờ nhận, mã) đã xếp theo giờ. Menu đọc các giá trị dưới dạng chuỗi.

| Chọn | Dữ liệu nhập thêm | Kết quả | Trường hợp đặc biệt |
|---|---|---|---|
| 1 | Không | Số thứ tự, tên và số bưu phẩm từng bưu cục | Bưu cục rỗng có 0 bưu phẩm. Nếu không có bưu cục thì không in dòng nào. |
| 2 | Số bưu cục, mã, giờ nhận | Thêm vào cuối và in `Đã nhận VP1009 tại bưu cục Hà Đông` nếu nhập 2, vp1009, 09:30 trên mẫu | Chấp nhận giờ bằng giờ cuối. Bưu cục rỗng bỏ qua bước so với giờ cuối. Lỗi giữ nguyên dữ liệu. |
| 3 | Không | Các dòng như `1. 06:55 \| VP1003` và `Tổng <n> bưu phẩm, <c> phép so sánh` | Không có bưu cục hoặc tất cả đều rỗng cho n = c = 0. Một bưu cục cho danh sách mới và c = 0. |
| 4 | Giờ bắt đầu và kết thúc | In các dòng thuộc đoạn đóng theo thứ tự bảng kê | Hai mốc bằng nhau vẫn lấy mọi bưu phẩm đúng giờ đó. Nếu rỗng, in `Không có bưu phẩm trong khung giờ này`. |
| 5 | Không | In `Tạm biệt!` rồi kết thúc | Không yêu cầu nhập thêm. |

Chức năng 2 báo lỗi đầu tiên theo thứ tự sau, kể cả khi nhiều trường cùng sai.

1. `Lỗi: Bưu cục phải từ 1 đến <k>`
2. `Lỗi: Mã bưu phẩm phải có dạng VP và 4 chữ số`
3. `Lỗi: Mã bưu phẩm đã có: <mã>` (đối chiếu toàn bộ bưu cục sau khi chuyển sang chữ hoa)
4. `Lỗi: Giờ phải có dạng HH:MM từ 06:00 đến 21:00`
5. `Lỗi: Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (<giờ>)`

Chức năng 4 kiểm tra định dạng như bước 4 lần lượt cho hai mốc, sau đó báo `Lỗi: Giờ bắt đầu không được muộn hơn giờ kết thúc` nếu khung giờ ngược.

## 2. Luồng chương trình

1. Gọi `make_offices()` một lần để giữ các lần nhận mới trong suốt phiên.
2. In menu và đọc lựa chọn. Nếu ngoài 1–5, in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi quay lại menu.
3. Đọc đủ dữ liệu cho chức năng đã chọn. Gọi hàm nghiệp vụ và in kết quả theo bảng trên. Nếu gặp `ValueError`, in lỗi rồi quay lại menu.
4. Lặp từ bước 2 đến khi chọn 5 hoặc hết luồng nhập.

## 3. Trộn lần lượt

Khởi tạo bảng kê rỗng và tổng bằng 0. Với mỗi bưu cục theo thứ tự ban đầu, gọi `merge_two` với bảng kê bên trái và danh sách mới bên phải. Thay bảng kê bằng kết quả và cộng số lần so giờ vào tổng. Trả cả hai khi hết bưu cục.

```mermaid
flowchart TD
    A["Bảng kê rỗng, tổng = 0"] --> B{Còn bưu cục?}
    B -- Không --> C["Trả bảng kê và tổng"]
    B -- Có --> D["Lấy bưu cục kế tiếp, tạo danh sách mới"]
    D --> E{Cả hai bên còn phần tử?}
    E -- Có --> F["Tăng tổng so sánh thêm 1"]
    F --> G{"Giờ trái ≤ giờ phải?"}
    G -- Có --> H["Chép phần tử trái, tiến chỉ số trái"]
    G -- Không --> I["Chép phần tử phải, tiến chỉ số phải"]
    H --> E
    I --> E
    E -- Không --> J["Chép phần dư, dùng danh sách mới làm bảng kê"]
    J --> B
```

### Chạy tay trên mẫu ban đầu

Bảng dưới lược tiền tố VP. Mỗi lần so hai giờ đầu còn lại, ta chép đúng một phần tử. Sau khi một bên hết, phần dư không phát sinh phép so giờ.

| Bưu cục vừa trộn | Thứ tự mã trong bảng kê | Phần dư chép thẳng | Số lần so mới | Tổng |
|---|---|---|---:|---:|
| Cầu Giấy | 1001, 1004, 1007 | 1001, 1004, 1007 | 0 | 0 |
| Hà Đông | 1001, 1002, 1004, 1005, 1007 | 1007 | 4 | 4 |
| Long Biên | 1003, 1001, 1002, 1004, 1006, 1005, 1007, 1008 | 1008 | 7 | 11 |

Dãy giờ cuối cùng là 06:55, 07:10, 07:10, 08:40, 08:40, 09:00, 10:05, 11:30.

## 4. Thứ tự khi cùng giờ

Giờ HH:MM có độ dài cố định nên có thể so trực tiếp theo thứ tự từ điển. Mỗi bên đã xếp nên phần tử nhỏ nhất còn lại nằm ở đầu một trong hai bên. Điều kiện `<=` chọn bên trái khi hòa. Bên trái luôn chứa các bưu cục đã xử lý trước nên VP1001 đứng trước VP1002 lúc 07:10 và VP1004 đứng trước VP1006 lúc 08:40. Các chỉ số chỉ tiến về phía trước nên thứ tự nội bộ cũng được giữ nguyên. Mỗi lượt ghi vào danh sách mới, do đó xem hoặc lọc nhiều lần không làm đổi dữ liệu gốc.

## 5. Chi phí với k bưu cục, mỗi nơi m bưu phẩm

Lượt thứ i ghi i·m phần tử vào kết quả. Tổng số phần tử ghi là m(1 + 2 + … + k) = m·k(k + 1)/2, xấp xỉ k²·m/2. Thời gian là Θ(k²·m) với m ≥ 1 và bộ nhớ phụ cực đại là O(k·m). Với 20 bưu cục, mỗi nơi 2.000 bưu phẩm, có 420.000 lượt ghi vào các danh sách kết quả. Dùng chỉ số để tránh dịch chuyển cả danh sách khi lấy phần tử đầu.

Một phương án khác là trộn từng cặp bưu cục liền kề theo vòng, chuyển nhóm lẻ sang vòng sau. Luôn để nhóm đứng trước bên trái để giữ thứ tự cùng giờ. Mỗi vòng ghi tối đa k·m phần tử và có tối đa ⌈log₂ k⌉ vòng với k ≥ 2, nên chi phí là O(k·m·log k). Cách này có thể thay đổi số phép so sánh nên chương trình vẫn trộn lần lượt theo đề.
