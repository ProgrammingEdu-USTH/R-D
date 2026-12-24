# Tính năng và cải tiến

Mục A tới E là **đề xuất, chưa ai duyệt**, các phác thảo chưa có mã đứng sau. Mục F **đang chạy** trên web từ 24/12/2026, chưa có người lạ nào làm thử.

## A. Máy chấm SQL cho khoá Database

![Phác thảo chấm SQL](hinh/sql.jpg)

**Vấn đề.** Database có 85 bài, Database Advanced có 96 bài. Chưa bài nào được máy chấm. Người học đọc câu hỏi rồi tự so với đáp án, nên web không biết họ vướng ở đâu, và lộ trình cũng không gợi ý được.

**Đề xuất.** Người học viết câu lệnh, máy chạy ngay trong trình duyệt và so từng hàng kết quả. Viết cách nào cũng được, miễn ra đúng hàng. Khi sai, màn chỉ ra hàng thiếu hoặc thừa rồi hỏi một câu gợi mở.

**Đã có sẵn.** `frontend/public/lab-sql/grade.js` ở pe-usth đã chấm kiểu này cho một bài. Nó chạy thêm trên một bộ dữ liệu khác để bắt câu lệnh chỉ đúng tình cờ.

**Đo thử ngày 24/12.** Khoá dạy MySQL, còn trình duyệt chạy SQLite. Tôi chạy mọi câu SELECT có trong bài trên cả hai:

| Bài | Số câu chạy được trên MySQL | Cùng kết quả trên SQLite |
|---|---|---|
| S04 tới S12 (lọc, gom nhóm, ghép bảng, truy vấn con) | 59 | 59 |
| S01, S16, S17 | 20 | 14 |

Sáu câu lệch ở nhóm dưới đều do cú pháp riêng của MySQL, như `VERSION()` hay `WITH ROLLUP`. Câu cần bảng do chính bài tạo ra thì không tính. Dùng MySQL 8.0.46, khoá ghi 8.4. Script: [so-sqlite-mysql.py](do-dac/so-sqlite-mysql.py).

**Bẫy đã thấy.** SQLite khác MySQL ở bốn chỗ, đề nào chạm vào thì không chấm được bằng cách này:

- `7/2` ra 3 thay vì 3.5.
- `'Hanoi' = 'hanoi'` là sai thay vì đúng.
- `'Hà Nội' = 'ha noi'` là sai thay vì đúng.
- `CONCAT('a', NULL)` ra `'a'` thay vì NULL.

**Làm nhỏ nhất.** Chín bài S04 tới S12, mỗi bài một đề và hai bộ dữ liệu. Mỗi đề phải chạy cùng kết quả trên MySQL thật trước khi phát hành.

**Đo bằng gì.** Mỗi đề có ít nhất 3 cách viết đúng phải đạt và 3 cách viết sai phải trượt.

**Giới hạn.** Đáp án nằm trong tệp gửi về máy người học, nên chỉ dùng để luyện, không dùng để cấp chứng nhận. Bài tạo bảng, giao dịch và quyền chưa làm được.

**Người cần duyệt.** Technical Lead cho phần chấm, nhóm giáo trình cho đề.

## B. Bài học chỉ ra trường hợp nhỏ nhất còn sai

![Phác thảo Vì sao](hinh/vi-sao.jpg)

**Vấn đề.** Mỗi bài Python có 3 tới 5 ca thử cố định. Bài về hàm (PY16) đòi trung bình cộng, nhưng lấy số nhỏ nhất cộng số lớn nhất rồi chia đôi cũng đạt cả 4 ca.

**Đo thử.** Hai phép đo cho hai câu trả lời khác nhau, nên đọc cả hai:

| Kiểu sai | Ca cố định bắt được |
|---|---|
| Sai một chỗ nhỏ: nhầm dấu, lệch một đơn vị (110 bài, 269 biến thể) | 244. Còn 18 biến thể không thấy khác lời giải, 7 lọt qua mà đa số chỉ lộ ở đầu vào hiếm gặp |
| Hiểu sai cả cách làm (5 lời giải) | 2 |
| Chép lại đáp án của các ca thử (8 lời giải) | 0 |

