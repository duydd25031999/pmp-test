## Question 2

### Câu hỏi thực chất là gì?
Sponsor muốn thêm tính năng mà không dời ngày, còn team đã hết sức: PM giúp hai bên **ra quyết định đánh đổi** bằng cách nào?

### Loại bẫy
**Bẫy chi tiết gây nhiễu**: lời than "đã làm hết công suất, thêm nữa sẽ hỏng chất lượng" kéo bạn về phía từ chối để bảo vệ team. Gợi ý mã `error`: R3.

### Câu trả lời của tôi: A. Nói với sponsor là scope đã đóng băng, không xét tính năng mới
- Đây là dự án **hybrid**, sát ngày release vẫn có thể đổi thứ tự ưu tiên. "Scope frozen" là luật mà đề không hề nói tới.
- PM từ chối thẳng khi **chưa xem tính năng đó đáng giá bao nhiêu**. Sponsor có thể có lý do kinh doanh rất gấp.
- Hai bên đang chờ PM làm cầu nối, nhưng câu trả lời này biến thành một bên thắng, một bên thua.

### Vì sao đáp án đúng: B. Cùng team đánh giá tác động, rồi giúp sponsor chọn đánh đổi theo quy trình thay đổi đã thống nhất
- PM vẫn **che chắn cho team**: không ép làm thêm giờ, không nhận thêm việc vượt công suất.
- PM cũng **không đóng cửa với sponsor**: muốn thêm 3 tính năng thì phải bỏ hoặc lùi việc khác, và sponsor là người chọn.
- Ví dụ: "Thêm được tính năng báo cáo nếu phần đăng nhập bằng mạng xã hội lùi sang bản sau. Anh chọn cái nào?"

## Question 3

### Câu hỏi thực chất là gì?
Dữ liệu thẻ của khách **đang bị lộ ngay lúc này** và kế hoạch ứng phó đã cho PM quyền dừng dịch vụ: việc đầu tiên là gì?

### Loại bẫy
**Đúng việc nhưng sai thời điểm**: thấy hai kỹ sư cãi nhau thì nghĩ ngay tới việc điều phối cho họ hợp tác. Gợi ý mã `error`: R4 (bỏ sót cụm "being exposed right now").

### Câu trả lời của tôi: B. Tổ chức buổi phân tích nguyên nhân gốc để hai kỹ sư cùng xem log và thống nhất giải pháp
- Đây là **Collaborate**, kỹ thuật tốt nhất khi **còn thời gian**. Ở đây không còn: họp bao lâu thì dữ liệu lộ thêm bấy lâu.
- Phân tích nguyên nhân là việc cần làm, nhưng làm **sau** khi đã chặn được thiệt hại.

### Vì sao đáp án đúng: D. Ra lệnh tạm dừng dịch vụ thanh toán ngay theo kế hoạch ứng phó, rồi điều tra lỗi
- Chuyện bảo mật, pháp lý, an toàn đang diễn ra là lúc dùng **Force/Direct**.
- PM không lạm quyền: đề nói rõ **incident response plan** đã trao quyền này cho PM.
- "Launch target" là mồi nhử. Trễ mốc ra mắt sửa được, còn lộ dữ liệu thẻ thì không thu lại được.
- Ví dụ: cũng như thấy ống nước vỡ trong nhà, khóa van trước rồi mới tìm xem vỡ vì đâu.
