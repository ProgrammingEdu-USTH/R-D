# Hướng thiết kế

## 1. Mọi màn cùng một nhà với Góc học

![Sáu màn cạnh nhau](hinh/mot-nha-hai-kieu.jpg)

*Chụp ngày 24/12/2026. Hàng trên: Góc học, kệ sách, lộ trình. Hàng dưới: sổ kỹ năng (bản nháp), Bàn thí nghiệm, Đăng nhập.*

**Vấn đề.** Góc học và kệ sách là tranh vẽ mực, ánh đèn ấm. Bàn thí nghiệm lại nền trắng, nút xanh dương, thanh menu khác. Đăng nhập là hộp trắng trên ảnh mờ. Đi từ Góc học sang hai màn này giống như sang một trang web khác.

**Đã chốt.** Giữ nét vẽ tay kiểu lofi, tối đa 2.5D.

**Đề xuất.** Bốn luật dùng chung cho mọi màn:

- Nền là một chỗ có thật trong phòng: mặt bàn, bảng ghim, kệ sách, màn hình laptop.
- Chữ để đọc nằm trên giấy sáng. Mã nằm trên màn hình tối.
- Một màn chỉ có một nút màu vàng, là việc nên làm tiếp.
- Cùng một thanh menu ở mọi màn.

![Phác thảo Bàn thí nghiệm](hinh/ban-thi-nghiem.jpg)

**Làm nhỏ nhất.** Đổi lớp giao diện của Bàn thí nghiệm, giữ nguyên phần chạy mã. Đăng nhập làm sau.

**Đo bằng gì.** Đưa ảnh từng màn cho 5 người chưa dùng web, hỏi "màn này để làm gì" trong 5 giây. Đạt khi 4 trên 5 người nói đúng. Các ca kiểm tràn ngang và cỡ nút vẫn phải xanh ở 390 px.

**Người cần duyệt.** Founder và người phụ trách giao diện.

## 2. Lộ trình là tấm bảng ghim trong Góc học

![Lộ trình bảng ghim](hinh/lo-trinh-bang-ghim.jpg)

*Chụp ngày 24/12/2026 từ bản dựng của [pe-usth#173](https://github.com/ProgrammingEdu-USTH/pe-usth/pull/173), trước khi gộp. Người học trong hình là mẫu.*

**Đã chốt.** Trang Lộ trình phải giống tấm bảng treo cạnh cửa sổ trong Góc học. Nội dung là dựng hạ tầng và kiến trúc của một hệ thống, không phải chọn ngôn ngữ. Người học tự sửa được đường đi của mình.

**Đang chạy** ở [trang Lộ trình](https://www.programmingedu.io.vn/lo-trinh) từ 24/12/2026. Bản vẽ hệ thống ở giữa. Bên trái là một bài nên học tiếp kèm một câu lý do. Mỗi vật trên bản vẽ là một bước, có số bài đã qua.

**Chưa xong.** Trang có 17 bước. Theo bảng khai trong mã, 6 bước đủ bài, 7 bước có một phần, 4 bước chưa có bài phù hợp (use case, đo, hàng đợi, kệ để sẵn). Tab "Toàn khoá" và "Project ở giữa" mới có khung bảng, bên trong vẫn là hình cũ.

**Cần góp ý.** Chỗ nào trên trang còn khó hiểu, và có nên vẽ lại hai tab kia theo cùng kiểu không.

## 3. Quán Mây vẽ lại

![Quán Mây trước và sau](hinh/quan-may-truoc-sau.jpg)

**Vấn đề.** Quán cũ là hình khối nhìn chéo từ trên xuống, nền sáng, khác hẳn Góc học. Người học chơi xong một tập nhưng khó nói tập đó ứng với việc gì trong máy tính.

**Bản nháp.** Quán vẽ mực, ánh đèn ấm, lời thoại nằm ngay trong tranh. Phần làm bài nằm trên giấy sáng. Mỗi tập có một dải hai cột "Ở quán" và "Trong máy tính", ví dụ hàng khách chờ đi cùng hàng việc chờ CPU. Thanh trên không còn sao và tiền.

**Chưa chốt.** Hướng vẽ và cốt truyện do Claude chọn. Nội dung nhắm tới sinh viên năm nhất.

**Đo bằng gì.** Sau một tập, hỏi "chuyện trong quán giống việc gì trong máy tính". So số người trả lời đúng giữa bản có và không có dải hai cột.

## 4. Tách "đã đi qua" khỏi "tự làm được"

![Sổ kỹ năng](hinh/so-tay.jpg)

*Bản xem thử, dữ liệu người học là giả. Mã ở [pe-usth#185](https://github.com/ProgrammingEdu-USTH/pe-usth/pull/185), chưa gộp.*

**Vấn đề.** Học xong 18 bài không có nghĩa là tự viết được. Gộp hai thứ vào một thanh phần trăm thì người học không biết mình đang ở đâu.

**Đã chốt.** Tiến độ khoá học và thành thạo kỹ năng là hai thứ riêng. Thành tựu chỉ là một phần nhỏ.

**Bản nháp.** Dây đèn cho biết đã qua bài nào. Cuốn sổ ghi việc tự làm được, chỉ khi mã chạy đúng ở một đề ngoài bài học, và có ghi người học đã giải bằng cách nào. Không cộng hai thứ thành một phần trăm.

**Giới hạn.** Đề ngoài bài học hiện chỉ có cho 18 bài Python nền tảng. Khoá Database chưa có gì để ghi vào sổ, xem [đề xuất A](tinh-nang.md#a-máy-chấm-sql-cho-khoá-database).

## 5. Đài thiên văn, bản buồng lái

![Buồng lái](hinh/buong-lai.jpg)

**Bản nháp, để sau.** Trang chủ nhìn từ trong một con tàu nhỏ, mỗi khoá là một hành tinh. Giao diện mặc định vẫn là lofi. Điện thoại chỉ dùng ảnh tĩnh.

**Vì sao chưa làm.** Đây là một bộ giao diện thứ hai phải giữ song song. Nên làm sau khi mục 1 xong, nếu không mỗi màn mới phải vẽ hai lần. [pe-usth#161](https://github.com/ProgrammingEdu-USTH/pe-usth/pull/161) là vòng thiết kế cũ hơn hình này.