Ca cố định đã đủ tốt với lỗi gõ nhầm. Chúng yếu với cách hiểu sai, mà đó lại là chỗ người học cần được chỉ ra. Hai hàng dưới có rất ít mẫu và do Claude viết. Script của hàng đầu: [do-cham.py](do-dac/do-cham.py).

**Đề xuất, theo hai bước.**

1. **Rẻ, làm được ngay.** Thêm một ca cho PY13, PY14 và PY16 ở Giao_Trinh_PE. Với PY16, ca `[0, 0, 1]` là đủ để bắt cách làm trên.
2. **Lâu hơn.** Đưa bộ thử của Đấu trường vào bài học: thử nhiều đầu vào, thu nhỏ về trường hợp ngắn nhất còn sai, rồi hỏi người học vì sao. Máy không chắc dòng nào sai thì nói là chưa chắc.

**Làm nhỏ nhất.** Bước 2 thử ở 16 bài Python nền tảng. Trường hợp mới chỉ là gợi ý, chưa đổi kết quả đạt hay chưa đạt của bài.

**Đo bằng gì.** 26 lời giải đúng nhưng viết khác nhau vẫn phải đạt hết. Sau đó đếm số người sửa được bài sau khi xem trường hợp máy đưa ra.

**Rủi ro.** Đầu vào sinh ngẫu nhiên có thể nằm ngoài đề, làm người đúng bị báo sai. Vì vậy mỗi bài phải khai rõ loại đầu vào hợp lệ.

**Người cần duyệt.** Technical Lead, vì đụng phần chấm.

## C. Xem một cách giải khác sau khi đạt

![Phác thảo hai cách giải](hinh/hai-cach.jpg)

**Vấn đề.** Một bài lập trình có nhiều lời giải. Hiện người học đạt xong thì sang bài kế, không biết còn cách khác.

**Đề xuất.** Đạt rồi mới hiện một cách khác, đặt cạnh cách của người học, tô cùng màu cho cùng một việc. Sau đó đề đổi một chút, người học chọn một cách để sửa và máy chạy kiểm. Không chấm điểm cách nào hơn.

