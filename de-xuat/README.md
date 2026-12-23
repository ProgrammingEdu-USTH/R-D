# Hướng thiết kế và đề xuất tính năng

Viết ngày 24/12/2026. Mục đích: cả nhóm nhìn chung một bản, nói đồng ý hay không, trước khi ai viết thêm mã.
Mã đang chạy nằm ở [pe-usth](https://github.com/ProgrammingEdu-USTH/pe-usth). Thư mục này chỉ có chữ, hình và hai script đo.

Mỗi mục mang một trong bốn nhãn:

- **Đang chạy**: đã lên web thật.
- **Đã chốt**: Founder đã chọn hướng này. Chốt hướng không có nghĩa là bản dựng đã được duyệt.
- **Bản nháp**: đã dựng thử, đang chờ người xem. Chưa ai đồng ý gộp.
- **Đề xuất**: ý của Claude, chưa ai duyệt.

## Hướng thiết kế ([chi tiết](thiet-ke.md))

| | Hướng | Nhãn | Bước kế tiếp |
|---|---|---|---|
| 1 | Mọi màn cùng một nhà với Góc học | Nét vẽ tay, tối đa 2.5D: đã chốt. Bàn thí nghiệm và Đăng nhập: đề xuất | Duyệt phác thảo |
| 2 | Lộ trình là tấm bảng ghim trong Góc học | Hướng: đã chốt. Đang chạy từ 24/12/2026 | Xem [trang Lộ trình](https://www.programmingedu.io.vn/lo-trinh), góp ý chỗ chưa ổn |
| 3 | Quán Mây vẽ lại, tình huống trong quán đi cùng việc trong máy tính | Bản nháp | Xem ảnh trước và sau |
| 4 | Tách "đã đi qua" khỏi "tự làm được" | Hướng: đã chốt. Cách hiện: bản nháp, đang dựng cho khoá Python | Xem [pe-usth#185](https://github.com/ProgrammingEdu-USTH/pe-usth/pull/185) |
| 5 | Đài thiên văn, bản buồng lái | Bản nháp, để sau | Chưa cần làm gì |

## Tính năng và cải tiến ([chi tiết](tinh-nang.md))

Mục A tới E là **đề xuất**, xếp theo thứ tự nên làm. Mục F là **bản nháp** đã dựng xong.

| | Đề xuất | Vì sao | Làm nhỏ nhất |
|---|---|---|---|
| A | Máy chấm SQL cho khoá Database | 181 bài Database và Database Advanced chưa có bài nào được máy chấm | 9 bài, S04 tới S12 |
| B | Bài học chỉ ra trường hợp nhỏ nhất còn sai | Ca thử cố định để lọt cách hiểu sai | Thêm ca cho 3 bài trước, rồi thử ở 16 bài Python |
| C | Xem một cách giải khác sau khi đạt | Một bài có nhiều lời giải, web chưa cho thấy điều đó | 5 bài |
| D | Vẽ hệ thống rồi chạy thử cho hỏng | 4 bước của lộ trình chưa có bài phù hợp | Một bài về hàng đợi |
| E | Luyện soát mã AI thường xuyên | "Bắt lỗi AI" hiện chỉ làm được một lần | 10 đoạn mã mới |
| F | Màn "Thử 90 giây" cho người mới gặp | Người xem chỉ dừng một hai phút nên không kịp thấy các phần của web nối với nhau | Đã dựng ở [pe-usth#186](https://github.com/ProgrammingEdu-USTH/pe-usth/pull/186), chờ duyệt |

## Nên làm khi nào

1. **Trước mốc đóng băng 28/12** ([pe-usth#19](https://github.com/ProgrammingEdu-USTH/pe-usth/issues/19)): không thêm tính năng mới. Chỉ chọn giao diện ở mục 3 và 4, quyết định có gộp mục F không, và bổ sung ca thử cho ba bài ở mục B.
2. **Sau 03/01/2027**: làm A trước vì đó là chỗ trống lớn nhất. Mục 1 làm song song được vì không đụng phần chấm.
3. **B, C, D, E**: chọn lại sau khi có phản hồi của người học thật.

## Những việc đã có issue

Không viết lại ở đây: sổ luyện tập ([#125](https://github.com/ProgrammingEdu-USTH/pe-usth/issues/125), [#127](https://github.com/ProgrammingEdu-USTH/pe-usth/issues/127)), mở bài không chờ máy chủ ([#38](https://github.com/ProgrammingEdu-USTH/pe-usth/issues/38), [#39](https://github.com/ProgrammingEdu-USTH/pe-usth/issues/39)), dữ liệu "học trước" cho các bài Database ([Giao_Trinh_PE#18](https://github.com/ProgrammingEdu-USTH/Giao_Trinh_PE/issues/18)).

## Cách góp ý

Bình luận ngay dòng muốn đổi trong PR. Mục nào được đồng ý thì mở issue ở pe-usth, có người nhận và tiêu chí xong. Mục chưa được đồng ý thì không ai dựng.

## Điều chưa biết

Chưa có sinh viên thật nào xem các hình trong thư mục này. Mọi phác thảo và lời giải dùng để đo do Claude viết. Chưa thử trên điện thoại thật hay Safari.