**Bằng chứng.** Một nghiên cứu trên 241 sinh viên ở một môn học thấy so sánh hai lời giải giúp phần viết mã tốt hơn một chút, phần hiểu khái niệm thì không ([Patitsas và cộng sự](https://cs.mcgill.ca/~patitsas/publications/compare_contrast.pdf)). Vì vậy bước sửa mã quan trọng hơn bước xem.

**Làm nhỏ nhất.** 5 bài, mỗi bài một cách khác chỉ dùng kiến thức đã học tới bài đó. Người viết giáo trình soạn, không để AI sinh lúc chạy.

**Đo bằng gì.** Bao nhiêu người bấm sửa thử thay vì "Để sau". Dưới 3 trên 10 người thì bỏ.

**Người cần duyệt.** Nhóm giáo trình.

## D. Vẽ hệ thống rồi chạy thử cho hỏng

![Phác thảo mô phỏng hàng đợi](hinh/he-thong.jpg)

**Vấn đề.** Trang Lộ trình có nút "Thử cho hỏng", nhưng mỗi lần bấm kể một câu chuyện viết sẵn. Hàng đợi và kệ để sẵn (cache) chưa có bài nào phù hợp.

**Đề xuất.** Người học đổi bản vẽ, đoán kết quả, rồi máy tính lại từ chính bản vẽ đó. Với 300 đơn trong 10 giây và một máy làm 5 đơn mỗi giây:

- Chỉ có 40 chỗ chờ: 210 đơn bị rớt.
- Thêm hàng đợi: không rớt đơn nào, nhưng đơn cuối xong ở giây 60.
- Thêm một máy nữa: đơn cuối xong ở giây 30.

Bài học là mỗi lựa chọn đều có cái giá, không có bản vẽ nào đúng nhất.

**Làm nhỏ nhất.** Một bài về hàng đợi, ba núm chỉnh: số máy, chỗ chờ, có hàng đợi hay không. Chạy trong trình duyệt, không cần máy chủ.

**Đo bằng gì.** Cho một tình huống mới, hỏi thêm máy hay thêm hàng đợi thì giải quyết được gì. So câu trả lời trước và sau bài.

**Giới hạn.** Đây là mô phỏng đơn giản. Màn phải nói rõ như vậy và không dùng số của nó để nói về hệ thống thật.

**Người cần duyệt.** Founder chọn hướng, Technical Lead kiểm phần kiến trúc.

## E. Luyện soát mã AI thường xuyên

**Vấn đề.** "[Bắt lỗi AI](https://www.programmingedu.io.vn/bat-loi-ai)" là buổi thử 15 phút, làm một lần rồi hết. Soát mã người khác viết là việc phải tập nhiều lần.

**Đề xuất.** Mỗi lần một đoạn mã ngắn, có đoạn đúng và có đoạn sai. Người học phải đưa ra một đầu vào làm nó hỏng, Python chạy để xác nhận. Đoán "có lỗi" mà không chỉ ra được thì không tính.

**Điều kiện.** Bộ câu của buổi thử giữ nguyên để so được giữa các đợt. Phần luyện dùng câu mới hoàn toàn.

**Làm nhỏ nhất.** 10 đoạn mã, đặt trong Bàn thí nghiệm vì ở đó đã có "Thử cho hỏng".

**Đo bằng gì.** Số lần tìm được đầu vào làm hỏng, và số lần nghi oan đoạn mã đúng. Phải nhìn cả hai, vì người nghi mọi thứ sẽ có con số đầu rất cao.

**Người cần duyệt.** Founder, sau khi có kết quả buổi thử.

## F. Màn "Thử 90 giây" cho người mới gặp

![Màn Thử 90 giây](hinh/thu-90-giay.jpg)

*Chụp ngày 24/12/2026 từ bản dựng của [pe-usth#186](https://github.com/ProgrammingEdu-USTH/pe-usth/pull/186), trước khi gộp, sau khi bấm "Chạy mã này".*

**Vấn đề.** Ở một buổi giới thiệu, người xem chỉ dừng lại một hai phút và mạng thường không ổn định. Họ thấy từng màn riêng lẻ, không kịp thấy một lần làm sai ở chỗ này đổi được gợi ý ở chỗ khác.

**Đang chạy** ở [trang Thử 90 giây](https://www.programmingedu.io.vn/thu-90-giay) từ 24/12/2026. Người xem chạy đoạn mã sai của một học viên mẫu bằng Python thật trong trình duyệt. Góc học, Đấu trường và Kệ cúp cùng đổi gợi ý theo đúng lỗi đó. Sửa mã xong thì cả ba trở lại như cũ. Ba gợi ý do chính các phần đó tính ra, không viết sẵn cho màn này. Màn ghi rõ học viên là do nhóm dựng.

**Đo thử** trên bản dựng trước khi gộp. Mở trang, chờ Python tải xong, ngắt mạng rồi cho máy bấm mười lượt liền: cả mười lượt đều ra kết quả, không có lời gọi nào tới máy chủ.

**Đo bằng gì.** Mời 10 người chưa biết PE làm thử, rồi nhờ họ kể lại PE vừa làm gì. Đạt khi 8 người kể đúng.

**Giới hạn.** Phải mở trang khi còn mạng. Mất mạng mà tải lại trang thì không lên. Chưa thử trên điện thoại thật và chưa có người lạ nào làm thử.

**Việc còn lại.** Có người mời và ghi lại lời kể của 10 người đó. Số trên chỉ cho biết màn chạy được, chưa cho biết người xem có hiểu không.
